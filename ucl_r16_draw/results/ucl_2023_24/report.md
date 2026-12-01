# R16 draw comparison — UEFA Champions League 2023/24 Round of 16 (last season of the old format)

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (at most 1 same-association tie): winners v runners-up; no same-group ties; at most 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 10,595 | 14,833 | +4,238 |
| P(draw contains a same-association tie) | 0.00% | 28.57% | +28.57 pp |
| Expected big clashes per draw | 0.992 | 1.000 | +0.008 |
| P(at least one big clash) (MC) | 79.50% | 78.91% | -0.59 pp |
| Expected mean coefficient gap per tie | 36.85 | 36.57 | -0.28 |
| Mean opponent entropy (bits, higher = less predictable) | 2.741 | 2.807 | +0.067 |

Big clubs (top 6 coefficients among the 16 clubs): Paris Saint-Germain, RB Leipzig, Bayern Munich, Real Madrid, Manchester City, Barcelona.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| RB Leipzig v Bayern Munich | 14.29% |
| RB Leipzig v Borussia Dortmund | 14.29% |
| **Any same-association tie** | **28.57%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| RB Leipzig v Bayern Munich ⚑ | 0.00% | 14.29% | +14.29 pp |
| RB Leipzig v Borussia Dortmund ⚑ | 0.00% | 14.29% | +14.29 pp |
| RB Leipzig v Arsenal | 20.00% | 14.29% | -5.71 pp |
| RB Leipzig v Real Madrid | 20.00% | 14.29% | -5.71 pp |
| RB Leipzig v Real Sociedad | 20.00% | 14.29% | -5.71 pp |
| RB Leipzig v Atletico Madrid | 20.00% | 14.29% | -5.71 pp |
| RB Leipzig v Barcelona | 20.00% | 14.29% | -5.71 pp |
| Copenhagen v Borussia Dortmund | 17.30% | 14.29% | -3.02 pp |
| Paris Saint-Germain v Bayern Munich | 17.30% | 14.29% | -3.02 pp |
| PSV Eindhoven v Bayern Munich | 16.54% | 14.29% | -2.25 pp |
| PSV Eindhoven v Borussia Dortmund | 16.54% | 14.29% | -2.25 pp |
| Napoli v Bayern Munich | 16.54% | 14.29% | -2.25 pp |
| Napoli v Borussia Dortmund | 16.54% | 14.29% | -2.25 pp |
| Inter Milan v Bayern Munich | 16.54% | 14.29% | -2.25 pp |
| Inter Milan v Borussia Dortmund | 16.54% | 14.29% | -2.25 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| RB Leipzig | 86.6 | 93.6 | +7.0 |
| Borussia Dortmund | 64.0 | 68.9 | +4.9 |
| Bayern Munich | 76.4 | 79.1 | +2.7 |
| Paris Saint-Germain | 103.8 | 102.0 | -1.8 |
| Real Sociedad | 73.9 | 72.1 | -1.7 |
| Barcelona | 74.4 | 72.7 | -1.7 |
| Real Madrid | 76.9 | 75.4 | -1.5 |
| Napoli | 98.4 | 97.0 | -1.4 |
| Atletico Madrid | 78.5 | 77.1 | -1.3 |
| Arsenal | 78.9 | 77.6 | -1.3 |
| Porto | 101.4 | 100.3 | -1.1 |
| Lazio | 102.6 | 101.6 | -1.0 |
| PSV Eindhoven | 104.8 | 104.0 | -0.8 |
| Inter Milan | 107.3 | 106.7 | -0.6 |
| Copenhagen | 95.1 | 94.9 | -0.3 |
| Manchester City | 71.1 | 71.0 | -0.1 |

## Example draws (first simulated draw of each rule set)

### original

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Porto (POR) | Arsenal (ENG) |  |
| 2 | Paris Saint-Germain (FRA) | Manchester City (ENG) |  |
| 3 | Napoli (ITA) | Real Sociedad (ESP) |  |
| 4 | Lazio (ITA) | Borussia Dortmund (GER) |  |
| 5 | PSV Eindhoven (NED) | Barcelona (ESP) |  |
| 6 | Inter Milan (ITA) | Bayern Munich (GER) |  |
| 7 | Copenhagen (DEN) | Atletico Madrid (ESP) |  |
| 8 | RB Leipzig (GER) | Real Madrid (ESP) |  |

