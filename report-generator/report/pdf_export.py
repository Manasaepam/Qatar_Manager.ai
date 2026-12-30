"""Render a Report as a PDF (reportlab)."""
import io

from reportlab.graphics.shapes import Circle, Drawing, Polygon, Rect
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (Image, KeepTogether, Paragraph, SimpleDocTemplate, Spacer,
                                Table, TableStyle)
from xml.sax.saxutils import escape

from . import charts
from .analysis import HEALTH_COLORS, STATUS_COLORS

INK = colors.HexColor("#0b0b0b")
INK_2 = colors.HexColor("#52514e")
MUTED = colors.HexColor("#898781")
GRID = colors.HexColor("#e1e0d9")
PLANE = colors.HexColor("#f4f3f0")

_base = getSampleStyleSheet()
STYLES = {
    "title": ParagraphStyle("title", parent=_base["Title"], alignment=TA_LEFT, fontSize=20,
                            leading=24, textColor=INK, spaceAfter=2),
    "sub": ParagraphStyle("sub", parent=_base["Normal"], fontSize=9.5, textColor=INK_2),
    "h2": ParagraphStyle("h2", parent=_base["Heading2"], fontSize=12.5, textColor=INK,
                         spaceBefore=12, spaceAfter=6, keepWithNext=1),
    "body": ParagraphStyle("body", parent=_base["Normal"], fontSize=9.5, leading=13, textColor=INK),
    "cell": ParagraphStyle("cell", parent=_base["Normal"], fontSize=8, leading=10, textColor=INK),
    "kpi_value": ParagraphStyle("kv", parent=_base["Normal"], fontSize=17, leading=20, textColor=INK),
    "kpi_label": ParagraphStyle("kl", parent=_base["Normal"], fontSize=7.5, textColor=INK_2),
    "empty": ParagraphStyle("empty", parent=_base["Normal"], fontSize=9, textColor=MUTED),
}
CONTENT_WIDTH = A4[0] - 30 * mm


def _p(text, style="cell"):
    return Paragraph(escape(str(text)), STYLES[style])


def _fmt_date(d):
    return d.strftime("%d %b %Y") if d is not None and d == d else ""


def _table(header, rows, widths, status_col=None):
    data = [[_p(h) for h in header]] + [[_p(c) for c in row] for row in rows]
    t = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("BACKGROUND", (0, 0), (-1, 0), PLANE),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    if status_col is not None:
        for i, row in enumerate(rows, start=1):
            color = STATUS_COLORS.get(row[status_col])
            if color:
                style.append(("LINEBEFORE", (status_col, i), (status_col, i), 3,
                              colors.HexColor(color)))
    t.setStyle(TableStyle(style))
    return t


def _section(story, title, body, empty_text):
    story.append(Paragraph(escape(title), STYLES["h2"]))
    story.append(body if body is not None else _p(empty_text, "empty"))


def _chart(png, width=CONTENT_WIDTH):
    img = Image(io.BytesIO(png))
    img.drawHeight = img.drawHeight * width / img.drawWidth
    img.drawWidth = width
    return img


def _kpi_row(r):
    k = r.kpis
    tiles = [
        (f"{k['completion_pct']}%", "Complete"),
        (k["total"], "Total tasks"),
        (k["in_progress"], "In progress"),
        (k["blocked"], "Blocked"),
        (k["overdue"], "Overdue"),
        (k["due_soon"], "Due in 14 days"),
    ]
    cells = [[Paragraph(str(v), STYLES["kpi_value"]), Paragraph(label, STYLES["kpi_label"])]
             for v, label in tiles]
    t = Table([cells], colWidths=[CONTENT_WIDTH / len(tiles)] * len(tiles))
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PLANE),
        ("LINEAFTER", (0, 0), (-2, -1), 2, colors.white),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def _health_icon(health, color, size=10):
    """Shape doubles the color: circle = Green, triangle = Amber, square = Red."""
    d = Drawing(size, size)
    if health == "Green":
        d.add(Circle(size / 2, size / 2, size / 2, fillColor=color, strokeColor=None))
    elif health == "Amber":
        d.add(Polygon([0, 0, size, 0, size / 2, size], fillColor=color, strokeColor=None))
    else:
        d.add(Rect(0, 0, size, size, fillColor=color, strokeColor=None))
    return d


