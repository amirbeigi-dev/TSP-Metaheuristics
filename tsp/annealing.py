"""Simulated annealing with 2-opt moves."""

import math
import random
import time

from .tour import reversal_delta, reverse


def solve(dist, seed, start_temp=1500, end_temp=1, cooling=0.995, moves_per_temp=200, seconds=None):
    """With `seconds`, the same cooling curve is stretched to fill that time."""
    rng = random.Random(seed)
    n = len(dist)
    tour = list(range(n))
    rng.shuffle(tour)

    # Track the change from the starting tour, so no full tour has to be summed again.
    change, best_change, best = 0.0, 0.0, tour[:]
    temp = start_temp
    started = time.perf_counter()
    while temp > end_temp:
        for _ in range(moves_per_temp):
            i = rng.randint(0, n - 2)
            k = rng.randint(i + 1, n - 1)
            delta = reversal_delta(tour, dist, i, k)
            if delta < 0 or rng.random() < math.exp(-delta / temp):
                reverse(tour, i, k)
                change += delta
                if change < best_change - 1e-9:
                    best_change, best = change, tour[:]
        if seconds is None:
            temp *= cooling
        else:
            temp = start_temp * (end_temp / start_temp) ** ((time.perf_counter() - started) / seconds)
    return best
