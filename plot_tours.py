"""Draw the shortest 200-city tour each solver found, in a light and a dark version."""

import json
from pathlib import Path

import matplotlib.pyplot as plt

from run_experiments import ROOT, RUNS
from tsp import annealing, ant_colony, greedy_two_opt
from tsp.tour import distance_matrix, tour_length

THEMES = {"light": ("#ffffff", "#191919", "#666666", "#257de0"), "dark": ("#191919", "#efefef", "#9c9c9c", "#338ced")}


def main():
    points = json.loads(Path(ROOT / "data/instances.json").read_text())["200"]
    dist = distance_matrix(points)

    def shortest(solve):
        return min((solve(dist, seed) for seed in range(RUNS)), key=lambda t: tour_length(t, dist))

    tours = {
        "Greedy + 2-opt": greedy_two_opt.solve(dist),
        "Ant colony": shortest(ant_colony.solve),
        "Simulated annealing": shortest(annealing.solve),
    }
    for theme, (surface, ink, muted, line) in THEMES.items():
        fig, axes = plt.subplots(1, 3, figsize=(11, 4.2), facecolor=surface)
        for ax, (name, tour) in zip(axes, tours.items()):
            loop = [points[c] for c in [*tour, tour[0]]]
            ax.plot(*zip(*loop), color=line, linewidth=1.4, solid_joinstyle="round")
            ax.scatter(*zip(*points), s=9, color=ink, zorder=3, linewidths=0)
            ax.set_title(name, color=ink, fontsize=13, loc="left", pad=22)
            ax.text(0, 1.025, f"length {tour_length(tour, dist):,.0f}", color=muted, transform=ax.transAxes, fontsize=11)
            ax.set_aspect("equal")
            ax.axis("off")
        fig.tight_layout()
        fig.savefig(ROOT / f"results/tours-{theme}.png", dpi=160, facecolor=surface, bbox_inches="tight", pad_inches=0.15)


if __name__ == "__main__":
    main()
