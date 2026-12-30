"""Render a Report as an Excel workbook (openpyxl)."""
import io

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.chart.series import DataPoint
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from .analysis import DUE_SOON_DAYS, HEALTH_COLORS, STATUS_COLORS

HEADER_FILL = PatternFill("solid", fgColor="F4F3F0")
HEADER_FONT = Font(bold=True, color="0B0B0B")
MUTED_FONT = Font(color="52514E")
HAIRLINE = Border(bottom=Side(style="thin", color="E1E0D9"))
# Light tints for status cells, so the text stays readable in its normal ink.
STATUS_TINTS = {
    "Done": "DDF2DD",
    "In Progress": "DCE9F9",
    "On Hold": "FEF0D1",
    "Not Started": "F0EFEC",
    "Blocked": "F8DCDC",
    "Other": "F0EFEC",
}


def _hex(color):
    return color.lstrip("#").upper()


def _write_table(ws, top, header, rows, status_col=None, date_cols=()):
    for j, h in enumerate(header, start=1):
        cell = ws.cell(row=top, column=j, value=h)
        cell.fill, cell.font, cell.border = HEADER_FILL, HEADER_FONT, HAIRLINE
    for i, row in enumerate(rows, start=top + 1):
        for j, value in enumerate(row, start=1):
            cell = ws.cell(row=i, column=j, value=value)
            cell.border = HAIRLINE
            cell.alignment = Alignment(vertical="top", wrap_text=isinstance(value, str) and len(value) > 40)
            if j - 1 in date_cols and value:
                cell.number_format = "dd-mmm-yyyy"
            if status_col is not None and j - 1 == status_col and value in STATUS_TINTS:
                cell.fill = PatternFill("solid", fgColor=STATUS_TINTS[value])
    return top + len(rows)


def _autosize(ws, max_width=60):
    widths = {}
    for row in ws.iter_rows():
        for cell in row:
            if cell.value is None:
                continue
            text = cell.value.strftime("%d-%b-%Y") if hasattr(cell.value, "strftime") else str(cell.value)
            widths[cell.column_letter] = max(widths.get(cell.column_letter, 0), len(text))
    for letter, width in widths.items():
        ws.column_dimensions[letter].width = min(max_width, max(10, width + 2))


def _task_sheet(wb, title, frame, r, extra=()):
    """`extra` = [(header, fn(row))]."""
    ws = wb.create_sheet(title)
    header = ["Task", "Status"]
    getters = [lambda row: row["task"], lambda row: row["status"]]
    optional = [
        ("owner", "Owner", lambda row: row["owner"] or "Unassigned"),
        ("workstream", "Workstream", lambda row: row["workstream"]),
        ("priority", "Priority", lambda row: row["priority"]),
        ("due", "Due date", lambda row: row["due"] if row["due"] == row["due"] else None),
        ("progress", "% complete", lambda row: _pct(row["progress"])),
    ]
    for key, label, fn in optional:
        if r.has[key]:
            header.append(label)
            getters.append(fn)
    for label, fn in extra:
        header.append(label)
        getters.append(fn)
    if r.has["notes"]:
        header.append("Notes")
        getters.append(lambda row: row["notes"])

    rows = [[fn(row) for fn in getters] for _, row in frame.iterrows()]
    date_cols = (header.index("Due date"),) if "Due date" in header else ()
    if rows:
        _write_table(ws, 1, header, rows, status_col=1, date_cols=date_cols)
        ws.auto_filter.ref = f"A1:{get_column_letter(len(header))}{len(rows) + 1}"
    else:
        _write_table(ws, 1, header, [])
        ws.cell(row=2, column=1, value="None").font = MUTED_FONT
    ws.freeze_panes = "B2"
    _autosize(ws)
    return ws


def _pct(v):
    return None if v is None or v != v else round(v)


