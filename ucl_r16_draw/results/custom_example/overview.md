# Overview — original vs modified R16 draw

Config: {'sims': 100000, 'seed': 2024, 'exception_limit': 1, 'exception_mode': 'at_most', 'big_top_n': 6}

| Season | Rule set | Legal brackets | P(same-assoc tie) | E[big clashes] | Mean coef. gap | Opponent entropy (bits) |
|---|---|---|---|---|---|---|
| example_custom_teams | original | 2,616 | 0.00% | 0.757 | 35.37 | 2.465 |
| example_custom_teams | modified | 7,668 | 80.87% | 0.817 | 35.07 | 2.753 |

See each season's `report.md` for matchup-level detail.
