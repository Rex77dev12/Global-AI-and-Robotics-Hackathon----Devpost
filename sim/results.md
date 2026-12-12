# LANTERN simulation results (synthetic data)

These are results of our own simulation on a made-up city. They are not real-world measurements.

Runs per scenario: 200. Seed: 2026. Run time: 459 s.
Found = a reviewer confirmed a true sighting within 150 min of the report.
Each cell shows the mean and, after the plus-minus sign, a 95% interval half-width.

## base

| Policy | Found within 150 min (%) | Found within 60 min (%) | Median min to first true lead (found runs) | Reviews before lead | False leads sent | Sightings lost to overwriting | Map mass within 500 m at +60 min | Runs where map cut the true 1 km block to under a quarter of the no-evidence map |
|---|---|---|---|---|---|---|---|---|
| P0 | 62 ± 7 | 44 ± 7 | 40 | 308 ± 29 | 2.87 ± 0.37 | 0.12 ± 0.06 | n/a | n/a |
| P1 | 43 ± 7 | 28 ± 6 | 20 | 375 ± 31 | 3.87 ± 0.44 | 0.27 ± 0.08 | n/a | n/a |
| P2 | 66 ± 7 | 46 ± 7 | 40 | 295 ± 30 | 2.94 ± 0.39 | 0.00 ± 0.00 | 0.080 ± 0.011 | n/a |
| P3 | 64 ± 7 | 46 ± 7 | 40 | 295 ± 29 | 2.78 ± 0.39 | 0.00 ± 0.00 | 0.089 ± 0.013 | 0 |
| P4 | 66 ± 7 | 44 ± 7 | 40 | 298 ± 30 | 2.98 ± 0.41 | 0.00 ± 0.00 | 0.087 ± 0.013 | 0 |
| P5 | 66 ± 7 | 44 ± 7 | 42 | 294 ± 30 | 2.90 ± 0.39 | 0.00 ± 0.00 | 0.091 ± 0.014 | 0 |

## night

| Policy | Found within 150 min (%) | Found within 60 min (%) | Median min to first true lead (found runs) | Reviews before lead | False leads sent | Sightings lost to overwriting | Map mass within 500 m at +60 min | Runs where map cut the true 1 km block to under a quarter of the no-evidence map |
|---|---|---|---|---|---|---|---|---|
| P0 | 38 ± 7 | 23 ± 6 | 48 | 408 ± 26 | 3.85 ± 0.36 | 0.04 ± 0.03 | n/a | n/a |
| P1 | 25 ± 6 | 15 ± 5 | 25 | 451 ± 25 | 4.58 ± 0.41 | 0.09 ± 0.04 | n/a | n/a |
| P2 | 40 ± 7 | 23 ± 6 | 48 | 408 ± 28 | 3.98 ± 0.40 | 0.00 ± 0.00 | 0.080 ± 0.011 | n/a |
| P3 | 38 ± 7 | 22 ± 6 | 48 | 407 ± 27 | 3.88 ± 0.38 | 0.00 ± 0.00 | 0.083 ± 0.012 | 0 |
| P4 | 39 ± 7 | 23 ± 6 | 47 | 412 ± 28 | 4.08 ± 0.40 | 0.00 ± 0.00 | 0.083 ± 0.012 | 0 |
| P5 | 40 ± 7 | 23 ± 6 | 46 | 410 ± 27 | 3.67 ± 0.38 | 0.00 ± 0.00 | 0.084 ± 0.012 | 0 |

## offline30

| Policy | Found within 150 min (%) | Found within 60 min (%) | Median min to first true lead (found runs) | Reviews before lead | False leads sent | Sightings lost to overwriting | Map mass within 500 m at +60 min | Runs where map cut the true 1 km block to under a quarter of the no-evidence map |
|---|---|---|---|---|---|---|---|---|
| P0 | 56 ± 7 | 40 ± 7 | 42 | 265 ± 22 | 2.60 ± 0.31 | 0.11 ± 0.05 | n/a | n/a |
| P1 | 37 ± 7 | 24 ± 6 | 22 | 311 ± 24 | 3.05 ± 0.33 | 0.23 ± 0.07 | n/a | n/a |
| P2 | 60 ± 7 | 37 ± 7 | 46 | 259 ± 23 | 2.58 ± 0.30 | 0.00 ± 0.00 | 0.080 ± 0.011 | n/a |
| P3 | 58 ± 7 | 40 ± 7 | 46 | 252 ± 23 | 2.44 ± 0.31 | 0.00 ± 0.00 | 0.087 ± 0.013 | 0 |
| P4 | 60 ± 7 | 38 ± 7 | 46 | 261 ± 23 | 2.61 ± 0.32 | 0.00 ± 0.00 | 0.086 ± 0.013 | 0 |
| P5 | 61 ± 7 | 38 ± 7 | 48 | 257 ± 23 | 2.56 ± 0.30 | 0.00 ± 0.00 | 0.091 ± 0.014 | 0 |

