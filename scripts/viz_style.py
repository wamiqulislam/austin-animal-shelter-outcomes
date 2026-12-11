"""One visual identity for every explanatory figure (matplotlib) and interactive chart (plotly).

Palette checked with a colour-vision-deficiency validator: blue/orange/magenta pass all-pairs separation;
the outcome set (aqua, violet, yellow) passes all-pairs; light colours are always paired with direct labels.
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

# ---- palette -----------------------------------------------------------------------------------------------
DOG = "#257de0"          # dogs (blue) - same as the EDA notebook
CAT = "#f47230"          # cats (orange) - same as the EDA notebook
FOCUS = "#d6457f"        # Pit Bull-labelled subgroup (magenta accent)
CONTEXT = "#9c9c9c"      # comparison / context marks
CONTEXT_LIGHT = "#d9d9d9"
INK = "#191919"          # primary text
INK_2 = "#5c5c5c"        # secondary text
GRID = "#e8e8e8"
OUTCOME = {"Adoption": "#00b894", "Return to Owner": "#6a4ce2", "Transfer": "#f2a600", "Other exits": "#cfcfcf"}
FONT = "Segoe UI"

SOURCE = "Source: Austin Animal Center intakes & outcomes (City of Austin Open Data), Oct 2013 – May 2025. Analysis: project team."


def apply():
    mpl.rcParams.update({
        "font.family": FONT, "font.size": 11, "text.color": INK,
        "axes.edgecolor": "#bdbdbd", "axes.linewidth": 0.8, "axes.labelcolor": INK_2, "axes.labelsize": 10.5,
        "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 12, "axes.titleweight": "semibold",
        "axes.titlelocation": "left", "axes.titlecolor": INK, "axes.titlepad": 8,
        "xtick.color": INK_2, "ytick.color": INK_2, "xtick.labelsize": 10, "ytick.labelsize": 10,
        "xtick.major.size": 0, "ytick.major.size": 0,
        "axes.grid": False, "grid.color": GRID, "grid.linewidth": 0.8,
        "legend.frameon": False, "legend.fontsize": 10,
        "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
        "figure.dpi": 110, "svg.fonttype": "none",
    })


def headline(fig, title, subtitle=None, y=0.985):
    """Left-aligned takeaway title + grey subtitle, placed in figure coordinates."""
    fig.text(0.012, y, title, ha="left", va="top", fontsize=15.5, fontweight="bold", color=INK)
    if subtitle:
        fig.text(0.012, y - 0.065 * (6.0 / fig.get_figheight()), subtitle, ha="left", va="top", fontsize=11, color=INK_2)


def footnote(fig, text=SOURCE, y=0.012):
    fig.text(0.012, y, text, ha="left", va="bottom", fontsize=8.3, color="#8a8a8a")


def ygrid(ax):
    ax.yaxis.grid(True)
    ax.set_axisbelow(True)


def xgrid(ax):
    ax.xaxis.grid(True)
    ax.set_axisbelow(True)


def save(fig, name, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_dir / f"{name}.png", dpi=220)
    fig.savefig(out_dir / f"{name}.svg")
    plt.close(fig)
    return out_dir / f"{name}.png"


# ---- plotly template --------------------------------------------------------------------------------------
def plotly_layout(title, subtitle=""):
    t = f"<b>{title}</b>" + (f"<br><span style='font-size:13px;color:{INK_2}'>{subtitle}</span>" if subtitle else "")
    return dict(
        title=dict(text=t, x=0.01, xanchor="left", y=0.97, yanchor="top", font=dict(size=19, color=INK, family=FONT)),
        font=dict(family=f"{FONT}, Segoe UI, Arial, sans-serif", size=13, color=INK),
        paper_bgcolor="white", plot_bgcolor="white",
        hoverlabel=dict(bgcolor="white", bordercolor="#bdbdbd", font=dict(family=FONT, size=13, color=INK)),
        margin=dict(l=70, r=40, t=120, b=90),
    )


def plotly_axes(fig):
    fig.update_xaxes(showgrid=False, linecolor="#bdbdbd", ticks="", tickfont=dict(color=INK_2))
    fig.update_yaxes(showgrid=True, gridcolor=GRID, zeroline=False, linecolor="#bdbdbd", ticks="", tickfont=dict(color=INK_2))
    return fig
