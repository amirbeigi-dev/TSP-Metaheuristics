import itertools
import random

import pytest

from tsp import annealing, ant_colony, greedy_two_opt
from tsp.exact import optimal_length
from tsp.tour import distance_matrix, reversal_delta, reverse, tour_length


def points(n, seed):
    rng = random.Random(seed)
    return [(rng.uniform(0, 1000), rng.uniform(0, 1000)) for _ in range(n)]


def test_tour_length_of_a_square():
    dist = distance_matrix([(0, 0), (0, 1), (1, 1), (1, 0)])
    assert tour_length([0, 1, 2, 3], dist) == pytest.approx(4)


def test_reversal_delta_matches_full_recalculation():
    dist = distance_matrix(points(8, 1))
    for i, k in itertools.combinations(range(8), 2):
        tour = list(range(8))
        expected = -tour_length(tour, dist)
        delta = reversal_delta(tour, dist, i, k)
        reverse(tour, i, k)
        assert delta == pytest.approx(expected + tour_length(tour, dist), abs=1e-6)


def test_exact_matches_brute_force():
    dist = distance_matrix(points(7, 2))
    brute = min(tour_length((0, *rest), dist) for rest in itertools.permutations(range(1, 7)))
    assert optimal_length(dist) == pytest.approx(brute)


@pytest.mark.parametrize(
    "solve",
    [
        lambda d: ant_colony.solve(d, seed=0, ants=10, iterations=20),
        lambda d: annealing.solve(d, seed=0, moves_per_temp=20),
        greedy_two_opt.solve,
        lambda d: ant_colony.solve(d, seed=0, seconds=0.1),
        lambda d: annealing.solve(d, seed=0, seconds=0.1),
        lambda d: greedy_two_opt.solve_restarts(d, seed=0, seconds=0.1),
    ],
)
def test_solvers_return_valid_tours(solve):
    dist = distance_matrix(points(9, 3))
    tour = solve(dist)
    assert sorted(tour) == list(range(9))
    assert optimal_length(dist) - 1e-6 <= tour_length(tour, dist) <= 1.3 * optimal_length(dist)


def test_same_seed_gives_same_tour():
    dist = distance_matrix(points(12, 4))
    assert annealing.solve(dist, 5, moves_per_temp=20) == annealing.solve(dist, 5, moves_per_temp=20)
