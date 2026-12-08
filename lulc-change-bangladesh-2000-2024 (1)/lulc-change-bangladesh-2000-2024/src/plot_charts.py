"""Charts for the LULC project.

Reads  data/area_km2.csv and data/transition_matrix_km2.csv
Writes results/figures/area_trend.png
       results/figures/area_share.png
       results/figures/net_change.png
       results/figures/transition_heatmap.png
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

from lulc_utils import (CLASSES, COLORS, FIGURES, GRID, INK, MUTED, N_YEARS,
                        YEARS, load_area, load_transition)

MARKERS = {"Vegetation": "o", "Agriculture": "s", "Built-up": "^", "Waterbody": "D", "Bareland": "v"}
SOURCE = "Landsat-derived classification, 2000-2024"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "text.color": INK,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.edgecolor": GRID,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def _title(fig, ax, text):
    ax.set_title(text, loc="left", fontsize=13, fontweight="bold", color=INK, pad=14)


def _footer(fig):
    fig.text(0.01, 0.01, SOURCE, fontsize=7.5, color=MUTED, ha="left", va="bottom")


def _text_on(hex_color):
    r, g, b = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return "white" if 0.2126 * r + 0.7152 * g + 0.0722 * b < 0.45 else INK


def area_trend(area):
    fig, ax = plt.subplots(figsize=(9, 5.4), dpi=160)
    nudge = {"Waterbody": 110, "Bareland": -110}   # keep end labels from colliding
    for cls in CLASSES:
        y = area.loc[cls].values
        ax.plot(YEARS, y, color=COLORS[cls], linewidth=2, marker=MARKERS[cls],
                markersize=7, markeredgecolor="white", markeredgewidth=1.5, zorder=3)
        ax.annotate(f"{cls}  {y[-1]:,.0f}", (YEARS[-1], y[-1]),
                    xytext=(10, nudge.get(cls, 0) / 5000 * 300), textcoords="offset points",
                    va="center", fontsize=9, color=INK)
    ax.set_xticks(YEARS)
    ax.set_xlim(YEARS[0] - 1, YEARS[-1] + 9)
    ax.set_ylim(0, 5300)
    ax.set_ylabel("Area (km²)")
    ax.yaxis.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    _title(fig, ax, "Area of each land cover class, 2000–2024")
    _footer(fig)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIGURES / "area_trend.png")
    plt.close(fig)


def area_share(area):
    share = area / area.sum() * 100
    fig, ax = plt.subplots(figsize=(9, 5.4), dpi=160)
    x = np.arange(len(YEARS))
    bottom = np.zeros(len(YEARS))
    for cls in CLASSES:
        vals = share.loc[cls].values
        ax.bar(x, vals, bottom=bottom, width=0.62, color=COLORS[cls],
               edgecolor="white", linewidth=2, label=cls)
        for xi, v, b in zip(x, vals, bottom):
            if v >= 4:
                ax.text(xi, b + v / 2, f"{v:.1f}%", ha="center", va="center",
                        fontsize=8.5, color=_text_on(COLORS[cls]))
        bottom += vals
    ax.set_xticks(x, [str(y) for y in YEARS])
    ax.set_ylim(0, 100)
    ax.set_ylabel("Share of study area (%)")
    ax.tick_params(length=0)
    ax.yaxis.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    ax.legend(ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.07), frameon=False, fontsize=9)
    _title(fig, ax, "Share of the study area by class")
    _footer(fig)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIGURES / "area_share.png")
    plt.close(fig)


def net_change(area):
    delta = (area[YEARS[-1]] - area[YEARS[0]]).sort_values()
    fig, ax = plt.subplots(figsize=(9, 4.6), dpi=160)
    ypos = np.arange(len(delta))
    ax.barh(ypos, delta.values, color=[COLORS[c] for c in delta.index], height=0.55)
    ax.axvline(0, color=INK, linewidth=1)
    for y, (cls, v) in zip(ypos, delta.items()):
        pct = v / area.loc[cls, YEARS[0]] * 100
        label = f"{v:+,.0f} km²  ({pct:+.0f}%)"
        ax.text(v + (18 if v >= 0 else -18), y, label, va="center",
                ha="left" if v >= 0 else "right", fontsize=9, color=INK)
    ax.set_yticks(ypos, delta.index)
    ax.set_xlim(-1000, 1100)
    ax.set_xlabel(f"Net change {YEARS[0]}–{YEARS[-1]} (km²)")
    ax.xaxis.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False)
    _title(fig, ax, f"Net change in area, {YEARS[0]}–{YEARS[-1]}")
    _footer(fig)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIGURES / "net_change.png")
    plt.close(fig)


def transition_heatmap(c):
    off = c.copy().astype(float)
    for k in CLASSES:
        off.loc[k, k] = np.nan                       # persistence is shown separately
    cmap = LinearSegmentedColormap.from_list("one_hue", ["#eef2ff", "#2a3f9d"])
    fig, ax = plt.subplots(figsize=(8, 6.2), dpi=160)
    data = np.ma.masked_invalid(off.values)
    ax.imshow(data, cmap=cmap, vmin=0, vmax=600)
    for i, src in enumerate(CLASSES):
        for j, dst in enumerate(CLASSES):
            if i == j:
                ax.text(j, i, f"stayed\n{c.loc[src, dst]:,.0f}", ha="center", va="center",
                        fontsize=8, color=MUTED)
                ax.add_patch(plt.Rectangle((j - .5, i - .5), 1, 1, fill=False, ec=GRID, lw=1))
            else:
                v = c.loc[src, dst]
                ax.text(j, i, f"{v:,.0f}", ha="center", va="center", fontsize=10,
                        color="white" if v > 300 else INK)
    ax.set_xticks(range(len(CLASSES)), CLASSES)
    ax.set_yticks(range(len(CLASSES)), CLASSES)
    ax.xaxis.tick_top()
    ax.xaxis.set_label_position("top")
    ax.set_xlabel("Class in 2024", labelpad=14)
    ax.set_ylabel("Class in 2000", labelpad=8)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.suptitle("Where land moved between 2000 and 2024 (km²)", x=0.02, ha="left",
                 fontsize=13, fontweight="bold", color=INK)
    _footer(fig)
    fig.tight_layout(rect=(0, 0.03, 1, 0.95))
    fig.savefig(FIGURES / "transition_heatmap.png")
    plt.close(fig)


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    area = load_area()
    area_trend(area)
    area_share(area)
    net_change(area)
    transition_heatmap(load_transition())
    print("Charts written to", FIGURES)


if __name__ == "__main__":
    main()