def _health_badge(r):
    color = colors.HexColor(HEALTH_COLORS[r.health])
    text = (f'<b>Overall health: {r.health}</b> &nbsp;'
            f'<font color="#52514e">{escape(r.health_reason)}</font>')
    t = Table([[_health_icon(r.health, color), Paragraph(text, STYLES["body"])]],
              colWidths=[16, CONTENT_WIDTH - 16])
    t.setStyle(TableStyle([
        ("LINEBEFORE", (0, 0), (0, 0), 4, color),
        ("BACKGROUND", (0, 0), (-1, -1), PLANE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (0, 0), 8),
        ("LEFTPADDING", (1, 0), (1, 0), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def _task_rows(frame, r, extra):
    """Columns: Task, [Owner], Status, [Due], + extra(row) values."""
    rows = []
    for _, row in frame.iterrows():
        cells = [row["task"]]
        if r.has["owner"]:
            cells.append(row["owner"] or "Unassigned")
        cells.append(row["status"])
        if r.has["due"]:
            cells.append(_fmt_date(row["due"]))
        cells += extra(row)
        rows.append(cells)
    return rows


def _task_table(frame, r, extra_header=(), extra=lambda row: [], extra_width=0):
    header = ["Task"] + (["Owner"] if r.has["owner"] else []) + ["Status"] + \
        (["Due"] if r.has["due"] else []) + list(extra_header)
    fixed = (32 * mm if r.has["owner"] else 0) + 24 * mm + (22 * mm if r.has["due"] else 0)
    widths = [CONTENT_WIDTH - fixed - extra_width] + ([32 * mm] if r.has["owner"] else []) + \
        [24 * mm] + ([22 * mm] if r.has["due"] else [])
    if extra_header:
        widths += [extra_width / len(extra_header)] * len(extra_header)
    return _table(header, _task_rows(frame, r, extra), widths,
                  status_col=2 if r.has["owner"] else 1)


def _breakdown_table(table, label):
    header = [label] + list(table.columns)
    first = 45 * mm
    other = (CONTENT_WIDTH - first) / len(table.columns)
    rows = [[name] + [int(v) for v in values] for name, values in table.iterrows()]
    return _table(header, rows, [first] + [other] * len(table.columns))


def build_pdf(r):
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                            topMargin=15 * mm, bottomMargin=16 * mm, title=r.title)
    story = [Paragraph(escape(r.title), STYLES["title"])]
    sub = [r.period] if r.period else []
    sub.append(f"Status as of {_fmt_date(r.as_of)}")
    story += [_p(" · ".join(sub), "sub"), Spacer(1, 8), _health_badge(r), Spacer(1, 8),
              _kpi_row(r)]

    story.append(Paragraph("Highlights", STYLES["h2"]))
    for item in r.highlights:
        story.append(Paragraph(f"•&nbsp; {escape(item)}", STYLES["body"]))

    story.append(KeepTogether([Paragraph("Status breakdown", STYLES["h2"]),
                               _chart(charts.status_chart(r))]))

    if r.by_owner is not None:
        story.append(KeepTogether([Paragraph("Workload by owner", STYLES["h2"]),
                                   _chart(charts.breakdown_chart(r.by_owner))]))
        story += [Spacer(1, 6), _breakdown_table(r.by_owner, "Owner")]
    if r.by_workstream is not None:
        story.append(KeepTogether([Paragraph("Progress by workstream", STYLES["h2"]),
                                   _chart(charts.breakdown_chart(r.by_workstream))]))
        story += [Spacer(1, 6), _breakdown_table(r.by_workstream, "Workstream")]

    notes_col = (["Notes"], lambda row: [row["notes"]], 50 * mm) if r.has["notes"] else ((), lambda row: [], 0)
    _section(story, f"Blocked ({len(r.blocked)})",
             _task_table(r.blocked, r, *notes_col) if len(r.blocked) else None,
             "Nothing is blocked.")
    if r.has["due"]:
        _section(story, f"Overdue ({len(r.overdue)})",
                 _task_table(r.overdue, r, ["Days late"],
                             lambda row: [int(row["days_overdue"])], 18 * mm)
                 if len(r.overdue) else None,
                 "Nothing is overdue.")
        _section(story, f"Due in the next 14 days ({len(r.upcoming)})",
                 _task_table(r.upcoming, r,
                             ["% done"] if r.has["progress"] else (),
                             (lambda row: [_pct(row["progress"])]) if r.has["progress"] else (lambda row: []),
                             16 * mm if r.has["progress"] else 0)
                 if len(r.upcoming) else None,
                 "Nothing is due in the next 14 days.")
    if r.by_priority:
        rows = [list(row) for row in r.by_priority]
        _section(story, "By priority",
                 _table(["Priority", "Total", "Open", "Overdue"], rows,
                        [CONTENT_WIDTH * 0.4] + [CONTENT_WIDTH * 0.2] * 3), "")

    def footer(canvas, doc_):
        canvas.saveState()
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(MUTED)
        canvas.drawString(15 * mm, 9 * mm,
                          f"{r.title} · generated {r.generated_at:%d %b %Y %H:%M}")
        canvas.drawRightString(A4[0] - 15 * mm, 9 * mm, f"Page {doc_.page}")
        canvas.restoreState()

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return buf.getvalue()


def _pct(v):
    return "" if v is None or v != v else f"{round(v)}%"
