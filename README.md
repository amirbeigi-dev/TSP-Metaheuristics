# TSP Metaheuristics

Three ways to find a short round trip through up to 200 cities, written in plain Python and compared on the same maps: ant colony optimisation, simulated annealing, and a greedy tour improved by 2-opt.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/tours-dark.png">
  <img src="results/tours-light.png" alt="Shortest 200-city tours: greedy with 2-opt 11,198, ant colony 11,310, simulated annealing 11,345.">
</picture>

## Results

Mean tour length over five seeds, with the best run in brackets. Greedy + 2-opt has no randomness, so it runs once.

| Cities | Ant colony | Simulated annealing | Greedy + 2-opt |
| ---: | ---: | ---: | ---: |
| 10 | 2,538 (2,538) | 2,538 (2,538) | 2,538 |
| 50 | 5,472 (5,333) | **5,281** (5,256) | 5,505 |
| 200 | 11,709 (11,310) | 11,589 (11,345) | **11,198** |
| Time at 200 | 9.7 s | 0.38 s | 0.01 s |

- With 10 cities, every solver found the exact optimum, 2,538.4, which is confirmed by dynamic programming.
- With 50 cities, simulated annealing was the shortest and the most consistent.
- With 200 cities, the simplest method won. The other two kept the settings they had at 10 cities, and a larger map needs more iterations.

There is one map per size, so these results do not show which method is better in general. Times were measured on one machine and will differ on yours. All figures are in [`results/results.csv`](results/results.csv).

## Run it

Python 3.10 or newer. The solvers use only the standard library.

```bash
python run_experiments.py          # about a minute

pip install -r requirements-dev.txt
pytest
python plot_tours.py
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

Group project for CMP3005 at Bahçeşehir University, by Amirhossein Beigi, Barbod Borhani and Radin Akbari. The code has been reorganised since the course and every experiment was run again.

## License

[MIT](LICENSE)
