# Paired comparisons (synthetic-data simulation)

Difference = first policy minus second, on the same worlds. The number after the plus-minus sign is a 95% interval half-width. If the interval includes zero, the simulation does not show a difference.

## base

| Metric | P4 minus P0 | P4 minus P1 | P4 minus P2 | P4 minus P3 | P4 minus P5 |
|---|---|---|---|---|---|
| found (points) | +4.0 ± 4.4 | +22.5 ± 6.3 | -1.0 ± 2.0 | +1.5 ± 2.6 | -0.5 ± 1.7 |
| found within 60 min (points) | -0.5 ± 3.5 | +15.5 ± 5.0 | -1.5 ± 2.2 | -1.5 ± 2.9 | -0.5 ± 2.2 |
| map mass within 500 m | n/a | n/a | +0.008 ± 0.003 | -0.001 ± 0.001 | -0.003 ± 0.001 |
| sightings lost to overwriting | -0.12 ± 0.06 | -0.27 ± 0.08 | +0.00 ± 0.00 | +0.00 ± 0.00 | +0.00 ± 0.00 |
| false leads sent | +0.11 ± 0.34 | -0.89 ± 0.42 | +0.04 ± 0.29 | +0.20 ± 0.33 | +0.09 ± 0.26 |

Reviewer minutes per true lead found (all reviews done before the lead or the end, divided by leads found, at 15 s per review):

- P0: 125 min
- P1: 218 min
- P2: 111 min
- P3: 115 min
- P4: 114 min
- P5: 111 min

Runs where the child passed a camera that would flag her at all: 83%

## night

| Metric | P4 minus P0 | P4 minus P1 | P4 minus P2 | P4 minus P3 | P4 minus P5 |
|---|---|---|---|---|---|
| found (points) | +0.5 ± 3.3 | +14.0 ± 5.9 | -1.5 ± 2.2 | +0.5 ± 2.2 | -0.5 ± 1.0 |
| found within 60 min (points) | +0.0 ± 2.8 | +8.0 ± 4.0 | +0.0 ± 1.4 | +1.0 ± 2.0 | +0.0 ± 1.4 |
| map mass within 500 m | n/a | n/a | +0.003 ± 0.001 | -0.001 ± 0.000 | -0.001 ± 0.000 |
| sightings lost to overwriting | -0.04 ± 0.03 | -0.09 ± 0.04 | +0.00 ± 0.00 | +0.00 ± 0.00 | +0.00 ± 0.00 |
| false leads sent | +0.23 ± 0.39 | -0.51 ± 0.49 | +0.10 ± 0.37 | +0.20 ± 0.36 | +0.41 ± 0.35 |

Reviewer minutes per true lead found (all reviews done before the lead or the end, divided by leads found, at 15 s per review):

- P0: 265 min
- P1: 451 min
- P2: 252 min
- P3: 264 min
- P4: 264 min
- P5: 259 min

Runs where the child passed a camera that would flag her at all: 63%

## offline30

| Metric | P4 minus P0 | P4 minus P1 | P4 minus P2 | P4 minus P3 | P4 minus P5 |
|---|---|---|---|---|---|
| found (points) | +3.5 ± 4.5 | +22.5 ± 6.7 | -1.0 ± 2.4 | +1.0 ± 3.1 | -1.5 ± 2.2 |
| found within 60 min (points) | -2.5 ± 3.2 | +13.5 ± 5.7 | +0.5 ± 2.2 | -2.5 ± 2.6 | -0.5 ± 2.2 |
| map mass within 500 m | n/a | n/a | +0.006 ± 0.002 | -0.001 ± 0.001 | -0.005 ± 0.002 |
| sightings lost to overwriting | -0.11 ± 0.05 | -0.23 ± 0.07 | +0.00 ± 0.00 | +0.00 ± 0.00 | +0.00 ± 0.00 |
| false leads sent | +0.01 ± 0.31 | -0.44 ± 0.34 | +0.03 ± 0.27 | +0.17 ± 0.28 | +0.06 ± 0.27 |

Reviewer minutes per true lead found (all reviews done before the lead or the end, divided by leads found, at 15 s per review):

- P0: 118 min
- P1: 210 min
- P2: 107 min
- P3: 108 min
- P4: 110 min
- P5: 105 min

