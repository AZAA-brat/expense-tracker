from io import BytesIO
from matplotlib.figure import Figure
from matplotlib.colors import LinearSegmentedColormap

ACCENT_DARK = "#312E81"
ACCENT_LIGHT = "#C7D2FE"
TEXT = "#1F2937"
MUTED = "#6B7280"

def draw_pie_chart(rows):
    items = [(r["category"], float(r["total"])) for r in rows if float(r["total"]) > 0]
    items.sort(key=lambda x: x[1], reverse=True)

    fig = Figure(figsize=(9, 4.8), facecolor="white")
    ax = fig.subplots()
    ax.set_title("Expenses by category", loc="left", fontsize=16,
                 fontweight="bold", color=TEXT, pad=16)

    if not items:
        ax.text(0.5, 0.5, "No data", ha="center", va="center",
                fontsize=14, color=MUTED, transform=ax.transAxes)
        ax.axis("off")
    else:
        names = [n for n, _ in items]
        values = [v for _, v in items]
        total = sum(values)

        cmap = LinearSegmentedColormap.from_list("accent", [ACCENT_DARK, ACCENT_LIGHT])
        n = len(values)
        colors = [cmap(i / (n - 1)) if n > 1 else cmap(0.0) for i in range(n)]

        wedges, _ = ax.pie(
            values, colors=colors, startangle=90, counterclock=False,
            wedgeprops={"width": 0.38, "edgecolor": "white", "linewidth": 2},
        )
        ax.set_aspect("equal")

        ax.text(0, 0.07, f"{total:,.0f}", ha="center", va="center",
                fontsize=20, fontweight="bold", color=TEXT)
        ax.text(0, -0.13, "UZS", ha="center", va="center",
                fontsize=11, color=MUTED)

        labels = [f"{name}  :  {v / total * 100:.1f}%" for name, v in items]
        ax.legend(wedges, labels, loc="center left", bbox_to_anchor=(1.0, 0.5),
                  frameon=False, fontsize=11, labelcolor=TEXT,
                  handlelength=1.0, handleheight=1.0, labelspacing=0.9)

    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=200, bbox_inches="tight")
    return buf.getvalue()