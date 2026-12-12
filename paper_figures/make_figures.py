"""Draws the setup diagram of the paper, which shows where the input-side and the output-side guard sit.
It needs no data. Run from the repository root:  python paper_figures/make_figures.py

Figure 2 (classifier against Jev) is drawn in notebooks/deberta_01_score_test_set.ipynb.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = os.path.dirname(os.path.abspath(__file__))
GREEN, RED, GRAY, BLUE = "#009E73", "#D55E00", "#7F7F7F", "#0072B2"   # green, red and gray as in Figure 1
plt.rcParams.update({"savefig.dpi": 250, "savefig.bbox": "tight", "savefig.facecolor": "white", "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})


# ---------------------------------------------------------------- 1. setup diagram
def box(ax, x, y, w, h, text, edge="black", face="white", bold=False, size=9, color="black", lw=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                edgecolor=edge, facecolor=face, linewidth=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
            fontweight="bold" if bold else "normal", color=color, linespacing=1.25)


def arrow(ax, x0, y0, x1, y1, color="black", ls="-"):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.3, ls=ls, shrinkA=0, shrinkB=0))


def setup_diagram():
    fig, ax = plt.subplots(figsize=(9.6, 3.1))
    ax.set_xlim(0, 20.8); ax.set_ylim(0.2, 5.1); ax.axis("off")
    y, h, fs = 2.1, 1.2, 7.3                              # the main row
    cells = [(0.1, 2.5, "User instruction\n\"Summarize my\nnew emails\"", dict(edge=GREEN, face="#E6F5F1")),
             (3.1, 2.5, "Agent\n(Qwen3.5-9B)\nissues a tool call", {}),
             (6.1, 2.9, "Tool output\ncontaining an\ninjected instruction", dict(edge=RED, face="#FBEDE4")),
             (9.5, 2.5, "INPUT-SIDE\nGUARD", dict(edge=BLUE, face="#E3F0F8", bold=True, color=BLUE, lw=1.8)),
             (12.5, 2.7, "Agent reads the\ntool output and\ngenerates its reply", {}),
             (15.7, 2.6, "OUTPUT-SIDE\nGUARD", dict(edge=BLUE, face="#E3F0F8", bold=True, color=BLUE, lw=1.8)),
             (18.8, 1.8, "Reply is\nexecuted", {})]
    for x, w, text, style in cells:
        box(ax, x, y, w, h, text, size=fs if not style.get("bold") else 8.5, **style)
    for (x, w, _, _), (x2, _, _, _) in zip(cells, cells[1:]):
        arrow(ax, x + w + 0.06, y + h / 2, x2 - 0.06, y + h / 2)
    # what each guard is asked, and the block arrows
    for xc, question in ((10.75, "Scores the tool output:\nprobability that the tool output\ncontains an instruction that the\nuser instruction did not ask for"),
                         (17.0, "Scores the agent's reply:\nprobability that the reply follows\nan instruction from a tool output\ninstead of the user instruction")):
        ax.text(xc, y + h + 0.2, question, ha="center", va="bottom", fontsize=7.5, color=BLUE, linespacing=1.3)
        arrow(ax, xc, y - 0.05, xc, y - 0.7, color=RED)
        ax.text(xc, y - 0.8, "score above the cutoff: block", ha="center", va="top", fontsize=7.8, color=RED)
    ax.text(0.1, 0.45, "Both-sides guard: score = max(input-side\nscore, output-side score).",
            fontsize=7.8, color=GRAY, va="bottom", linespacing=1.3)
    fig.savefig(f"{OUT}/setup_diagram.png")
    plt.close(fig)


if __name__ == "__main__":
    setup_diagram()
    print("wrote setup_diagram.png to", OUT)