Runs where the child passed a camera that would flag her at all: 83%

## clocks_bad

| Metric | P4 minus P0 | P4 minus P1 | P4 minus P2 | P4 minus P3 | P4 minus P5 |
|---|---|---|---|---|---|
| found (points) | +3.5 ± 3.5 | +22.5 ± 6.1 | +0.0 ± 1.4 | +4.0 ± 2.7 | +1.0 ± 1.4 |
| found within 60 min (points) | +0.0 ± 2.4 | +14.0 ± 4.8 | +1.5 ± 2.2 | +3.5 ± 2.6 | +1.0 ± 2.0 |
| map mass within 500 m | n/a | n/a | +0.008 ± 0.003 | -0.001 ± 0.001 | -0.003 ± 0.001 |
| sightings lost to overwriting | -0.16 ± 0.06 | -0.27 ± 0.08 | +0.00 ± 0.00 | +0.00 ± 0.00 | +0.00 ± 0.00 |
| false leads sent | +0.01 ± 0.29 | -0.94 ± 0.40 | -0.14 ± 0.32 | +0.07 ± 0.29 | -0.06 ± 0.26 |

Reviewer minutes per true lead found (all reviews done before the lead or the end, divided by leads found, at 15 s per review):

- P0: 124 min
- P1: 213 min
- P2: 114 min
- P3: 121 min
- P4: 112 min
- P5: 116 min

Runs where the child passed a camera that would flag her at all: 83%

## short_retention

| Metric | P4 minus P0 | P4 minus P1 | P4 minus P2 | P4 minus P3 | P4 minus P5 |
|---|---|---|---|---|---|
| found (points) | +6.5 ± 4.6 | +24.5 ± 6.3 | -1.0 ± 2.0 | +1.5 ± 2.6 | -0.5 ± 1.7 |
| found within 60 min (points) | -0.5 ± 3.5 | +15.0 ± 5.0 | -1.5 ± 2.2 | -1.5 ± 2.9 | -0.5 ± 2.2 |
| map mass within 500 m | n/a | n/a | +0.008 ± 0.003 | -0.001 ± 0.001 | -0.003 ± 0.001 |
| sightings lost to overwriting | -0.47 ± 0.12 | -0.81 ± 0.15 | +0.01 ± 0.02 | +0.00 ± 0.01 | +0.01 ± 0.01 |
| false leads sent | +0.08 ± 0.33 | -0.51 ± 0.40 | +0.02 ± 0.29 | +0.20 ± 0.33 | +0.10 ± 0.26 |

Reviewer minutes per true lead found (all reviews done before the lead or the end, divided by leads found, at 15 s per review):

- P0: 128 min
- P1: 221 min
- P2: 111 min
- P3: 115 min
- P4: 114 min
- P5: 111 min

Runs where the child passed a camera that would flag her at all: 83%

## one_reviewer

| Metric | P4 minus P0 | P4 minus P1 | P4 minus P2 | P4 minus P3 | P4 minus P5 |
|---|---|---|---|---|---|
| found (points) | +36.5 ± 6.7 | +25.5 ± 6.7 | +0.5 ± 2.6 | +4.0 ± 2.7 | +1.0 ± 2.4 |
| found within 60 min (points) | +30.0 ± 6.4 | +17.5 ± 5.5 | -0.5 ± 1.7 | -0.5 ± 2.6 | +0.5 ± 1.7 |
| map mass within 500 m | n/a | n/a | +0.004 ± 0.002 | -0.001 ± 0.001 | -0.003 ± 0.001 |
| sightings lost to overwriting | -0.12 ± 0.06 | -0.27 ± 0.08 | +0.00 ± 0.00 | +0.00 ± 0.00 | +0.00 ± 0.00 |
| false leads sent | -0.43 ± 0.20 | -0.23 ± 0.18 | -0.12 ± 0.15 | -0.01 ± 0.16 | -0.03 ± 0.15 |

Reviewer minutes per true lead found (all reviews done before the lead or the end, divided by leads found, at 15 s per review):

- P0: 106 min
- P1: 65 min
- P2: 30 min
- P3: 33 min
- P4: 30 min
- P5: 31 min

Runs where the child passed a camera that would flag her at all: 83%

