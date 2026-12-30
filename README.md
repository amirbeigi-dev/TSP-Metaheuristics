# TSP Metaheuristics

Three ways to find a short round trip through up to 200 cities, written in plain Python and compared on the same maps: ant colony optimisation, simulated annealing, and a greedy tour improved by 2-opt.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/tours-dark.png">
  <img src="results/tours-light.png" alt="Shortest 200-city tours: greedy with 2-opt 11,198, ant colony 11,310, simulated annealing 11,345.">
</picture>

**With the same time to run, simulated annealing came out best.** With the settings from the course, the simple greedy method looked better on the largest map, mostly because the other two stopped too early.

## Same time for every solver

Ten new random maps per size and 5 seconds per solver. The numbers show how much longer each tour is than one from [LKH](https://pypi.org/project/elkai/), a far stronger solver, on average and at worst.

| Cities | Ant colony | Simulated annealing | Greedy + 2-opt, restarted |
| ---: | ---: | ---: | ---: |
| 50 | 2.9% (4.7%) | **0.1%** (0.3%) | 0.8% (1.9%) |
| 200 | 12.6% (17.1%) | **2.4%** (3.9%) | 3.4% (4.1%) |

- Simulated annealing found the shortest of the three tours on all ten 200-city maps, and on eight of the ten 50-city maps.
- Greedy + 2-opt starts again from other cities, and stops early once it has tried them all. It stays close behind and is a good choice when there is only a fraction of a second.
- Each ant step in plain Python is slow, so the ant colony gets few rounds in 5 seconds. A faster language, or 2-opt inside the ants, could change its place.

The full table is in [`results/equal_time.csv`](results/equal_time.csv). Five seconds is one choice, and on a slower computer every solver gets less done.

## Course settings

This is the original comparison, on one map per size with fixed settings. Mean tour length over five seeds, with the best run in brackets. Greedy + 2-opt has no randomness, so it runs once.

| Cities | Ant colony | Simulated annealing | Greedy + 2-opt |
| ---: | ---: | ---: | ---: |
| 10 | 2,538 (2,538) | 2,538 (2,538) | 2,538 |
| 50 | 5,472 (5,333) | **5,281** (5,256) | 5,505 |
| 200 | 11,709 (11,310) | 11,589 (11,345) | **11,198** |
| Time at 200 | 9.7 s | 0.38 s | 0.01 s |

- With 10 cities, every solver found the exact optimum, 2,538.4, which is confirmed by dynamic programming.
- With 50 cities, simulated annealing was the shortest and the most consistent.
- With 200 cities, greedy + 2-opt was shortest. The other two kept the settings they had at 10 cities, which is why the equal-time test above was added.

Times were measured on one machine and will differ on yours. All figures are in [`results/results.csv`](results/results.csv).

## Run it

Python 3.10 or newer. The solvers use only the standard library.

```bash
python run_experiments.py          # about a minute

pip install -r requirements-dev.txt
pytest
python plot_tours.py
python run_equal_time.py           # about two minutes
```

## Layout

| File | Contents |
| --- | --- |
| [`tsp/ant_colony.py`](tsp/ant_colony.py) | Ants pick the next city by pheromone and distance; the best tour so far is reinforced |
| [`tsp/annealing.py`](tsp/annealing.py) | Random 2-opt moves, with worse ones accepted less often as the temperature falls |
| [`tsp/greedy_two_opt.py`](tsp/greedy_two_opt.py) | Nearest neighbour, then 2-opt until no move helps |
| [`tsp/exact.py`](tsp/exact.py) | Held-Karp dynamic programming, used to check small maps |

2-opt moves are scored from the four distances that change, so a tour never has to be summed again.

## Team

Group project for CMP3005 at Bahçeşehir University, by Amirhossein Beigi, Barbod Borhani and Radin Akbari. The code has been reorganised since the course and every experiment was run again. The equal-time comparison is new.

## License

[MIT](LICENSE)
