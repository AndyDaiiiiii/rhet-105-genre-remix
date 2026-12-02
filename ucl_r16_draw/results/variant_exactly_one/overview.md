# Overview — original vs modified R16 draw

Config: {'sims': 100000, 'seed': 2024, 'exception_limit': 1, 'exception_mode': 'exactly', 'big_top_n': 6}

| Season | Rule set | Legal brackets | P(same-assoc tie) | E[big clashes] | Mean coef. gap | Opponent entropy (bits) |
|---|---|---|---|---|---|---|
| ucl_2017_18 | original | 4,238 | 0.00% | 0.528 | 46.84 | 2.554 |
| ucl_2017_18 | modified | 6,763 | 100.00% | 0.849 | 45.32 | 2.801 |
| ucl_2018_19 | original | 3,694 | 0.00% | 0.555 | 49.58 | 2.533 |
| ucl_2018_19 | modified | 5,527 | 100.00% | 0.685 | 48.14 | 2.798 |
| ucl_2019_20 | original | 2,002 | 0.00% | 1.019 | 40.97 | 2.413 |
| ucl_2019_20 | modified | 4,302 | 100.00% | 1.005 | 41.01 | 2.751 |
| ucl_2020_21 | original | 3,305 | 0.00% | 0.696 | 47.19 | 2.509 |
| ucl_2020_21 | modified | 5,787 | 100.00% | 0.826 | 45.58 | 2.797 |
| ucl_2021_22 | original | 4,781 | 0.00% | 0.511 | 43.61 | 2.583 |
| ucl_2021_22 | modified | 6,148 | 100.00% | 0.566 | 43.82 | 2.806 |
| ucl_2022_23 | original | 3,876 | 0.00% | 1.166 | 36.73 | 2.539 |
| ucl_2022_23 | modified | 5,942 | 100.00% | 1.124 | 37.11 | 2.801 |
| ucl_2023_24 | original | 10,595 | 0.00% | 0.992 | 36.85 | 2.741 |
| ucl_2023_24 | modified | 4,238 | 100.00% | 1.028 | 35.79 | 2.539 |

See each season's `report.md` for matchup-level detail.
