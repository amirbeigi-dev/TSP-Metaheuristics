"""Ant colony optimisation: ants build tours guided by pheromone and distance."""

import itertools
import random
import time

from .tour import tour_length


def solve(dist, seed, ants=30, iterations=200, alpha=1, beta=5, evaporation=0.4, seconds=None):
    """With `seconds`, iterations run until that time is up."""
    rng = random.Random(seed)
    n = len(dist)
    pheromone = [[1.0] * n for _ in range(n)]
    closeness = [[0.0 if i == j else (1 / (dist[i][j] + 1e-9)) ** beta for j in range(n)] for i in range(n)]
    best, best_length = None, float("inf")

    started = time.perf_counter()

    for iteration in itertools.count():
        if iteration >= iterations if seconds is None else time.perf_counter() - started >= seconds:
            break
        weight = [[pheromone[i][j] ** alpha * closeness[i][j] for j in range(n)] for i in range(n)]
        for _ in range(ants):
            tour = _build_tour(weight, rng)
            length = tour_length(tour, dist)
            if length < best_length:
                best, best_length = tour, length

        # Old trails fade; the best tour so far is reinforced.
        for row in pheromone:
            for j in range(n):
                row[j] *= 1 - evaporation
        for i in range(n):
            a, b = best[i - 1], best[i]
            pheromone[a][b] += 1 / best_length
            pheromone[b][a] += 1 / best_length

    return best


def _build_tour(weight, rng):
    n = len(weight)
    current = rng.randrange(n)
    tour = [current]
    unvisited = [city for city in range(n) if city != current]
    while unvisited:
        row = weight[current]
        weights = [row[city] for city in unvisited]
        if sum(weights) > 0:
            index = rng.choices(range(len(unvisited)), weights)[0]
        else:  # every weight underflowed to zero
            index = rng.randrange(len(unvisited))
        current = unvisited.pop(index)
        tour.append(current)
    return tour
