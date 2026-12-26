"""Draw the paper's figures from results.json and the official data.

    python paper/experiments/make_figures.py

Writes PDF figures to paper/latex/figures/. Colours are the first three
slots of a colour-blind-checked categorical palette; text stays in neutral
inks, and every series is named on the figure, not by colour alone.
"""

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.collections import PolyCollection  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
OUT = REPO / "paper" / "latex" / "figures"
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(HERE))
from run_all import afghan_post_geojson, natural_earth_10m  # noqa: E402

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
TEXT, MUTED, GRID, SURFACE = "#191919", "#666666", "#e3e3e3", "#ffffff"

plt.rcParams.update({
    "font.family": "Noto Sans", "font.size": 8, "axes.edgecolor": MUTED, "axes.labelcolor": TEXT,
    "xtick.color": MUTED, "ytick.color": TEXT, "axes.spines.top": False, "axes.spines.right": False,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0, "pdf.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
})

R = json.loads((HERE / "results.json").read_text(encoding="utf-8"))["experiments"]
VERSIONS = [("before audit", ORANGE), ("before coherence work", AQUA), ("current", BLUE)]


def dot_panel(ax, results, title):
    """One row per check, one dot per version, on a 0-100% axis."""
    rows = [k for k in results["current"] if k != "n"]
    y = range(len(rows))[::-1]
    for yi, row in zip(y, rows, strict=False):
        values = [results[v][row] * 100 for v, _ in VERSIONS]
        ax.plot([min(values), max(values)], [yi, yi], color=GRID, lw=2, zorder=1, solid_capstyle="round")
    for (version, colour), offset in zip(VERSIONS, (0.18, 0, -0.18), strict=False):
        xs = [results[version][row] * 100 for row in rows]
        ax.scatter(xs, [yi + offset for yi in y], s=26, color=colour, edgecolor=SURFACE, linewidth=1.2,
                   zorder=3, label=version)
    ax.set_yticks(list(y), rows)
    ax.set_xlim(-3, 103)
    ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.set_title(title, loc="left", fontsize=8.5, color=TEXT, fontweight="semibold")


def fig_versions():
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.3, 6.0), gridspec_kw={"height_ratios": [12, 7], "hspace": 0.35})
    dot_panel(a, R["E12_validation_over_versions"]["results"],
              "(a) Values accepted by independent validators")
    dot_panel(b, R["E11_coherence"]["results"], "(b) Records that pass each coherence rule")
    handles, labels = a.get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.55, 0.955),
               handletextpad=0.3, columnspacing=1.4)
    fig.savefig(OUT / "versions.pdf")
    plt.close(fig)


def _rings(geometry):
    polygons = geometry["coordinates"] if geometry["type"] == "MultiPolygon" else [geometry["coordinates"]]
    return [polygon[0] for polygon in polygons]


def fig_map():
    """Official postcode areas, shaded by the villages the library places in each."""
    from pashto_toolkit.fake.providers.address.postcodes import DISTRICT
    from pashto_toolkit.fake.providers.address.villages import by_postcode

    villages = {code: len(v) for code, v in by_postcode().items()}
    rural = {c for codes in DISTRICT.values() for c in codes}
    features = json.loads(afghan_post_geojson().read_text(encoding="utf-8"))["features"]
    shaded, counts, plain = [], [], []
    for f in features:
        code = str(f["properties"]["postal_code"])
        for ring in _rings(f["geometry"]):
            if code in villages:
                shaded.append(ring)
                counts.append(villages[code])
            else:
                plain.append(ring)
    ne = json.loads(natural_earth_10m().read_text(encoding="utf-8"))
    outline = _rings(next(x for x in ne["features"] if x["properties"].get("ADM0_A3") == "AFG")["geometry"])

    fig, ax = plt.subplots(figsize=(6.3, 4.6))
    ramp = LinearSegmentedColormap.from_list("blue", ["#d6e7fa", "#6aa8ee", BLUE, "#0f4c96"])
    ax.add_collection(PolyCollection(plain, facecolor="#f1f1f1", edgecolor="#cfcfcf", linewidth=0.15))
    pc = PolyCollection(shaded, array=counts, cmap=ramp, edgecolor=SURFACE, linewidth=0.15)
    pc.set_clim(0, 120)
    ax.add_collection(pc)
    for ring in outline:
        xs, ys = zip(*ring, strict=False)
        ax.plot(xs, ys, color=TEXT, lw=0.6)
    ax.set_xlim(60.4, 75.1)
    ax.set_ylim(29.3, 38.6)
    ax.set_aspect(1 / 0.82)
    ax.axis("off")
    bar = fig.colorbar(pc, ax=ax, shrink=0.55, pad=0.01, extend="max")
    bar.set_label("Villages in the postcode area", color=TEXT)
    bar.outline.set_visible(False)
    bar.ax.tick_params(colors=MUTED, width=0)
    linked = sum(1 for c in rural if c in villages)
    print(f"map: {sum(villages.values()):,} villages in {linked} of {len(rural)} rural postcode areas")
    fig.savefig(OUT / "map.pdf")
    plt.close(fig)


def fig_performance():
    """Calls per second, one panel per formatter; the library in blue, others grey."""
    rows = R["E9_performance"]["calls_per_second"]
    labels = list(rows)
    fig, axes = plt.subplots(1, 3, figsize=(6.3, 1.9), sharey=True, gridspec_kw={"wspace": 0.12})
    for ax, method in zip(axes, ("name", "address", "phone_number"), strict=False):
        values = [rows[label][method] / 1000 for label in labels]
        colours = [BLUE if label.startswith("Pashto Faker") else "#b9b9b9" for label in labels]
        y = range(len(labels))[::-1]
        ax.barh(list(y), values, color=colours, height=0.6)
        for yi, v in zip(y, values, strict=False):
            ax.text(v + max(values) * 0.02, yi, f"{v:,.0f}k", va="center", fontsize=7, color=TEXT)
        ax.set_xlim(0, max(values) * 1.3)
        ax.set_xticks([])
        ax.spines["bottom"].set_visible(False)
        ax.set_title(f"{method.replace('_', ' ')}()", loc="left", fontsize=8, color=TEXT)
    axes[0].set_yticks(list(range(len(labels))[::-1]), labels)
    fig.text(0.5, -0.04, "Thousands of calls per second (median of five runs)", ha="center", color=MUTED, fontsize=7)
    fig.savefig(OUT / "performance.pdf")
    plt.close(fig)


def fig_coverage():
    """Villages and districts with official postcodes, per province."""
    per = R["E13_coverage"]["per_province"]
    names = sorted(per, key=lambda p: per[p]["villages"])
    fig, ax = plt.subplots(figsize=(6.3, 4.4))
    y = range(len(names))
    values = [per[p]["villages"] for p in names]
    ax.barh(list(y), values, color=BLUE, height=0.62)
    for yi, p in zip(y, names, strict=False):
        d = per[p]
        label = f"{d['villages']:,}   ({d['districts_with_postcode']}/{d['districts']} districts)"
        ax.text(d["villages"] + 12, yi, label, va="center", fontsize=6.5, color=MUTED)
    ax.set_yticks(list(y), names, fontsize=7)
    ax.set_xlim(0, max(values) * 1.35)
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.set_xlabel("Villages placed in official postcode areas (districts with an official postcode in brackets)",
                  color=MUTED, fontsize=7)
    fig.savefig(OUT / "coverage.pdf")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fig_versions()
    fig_map()
    fig_performance()
    fig_coverage()
    print("wrote", sorted(p.name for p in OUT.glob("*.pdf")))
