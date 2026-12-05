import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from io import BytesIO

def draw_line_chart(rows):
    fig, ax = plt.subplots()
    try:
        ax.plot([r["day"] for r in rows], [r["totals_expense"] for r in rows], marker="o")
        ax.set_title("Expenses by day")
        ax.set_xlabel("Day")
        ax.set_ylabel("Total expense")
        fig.autofmt_xdate()
        buf = BytesIO()
        fig.savefig(buf, format="png")
        buf.seek(0)
    finally:
        plt.close(fig)
    return buf.getvalue()
