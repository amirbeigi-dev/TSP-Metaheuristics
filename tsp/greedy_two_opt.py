"""Nearest-neighbour tour improved by 2-opt until no move helps."""

from .tour import reversal_delta, reverse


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


def _nearest_neighbour(dist, start):
    tour = [start]
    unvisited = set(range(len(dist))) - {start}
    while unvisited:
        nearest = min(unvisited, key=lambda city: dist[tour[-1]][city])
        unvisited.remove(nearest)
        tour.append(nearest)
    return tour
