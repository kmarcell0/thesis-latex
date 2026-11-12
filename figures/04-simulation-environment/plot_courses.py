"""Top-down plots of the three simulated courses (full, big, mixed).

Reads the true buoy maps and the follower routes from the simulation
repository and writes one vector PDF per course next to this script.

Run from the repository root (needs matplotlib and PyYAML):
    nix shell --impure --expr 'with import <nixpkgs> {}; \
        python3.withPackages (p: [p.matplotlib p.pyyaml])' \
        -c python3 latex/figures/04-simulation-environment/plot_courses.py \
        docker-sym/ws/src/asv_sim/config
"""

import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import yaml  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

OUT = Path(__file__).resolve().parent
TEXT_WIDTH_IN = 160 / 25.4  # A4 minus 30 mm inner + 20 mm outer margin

# Buoy colours are the real colours of the buoys, not a categorical palette.
# Red and green differ in lightness so they stay apart for deuteranopes
# (dataviz validator: CVD dE 20.1); the dark outline gives yellow and green
# their contrast against the white page.
FILL = {"red": "#a8281e", "green": "#3fb860", "black": "#262626", "yellow": "#f0c419"}
EDGE = "#1a1a1a"
INK = "#1a1a1a"
MUTED = "#6b6b6b"
GRID = "#e4e4e2"
ROUTE = "#7a7a7a"

# Shape encodes the buoy class (sizes are symbolic, not to scale).
CLASS_STYLE = {
    "Sur-Mark": dict(marker="^", s=46),
    "A-2": dict(marker="o", s=30),
    "A-0": dict(marker="o", s=12),
    "indicator": dict(marker="D", s=26),
    "other": dict(marker="s", s=60),
}
CLASS_LABEL = {
    "Sur-Mark": "Sur-Mark",
    "A-2": "Polyform A-2",
    "A-0": "Polyform A-0",
    "indicator": "Indicator buoy",
    "other": "Vessel (not mapped)",
}
COLOUR_LABEL = {"red": "Red", "green": "Green", "black": "Black", "yellow": "Yellow"}

TASK_LABEL = {
    "task1_entry_exit": "Task 1",
    "task2_debris_clearance": "Task 2",
    "task3_speed_challenge": "Task 3",
    "task5_marina": "Task 5",
}


def use_thesis_font():
    """Use the thesis body font (TeX Gyre Pagella) if TeX Live can find it."""
    try:
        paths = subprocess.run(
            ["kpsewhich", "texgyrepagella-regular.otf", "texgyrepagella-italic.otf"],
            capture_output=True, text=True, check=True,
        ).stdout.split()
        for path in paths:
            font_manager.fontManager.addfont(path)
        family = font_manager.FontProperties(fname=paths[0]).get_name()
    except (OSError, subprocess.CalledProcessError):
        family = "serif"
    plt.rcParams.update(
        {
            "font.family": family,
            "mathtext.fontset": "custom",
            "mathtext.rm": family,
            "mathtext.it": family + ":italic",
            "font.size": 9,
            "axes.labelsize": 9,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
            "axes.edgecolor": MUTED,
            "axes.linewidth": 0.6,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "xtick.labelcolor": INK,
            "ytick.labelcolor": INK,
            "axes.labelcolor": INK,
            "pdf.fonttype": 3,  # TeX Gyre fonts are CFF-flavoured OTF; Type 42 embeds it wrongly
        }
    )


def load_route(path):
    params = yaml.safe_load(path.read_text())["waypoint_follower"]["ros__parameters"]
    return params["waypoints_x"], params["waypoints_y"]


def plot_course(buoys, route, title_tasks, limits, figsize, out_name):
    fig, ax = plt.subplots(figsize=figsize, layout="constrained")
    draw_course(ax, buoys, route, title_tasks, limits)
    add_legend(fig, buoys)
    fig.savefig(OUT / out_name)
    plt.close(fig)
    print("wrote", OUT / out_name)


def plot_stacked(panels, figsize, out_name):
    """Several courses stacked vertically, sharing one legend."""
    fig, axes = plt.subplots(len(panels), 1, figsize=figsize, layout="constrained",
                             sharex=True)
    all_buoys = []
    for ax, (title, buoys, route, limits) in zip(axes, panels):
        draw_course(ax, buoys, route, False, limits)
        ax.set_title(title, loc="left", fontsize=9, color=INK)
        all_buoys += buoys
    for ax in axes[:-1]:
        ax.set_xlabel("")
        ax.tick_params(labelbottom=True)
    add_legend(fig, all_buoys)
    fig.savefig(OUT / out_name)
    plt.close(fig)
    print("wrote", OUT / out_name)


