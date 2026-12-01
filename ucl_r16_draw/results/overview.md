# Overview — original vs modified R16 draw

Config: {'sims': 100000, 'seed': 2024, 'exception_limit': 1, 'exception_mode': 'at_most', 'big_top_n': 6}

| Season | Rule set | Legal brackets | P(same-assoc tie) | E[big clashes] | Mean coef. gap | Opponent entropy (bits) |
|---|---|---|---|---|---|---|
| ucl_2022_23 | original | 3,876 | 0.00% | 1.166 | 36.73 | 2.539 |
| ucl_2022_23 | modified | 9,818 | 72.16% | 1.134 | 37.01 | 2.781 |
| ucl_2023_24 | original | 10,595 | 0.00% | 0.992 | 36.85 | 2.741 |
| ucl_2023_24 | modified | 14,833 | 28.57% | 1.000 | 36.57 | 2.807 |

See each season's `report.md` for matchup-level detail.
