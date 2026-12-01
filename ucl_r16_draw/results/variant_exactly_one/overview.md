# Overview — original vs modified R16 draw

Config: {'sims': 100000, 'seed': 2024, 'exception_limit': 1, 'exception_mode': 'exactly', 'big_top_n': 6}

| Season | Rule set | Legal brackets | P(same-assoc tie) | E[big clashes] | Mean coef. gap | Opponent entropy (bits) |
|---|---|---|---|---|---|---|
| ucl_2022_23 | original | 3,876 | 0.00% | 1.166 | 36.73 | 2.539 |
| ucl_2022_23 | modified | 5,942 | 100.00% | 1.124 | 37.11 | 2.801 |
| ucl_2023_24 | original | 10,595 | 0.00% | 0.992 | 36.85 | 2.741 |
| ucl_2023_24 | modified | 4,238 | 100.00% | 1.028 | 35.79 | 2.539 |

See each season's `report.md` for matchup-level detail.
