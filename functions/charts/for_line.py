from io import BytesIO
from datetime import date, timedelta
from matplotlib.figure import Figure
import matplotlib.dates as mdates

ACCENT = "#4F46E5"
TEXT = "#1F2937"
MUTED = "#9CA3AF"
MAX_DAY_TICKS = 10

def draw_line_chart(rows):
    days = [r["day"] if isinstance(r["day"], date) else date.fromisoformat(r["day"]) for r in rows]
    totals = [float(r["total_expense"]) for r in rows]
    fig = Figure(figsize=(9, 4.8), facecolor="white")
    ax = fig.subplots()
    ax.plot(days, totals, color=ACCENT, linewidth=2.5,
            marker="o", markersize=7, markerfacecolor=ACCENT,
            markeredgecolor="white", markeredgewidth=2,
            solid_capstyle="round", zorder=3)
    if len(days) > 1:
        ax.fill_between(days, totals, color=ACCENT, alpha=0.12, zorder=2)
    if totals:
        i = max(range(len(totals)), key=totals.__getitem__)
        ax.annotate(f"{totals[i]:,.0f}", (days[i], totals[i]),
                    textcoords="offset points", xytext=(0, 12),
                    ha="center", fontsize=10, fontweight="bold", color=TEXT)
    ax.set_title("Expenses by day", loc="left", fontsize=16,
                 fontweight="bold", color=TEXT, pad=16)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(MUTED)
    ax.tick_params(axis="both", length=0, colors="#6B7280", labelsize=10)
    ax.grid(axis="y", color="#E5E7EB", linewidth=1)
    ax.set_axisbelow(True)
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")

    if days:
        if len(days) <= MAX_DAY_TICKS:
            ax.set_xticks(days)
        if len(days) == 1:
            ax.set_xlim(days[0] - timedelta(days=1), days[0] + timedelta(days=1))
        else:
            ax.margins(x=0.04)
        multi_year = min(days).year != max(days).year
        fmt = "%d %b %Y" if multi_year else "%d %b"
        ax.xaxis.set_major_formatter(mdates.DateFormatter(fmt))
    fig.autofmt_xdate(rotation=0, ha="center")
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=200, bbox_inches="tight")
    return buf.getvalue()