"""Nearest-neighbour tour improved by 2-opt until no move helps."""

import random
import time

from .tour import reversal_delta, reverse, tour_length


def solve(dist, start=0):
    tour = _nearest_neighbour(dist, start)
    n = len(tour)
    improved = True
    while improved:
        improved = False
        for i in range(1, n - 1):
            for k in range(i + 1, n):
                if reversal_delta(tour, dist, i, k) < -1e-9:
                    reverse(tour, i, k)
                    improved = True
    return tour


def solve_restarts(dist, seed, seconds):
    """Repeat from other starting cities until the time is up or every city was used. Keeps the shortest."""
    starts = list(range(len(dist)))
    random.Random(seed).shuffle(starts)
    started = time.perf_counter()
    best = solve(dist, starts[0])
    for start in starts[1:]:
        if time.perf_counter() - started >= seconds:
            break
        best = min(best, solve(dist, start), key=lambda tour: tour_length(tour, dist))
    return best


def _nearest_neighbour(dist, start):
    tour = [start]
    unvisited = set(range(len(dist))) - {start}
    while unvisited:
        nearest = min(unvisited, key=lambda city: dist[tour[-1]][city])
        unvisited.remove(nearest)
        tour.append(nearest)
    return tour
