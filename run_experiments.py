"""Run every solver on the three stored instances and write results/results.csv and the chart."""

import csv
import json
import statistics
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from tsp import annealing, ant_colony, greedy_two_opt
from tsp.exact import optimal_length
from tsp.tour import distance_matrix, tour_length

ROOT = Path(__file__).parent
RUNS = 5
SOLVERS = ("Ant colony", "Simulated annealing", "Greedy + 2-opt")


def run_once(job):
    name, dist, seed = job
    start = time.perf_counter()
    if name == "Ant colony":
        tour = ant_colony.solve(dist, seed)
    elif name == "Simulated annealing":
        tour = annealing.solve(dist, seed)
    else:
        tour = greedy_two_opt.solve(dist)  # no randomness, so one run is enough
    return tour_length(tour, dist), time.perf_counter() - start


def main():
    instances = json.loads((ROOT / "data/instances.json").read_text())
    rows = []
    # Two workers keep the timings steadier than using every core.
    with ProcessPoolExecutor(max_workers=2) as pool:
        for size, points in instances.items():
            dist = distance_matrix(points)
            if len(points) <= 12:
                print(f"{size} cities: exact optimum {optimal_length(dist):.1f}")
            for name in SOLVERS:
                runs = 1 if name == "Greedy + 2-opt" else RUNS
                results = list(pool.map(run_once, [(name, dist, seed) for seed in range(runs)]))
                lengths = [length for length, _ in results]
                rows.append(
                    {
                        "cities": size,
                        "solver": name,
                        "runs": runs,
                        "best": round(min(lengths), 1),
                        "mean": round(statistics.mean(lengths), 1),
                        "worst": round(max(lengths), 1),
                        "mean_seconds": round(statistics.mean(t for _, t in results), 3),
                    }
                )
                print(rows[-1])

    with open(ROOT / "results/results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
