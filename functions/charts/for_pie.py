import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from io import BytesIO

def draw_pie_chart(rows):
    fig, ax = plt.subplots()
    try:
        ax.pie([r["total"] for r in rows], labels=[r["category"] for r in rows], autopct="%1.1f%%")
        ax.axis("equal")
        ax.set_title("Expenses by category")
        buf = BytesIO()
        fig.savefig(buf, format="png")
        buf.seek(0)
    finally:
        plt.close(fig)
    return buf.getvalue()
