"""Distance and tour helpers shared by all solvers."""

import math


def distance_matrix(points):
    return [[math.dist(a, b) for b in points] for a in points]


def tour_length(tour, dist):
    """Length of the closed tour, including the step back to the start."""
    return sum(dist[tour[i - 1]][tour[i]] for i in range(len(tour)))


def reversal_delta(tour, dist, i, k):
    """Change in length if tour[i..k] is reversed (a 2-opt move)."""
    n = len(tour)
    if i == 0 and k == n - 1:
        return 0.0
    before, first = tour[i - 1], tour[i]
    last, after = tour[k], tour[(k + 1) % n]
    return dist[before][last] + dist[first][after] - dist[before][first] - dist[last][after]


def reverse(tour, i, k):
    tour[i : k + 1] = tour[i : k + 1][::-1]
