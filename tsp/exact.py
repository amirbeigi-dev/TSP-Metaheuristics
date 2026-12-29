"""Exact optimum by dynamic programming (Held-Karp). Practical up to about 15 cities."""

from itertools import combinations


def optimal_length(dist):
    n = len(dist)
    # cost[(S, j)]: shortest path from city 0 through every city in S, ending at j.
    cost = {(1 << j, j): dist[0][j] for j in range(1, n)}
    for size in range(2, n):
        for cities in combinations(range(1, n), size):
            mask = sum(1 << c for c in cities)
            for j in cities:
                rest = mask ^ (1 << j)
                cost[mask, j] = min(cost[rest, k] + dist[k][j] for k in cities if k != j)
    full = (1 << n) - 2
    return min(cost[full, j] + dist[j][0] for j in range(1, n))
