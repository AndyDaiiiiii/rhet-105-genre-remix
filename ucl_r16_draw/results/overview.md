# Overview — original vs modified R16 draw

Config: {'sims': 100000, 'seed': 2024, 'exception_limit': 1, 'exception_mode': 'at_most', 'big_top_n': 6}

| Season | Rule set | Legal brackets | P(same-assoc tie) | E[big clashes] | Mean coef. gap | Opponent entropy (bits) |
|---|---|---|---|---|---|---|
| ucl_2017_18 | original | 4,238 | 0.00% | 0.528 | 46.84 | 2.554 |
| ucl_2017_18 | modified | 11,001 | 69.86% | 0.761 | 45.78 | 2.790 |
| ucl_2018_19 | original | 3,694 | 0.00% | 0.555 | 49.58 | 2.533 |
| ucl_2018_19 | modified | 9,221 | 73.61% | 0.654 | 48.51 | 2.774 |
| ucl_2019_20 | original | 2,002 | 0.00% | 1.019 | 40.97 | 2.413 |
| ucl_2019_20 | modified | 6,304 | 84.82% | 1.007 | 41.00 | 2.727 |
| ucl_2020_21 | original | 3,305 | 0.00% | 0.696 | 47.19 | 2.509 |
| ucl_2020_21 | modified | 9,092 | 76.32% | 0.796 | 45.94 | 2.773 |
| ucl_2021_22 | original | 4,781 | 0.00% | 0.511 | 43.61 | 2.583 |
| ucl_2021_22 | modified | 10,929 | 66.62% | 0.548 | 43.62 | 2.791 |
| ucl_2022_23 | original | 3,876 | 0.00% | 1.166 | 36.73 | 2.539 |
| ucl_2022_23 | modified | 9,818 | 72.16% | 1.134 | 37.01 | 2.781 |
| ucl_2023_24 | original | 10,595 | 0.00% | 0.992 | 36.85 | 2.741 |
| ucl_2023_24 | modified | 14,833 | 28.57% | 1.000 | 36.57 | 2.807 |

See each season's `report.md` for matchup-level detail.
