"""Give every solver the same time on ten new maps per size and write results/equal_time.csv.

Lengths are compared with a tour from LKH, a much stronger solver, run through the `elkai` package.
"""

import argparse
import csv
import random
import statistics
from concurrent.futures import ProcessPoolExecutor

import elkai

from run_experiments import ROOT
from tsp import annealing, ant_colony, greedy_two_opt
from tsp.tour import distance_matrix, tour_length

SOLVERS = {
    "Ant colony": ant_colony.solve,
    "Simulated annealing": annealing.solve,
    "Greedy + 2-opt, restarted": greedy_two_opt.solve_restarts,
}


def random_map(cities, seed):
    rng = random.Random(f"{cities}-{seed}")
    return distance_matrix([(rng.uniform(0, 1000), rng.uniform(0, 1000)) for _ in range(cities)])


def reference_length(dist):
    whole = [[round(d * 1000) for d in row] for row in dist]  # LKH works with whole numbers
    return tour_length(elkai.DistanceMatrix(whole).solve_tsp(runs=10)[:-1], dist)


def gaps(job):
    """How much longer each solver's tour is than the reference, in percent."""
    cities, seed, seconds = job
    dist = random_map(cities, seed)
    reference = reference_length(dist)
    return {name: 100 * (tour_length(solve(dist, seed, seconds=seconds), dist) / reference - 1)
            for name, solve in SOLVERS.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seconds", type=float, default=5)
    parser.add_argument("--maps", type=int, default=10)
    args = parser.parse_args()

    rows = []
    with ProcessPoolExecutor(max_workers=2) as pool:
        for cities in (50, 200):
            results = list(pool.map(gaps, [(cities, seed, args.seconds) for seed in range(args.maps)]))
            for name in SOLVERS:
                values = [result[name] for result in results]
                rows.append({
                    "cities": cities,
                    "solver": name,
                    "maps": args.maps,
                    "seconds": args.seconds,
                    "mean_gap_percent": round(statistics.mean(values), 2),
                    "smallest_gap": round(min(values), 2),
                    "largest_gap": round(max(values), 2),
                    "shortest_on": sum(value <= min(result.values()) + 1e-9 for value, result in zip(values, results)),
                })
                print(rows[-1], flush=True)

    with open(ROOT / "results/equal_time.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
