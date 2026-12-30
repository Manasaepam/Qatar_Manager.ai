"""Static PNG charts for the PDF report (matplotlib)."""
import io

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .analysis import STATUS_COLORS  # noqa: E402

SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK_2 = "#52514e"
MUTED = "#898781"
GRID = "#e1e0d9"
BASELINE = "#c3c2b7"

plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans", "sans-serif"],
    "font.size": 9,
    "text.color": INK,
    "axes.labelcolor": INK_2,
    "xtick.color": MUTED,
    "ytick.color": INK_2,
})


def _axes(height):
    fig, ax = plt.subplots(figsize=(7.2, height), dpi=200)
    fig.patch.set_facecolor(SURFACE)
    ax.set_facecolor(SURFACE)
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(BASELINE)
    ax.tick_params(axis="both", length=0)
    ax.xaxis.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    return fig, ax


def _png(fig):
    buf = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", facecolor=SURFACE)
    plt.close(fig)
    return buf.getvalue()


def status_chart(report):
    """Horizontal bars, one per status, each directly labelled with its count."""
    rows = report.status_counts
    fig, ax = _axes(0.35 * len(rows) + 0.6)
    labels = [s for s, _ in rows][::-1]
    values = [n for _, n in rows][::-1]
    bars = ax.barh(labels, values, height=0.6,
                   color=[STATUS_COLORS[s] for s in labels],
                   edgecolor=SURFACE, linewidth=1.5)
    total = report.kpis["total"] or 1
    for bar, n in zip(bars, values):
        ax.text(bar.get_width() + max(values) * 0.01, bar.get_y() + bar.get_height() / 2,
                f"{n}  ({round(100 * n / total)}%)", va="center", color=INK_2, fontsize=8)
    ax.set_xlim(0, max(values) * 1.18)
    ax.xaxis.get_major_locator().set_params(integer=True)
    return _png(fig)


def breakdown_chart(table, max_rows=12):
    """Stacked horizontal bars by status for each owner / workstream."""
    table = table.head(max_rows)
    statuses = [c for c in table.columns if c in STATUS_COLORS]
    fig, ax = _axes(0.32 * len(table) + 0.9)
    names = list(table.index)[::-1]
    left = [0] * len(names)
    for status in statuses:
        values = list(table[status])[::-1]
        ax.barh(names, values, left=left, height=0.62, label=status,
                color=STATUS_COLORS[status], edgecolor=SURFACE, linewidth=1.5)
        left = [a + b for a, b in zip(left, values)]
    for y, total in enumerate(left):
        ax.text(total + max(left) * 0.01, y, str(total), va="center", color=INK_2, fontsize=8)
    ax.set_xlim(0, max(left) * 1.1)
    ax.xaxis.get_major_locator().set_params(integer=True)
    ax.legend(ncol=len(statuses), loc="lower left", bbox_to_anchor=(0, 1.0), frameon=False,
              fontsize=8, handlelength=1, handleheight=1, labelcolor=INK_2)
    return _png(fig)