### modified

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Porto (POR) | Arsenal (ENG) |  |
| 2 | Paris Saint-Germain (FRA) | Manchester City (ENG) |  |
| 3 | Napoli (ITA) | Real Sociedad (ESP) |  |
| 4 | Lazio (ITA) | Borussia Dortmund (GER) |  |
| 5 | PSV Eindhoven (NED) | Barcelona (ESP) |  |
| 6 | Inter Milan (ITA) | Real Madrid (ESP) |  |
| 7 | Copenhagen (DEN) | Atletico Madrid (ESP) |  |
| 8 | RB Leipzig (GER) | Bayern Munich (GER) | same-association tie |

### Real draw (for reference)

| Runner-up | Winner |
|---|---|
| Porto | Arsenal |
| Napoli | Barcelona |
| Paris Saint-Germain | Real Sociedad |
| Inter Milan | Atletico Madrid |
| PSV Eindhoven | Borussia Dortmund |
| Lazio | Bayern Munich |
| Copenhagen | Manchester City |
| RB Leipzig | Real Madrid |

## Full matchup probability matrices

`—` = impossible (same group); `0` = blocked by the association rule; `⚑` = same-association tie allowed by the exception.

### original

| Runner-up \ Winner | Bayern Munich (GER, A) | Arsenal (ENG, B) | Real Madrid (ESP, C) | Real Sociedad (ESP, D) | Atletico Madrid (ESP, E) | Borussia Dortmund (GER, F) | Manchester City (ENG, G) | Barcelona (ESP, H) |
|---|---|---|---|---|---|---|---|---|
| Copenhagen (DEN, A) | — | 13.59% | 13.59% | 13.59% | 13.59% | 17.30% | 14.75% | 13.59% |
| PSV Eindhoven (NED, B) | 16.54% | — | 13.21% | 13.21% | 13.21% | 16.54% | 14.10% | 13.21% |
| Napoli (ITA, C) | 16.54% | 13.21% | — | 13.21% | 13.21% | 16.54% | 14.10% | 13.21% |
| Inter Milan (ITA, D) | 16.54% | 13.21% | 13.21% | — | 13.21% | 16.54% | 14.10% | 13.21% |
| Lazio (ITA, E) | 16.54% | 13.21% | 13.21% | 13.21% | — | 16.54% | 14.10% | 13.21% |
| Paris Saint-Germain (FRA, F) | 17.30% | 13.59% | 13.59% | 13.59% | 13.59% | — | 14.75% | 13.59% |
| RB Leipzig (GER, G) | 0 | 20.00% | 20.00% | 20.00% | 20.00% | 0 | — | 20.00% |
| Porto (POR, H) | 16.54% | 13.21% | 13.21% | 13.21% | 13.21% | 16.54% | 14.10% | — |

### modified

| Runner-up \ Winner | Bayern Munich (GER, A) | Arsenal (ENG, B) | Real Madrid (ESP, C) | Real Sociedad (ESP, D) | Atletico Madrid (ESP, E) | Borussia Dortmund (GER, F) | Manchester City (ENG, G) | Barcelona (ESP, H) |
|---|---|---|---|---|---|---|---|---|
| Copenhagen (DEN, A) | — | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% |
| PSV Eindhoven (NED, B) | 14.29% | — | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% |
| Napoli (ITA, C) | 14.29% | 14.29% | — | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% |
| Inter Milan (ITA, D) | 14.29% | 14.29% | 14.29% | — | 14.29% | 14.29% | 14.29% | 14.29% |
| Lazio (ITA, E) | 14.29% | 14.29% | 14.29% | 14.29% | — | 14.29% | 14.29% | 14.29% |
| Paris Saint-Germain (FRA, F) | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% | — | 14.29% | 14.29% |
| RB Leipzig (GER, G) | 14.29% ⚑ | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% ⚑ | — | 14.29% |
| Porto (POR, H) | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% | 14.29% | — |