def _breakdown_sheet(wb, title, table, label):
    ws = wb.create_sheet(title)
    header = [label] + list(table.columns)
    rows = [[name] + [int(v) for v in values] for name, values in table.iterrows()]
    _write_table(ws, 1, header, rows)
    ws.freeze_panes = "B2"
    _autosize(ws)

    statuses = [c for c in table.columns if c in STATUS_COLORS]
    chart = BarChart()
    chart.type, chart.grouping, chart.overlap = "bar", "stacked", 100
    chart.title = f"Tasks by {label.lower()} and status"
    chart.y_axis.title = "Tasks"
    chart.y_axis.majorGridlines = None
    chart.x_axis.scaling.orientation = "maxMin"  # keep the table's order top-down
    chart.height, chart.width = max(7, 0.7 * len(rows) + 3), 18
    for j, status in enumerate(statuses, start=2):
        data = Reference(ws, min_col=j, min_row=1, max_row=len(rows) + 1)
        chart.add_data(data, titles_from_data=True)
        series = chart.series[-1]
        series.graphicalProperties = GraphicalProperties(solidFill=_hex(STATUS_COLORS[status]))
        series.graphicalProperties.line.solidFill = "FFFFFF"
    chart.set_categories(Reference(ws, min_col=1, min_row=2, max_row=len(rows) + 1))
    chart.legend.position = "t"
    ws.add_chart(chart, f"{get_column_letter(len(header) + 2)}2")


def _summary_sheet(wb, r):
    ws = wb.active
    ws.title = "Summary"
    ws["A1"] = r.title
    ws["A1"].font = Font(size=18, bold=True)
    sub = [r.period] if r.period else []
    sub.append(f"Status as of {r.as_of:%d %b %Y}")
    ws["A2"] = " · ".join(sub)
    ws["A2"].font = MUTED_FONT

    ws["A4"], ws["B4"] = "Overall health", r.health
    ws["A4"].font = HEADER_FONT
    ws["B4"].font = Font(bold=True, color="FFFFFF" if r.health != "Amber" else "0B0B0B")
    ws["B4"].fill = PatternFill("solid", fgColor=_hex(HEALTH_COLORS[r.health]))
    ws["C4"] = r.health_reason
    ws["C4"].font = MUTED_FONT

    k = r.kpis
    kpis = [
        ("Total tasks", k["total"]),
        ("Complete", k["completion_pct"] / 100),
        ("Done", k["done"]),
        ("In progress", k["in_progress"]),
        ("Not started", k["not_started"]),
        ("On hold", k["on_hold"]),
        ("Blocked", k["blocked"]),
        ("Overdue", k["overdue"]),
        (f"Due in next {DUE_SOON_DAYS} days", k["due_soon"]),
    ]
    if k["avg_progress"] is not None:
        kpis.append(("Average progress", k["avg_progress"] / 100))
    end = _write_table(ws, 6, ["Metric", "Value"], kpis)
    for row in ws.iter_rows(min_row=7, max_row=end, min_col=2, max_col=2):
        for cell in row:
            if ws.cell(row=cell.row, column=1).value in ("Complete", "Average progress"):
                cell.number_format = "0%"

    top = end + 2
    ws.cell(row=top, column=1, value="Highlights").font = HEADER_FONT
    for i, item in enumerate(r.highlights, start=top + 1):
        ws.cell(row=i, column=1, value=f"• {item}")
    top += len(r.highlights) + 2

    status_top = top
    end = _write_table(ws, status_top, ["Status", "Tasks"], r.status_counts, status_col=0)

    chart = BarChart()
    chart.type = "bar"
    chart.title = "Tasks by status"
    chart.legend = None
    chart.y_axis.majorGridlines = None
    chart.x_axis.scaling.orientation = "maxMin"
    chart.add_data(Reference(ws, min_col=2, min_row=status_top, max_row=end), titles_from_data=True)
    chart.set_categories(Reference(ws, min_col=1, min_row=status_top + 1, max_row=end))
    series = chart.series[0]
    for idx, (status, _n) in enumerate(r.status_counts):
        point = DataPoint(idx=idx)
        point.graphicalProperties.solidFill = _hex(STATUS_COLORS[status])
        series.dPt.append(point)
    series.dLbls = DataLabelList()
    series.dLbls.showVal = True
    chart.height, chart.width = 7, 14
    ws.add_chart(chart, f"D{status_top}")

    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 12
    ws.column_dimensions["C"].width = 14


def build_excel(r):
    wb = Workbook()
    _summary_sheet(wb, r)
    if r.by_owner is not None:
        _breakdown_sheet(wb, "By Owner", r.by_owner, "Owner")
    if r.by_workstream is not None:
        _breakdown_sheet(wb, "By Workstream", r.by_workstream, "Workstream")
    _task_sheet(wb, "Blocked", r.blocked, r)
    if r.has["due"]:
        _task_sheet(wb, "Overdue", r.overdue, r, [("Days late", lambda row: int(row["days_overdue"]))])
        _task_sheet(wb, "Due Soon", r.upcoming, r)
    _task_sheet(wb, "All Tasks", r.tasks, r, [("Original status", lambda row: row["status_raw"])])

    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()