## clocks_bad

| Policy | Found within 150 min (%) | Found within 60 min (%) | Median min to first true lead (found runs) | Reviews before lead | False leads sent | Sightings lost to overwriting | Map mass within 500 m at +60 min | Runs where map cut the true 1 km block to under a quarter of the no-evidence map |
|---|---|---|---|---|---|---|---|---|
| P0 | 62 ± 7 | 44 ± 7 | 40 | 307 ± 29 | 2.88 ± 0.35 | 0.16 ± 0.06 | n/a | n/a |
| P1 | 43 ± 7 | 30 ± 6 | 18 | 366 ± 31 | 3.83 ± 0.41 | 0.27 ± 0.08 | n/a | n/a |
| P2 | 66 ± 7 | 42 ± 7 | 42 | 300 ± 30 | 3.04 ± 0.40 | 0.00 ± 0.00 | 0.080 ± 0.011 | n/a |
| P3 | 62 ± 7 | 40 ± 7 | 40 | 299 ± 29 | 2.83 ± 0.35 | 0.00 ± 0.00 | 0.089 ± 0.013 | 0 |
| P4 | 66 ± 7 | 44 ± 7 | 42 | 294 ± 29 | 2.89 ± 0.37 | 0.00 ± 0.00 | 0.088 ± 0.013 | 0 |
| P5 | 64 ± 7 | 42 ± 7 | 40 | 300 ± 30 | 2.95 ± 0.37 | 0.00 ± 0.00 | 0.091 ± 0.014 | 0 |

## short_retention

| Policy | Found within 150 min (%) | Found within 60 min (%) | Median min to first true lead (found runs) | Reviews before lead | False leads sent | Sightings lost to overwriting | Map mass within 500 m at +60 min | Runs where map cut the true 1 km block to under a quarter of the no-evidence map |
|---|---|---|---|---|---|---|---|---|
| P0 | 59 ± 7 | 44 ± 7 | 36 | 303 ± 28 | 2.89 ± 0.37 | 0.58 ± 0.13 | n/a | n/a |
| P1 | 41 ± 7 | 29 ± 6 | 15 | 363 ± 30 | 3.48 ± 0.38 | 0.92 ± 0.16 | n/a | n/a |
| P2 | 66 ± 7 | 46 ± 7 | 40 | 295 ± 30 | 2.95 ± 0.40 | 0.10 ± 0.05 | 0.080 ± 0.011 | n/a |
| P3 | 64 ± 7 | 46 ± 7 | 40 | 295 ± 29 | 2.77 ± 0.39 | 0.11 ± 0.05 | 0.089 ± 0.013 | 0 |
| P4 | 66 ± 7 | 44 ± 7 | 40 | 298 ± 30 | 2.97 ± 0.41 | 0.11 ± 0.05 | 0.087 ± 0.013 | 0 |
| P5 | 66 ± 7 | 44 ± 7 | 42 | 294 ± 30 | 2.88 ± 0.38 | 0.10 ± 0.05 | 0.091 ± 0.014 | 0 |

## one_reviewer

| Policy | Found within 150 min (%) | Found within 60 min (%) | Median min to first true lead (found runs) | Reviews before lead | False leads sent | Sightings lost to overwriting | Map mass within 500 m at +60 min | Runs where map cut the true 1 km block to under a quarter of the no-evidence map |
|---|---|---|---|---|---|---|---|---|
| P0 | 29 ± 6 | 14 ± 5 | 61 | 123 ± 6 | 1.22 ± 0.16 | 0.12 ± 0.06 | n/a | n/a |
| P1 | 40 ± 7 | 27 ± 6 | 22 | 104 ± 8 | 1.01 ± 0.15 | 0.27 ± 0.08 | n/a | n/a |
| P2 | 65 ± 7 | 45 ± 7 | 40 | 79 ± 8 | 0.90 ± 0.16 | 0.00 ± 0.00 | 0.080 ± 0.011 | n/a |
| P3 | 62 ± 7 | 45 ± 7 | 38 | 81 ± 8 | 0.79 ± 0.14 | 0.00 ± 0.00 | 0.086 ± 0.013 | 0 |
| P4 | 66 ± 7 | 44 ± 7 | 42 | 80 ± 8 | 0.79 ± 0.15 | 0.00 ± 0.00 | 0.084 ± 0.013 | 0 |
| P5 | 64 ± 7 | 44 ± 7 | 42 | 80 ± 8 | 0.81 ± 0.14 | 0.00 ± 0.00 | 0.087 ± 0.013 | 0 |