def draw_course(ax, buoys, route, title_tasks, limits):
    ax.set_aspect("equal")
    ax.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)

    rx, ry = route
    ax.plot(rx, ry, color=ROUTE, linewidth=1.0, linestyle=(0, (4, 2)), zorder=1)
    ax.plot(0, 0, marker="*", markersize=9, color=INK, zorder=4, linestyle="none")

    for cls, style in CLASS_STYLE.items():
        group = [b for b in buoys if b["class"] == cls]
        if not group:
            continue
        ax.scatter(
            [b["x"] for b in group],
            [b["y"] for b in group],
            c=[FILL[b["colour"]] for b in group],
            edgecolors=EDGE,
            linewidths=0.5,
            zorder=3,
            **style,
        )

    if title_tasks:
        tasks = {}
        for b in buoys:
            tasks.setdefault(b["name"].split("::")[0], []).append(b)
        for key, group in tasks.items():
            xs = [b["x"] for b in group]
            ys = [b["y"] for b in group]
            ax.annotate(TASK_LABEL.get(key, key), (sum(xs) / len(xs), max(ys)),
                        xytext=(0, 10), textcoords="offset points", ha="center",
                        fontsize=8, color=MUTED, style="italic")

    ax.set_xlim(*limits[0])
    ax.set_ylim(*limits[1])
    ax.set_xlabel(r"East $x$ [m]")
    ax.set_ylabel(r"North $y$ [m]")


def add_legend(fig, buoys):

    classes = [c for c in CLASS_STYLE if any(b["class"] == c for b in buoys)]
    colours = [c for c in FILL if any(b["colour"] == c for b in buoys)]
    shapes = [
        Line2D([], [], linestyle="none", marker=CLASS_STYLE[c]["marker"],
               markersize=CLASS_STYLE[c]["s"] ** 0.5, markerfacecolor="white",
               markeredgecolor=EDGE, markeredgewidth=0.6, label=CLASS_LABEL[c])
        for c in classes
    ]
    swatches = [
        Line2D([], [], linestyle="none", marker="o", markersize=6,
               markerfacecolor=FILL[c], markeredgecolor=EDGE, markeredgewidth=0.5,
               label=COLOUR_LABEL[c])
        for c in colours
    ]
    other = [
        Line2D([], [], color=ROUTE, linewidth=1.0, linestyle=(0, (4, 2)),
               label="Follower route"),
        Line2D([], [], linestyle="none", marker="*", markersize=8, color=INK,
               label="Spawn"),
    ]
    # One column per legend group (shape, colour, other); the legend fills
    # column by column, so pad each group to the same length.
    rows = max(len(shapes), len(swatches), len(other))
    blank = Line2D([], [], linestyle="none", label=" ")
    handles = []
    for group in (shapes, swatches, other):
        handles += group + [blank] * (rows - len(group))
    fig.legend(handles=handles, loc="outside lower center", ncol=3, frameon=False,
               handletextpad=0.4, columnspacing=1.2)


def main():
    config = Path(sys.argv[1] if len(sys.argv) > 1 else "docker-sym/ws/src/asv_sim/config")
    use_thesis_font()

    def buoys(name):
        return yaml.safe_load((config / f"buoys_gt{name}.yaml").read_text())["buoys"]

    task_route = load_route(config / "task1_route.yaml")
    # The lidar route runs the same lap twice; draw one lap (spawn + 10 points).
    lidar_route = tuple(v[:11] for v in load_route(config / "lidar_route.yaml"))

    w = TEXT_WIDTH_IN
    plot_course(buoys(""), task_route, True, ((-4, 56), (-34, 42)),
                (0.68 * w, 0.68 * w * 1.42), "course_full.pdf")
    plot_course(buoys("_big"), lidar_route, False, ((-3, 57), (-15, 15)),
                (w, 0.62 * w), "course_big.pdf")
    plot_course(buoys("_mixed"), lidar_route, False, ((-3, 57), (-15, 15)),
                (w, 0.62 * w), "course_mixed.pdf")
    lim = ((-3, 57), (-15, 15))
    plot_stacked([("(a) big", buoys("_big"), lidar_route, lim),
                  ("(b) mixed", buoys("_mixed"), lidar_route, lim)],
                 (w, 1.12 * w), "course_lidar.pdf")


if __name__ == "__main__":
    main()
