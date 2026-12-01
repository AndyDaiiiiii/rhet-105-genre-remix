# R16 draw comparison — UEFA Champions League 2023/24 Round of 16 (last season of the old format)

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (exactly 1 same-association tie): winners v runners-up; no same-group ties; exactly 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 10,595 | 4,238 | -6,357 |
| P(draw contains a same-association tie) | 0.00% | 100.00% | +100.00 pp |
| Expected big clashes per draw | 0.992 | 1.028 | +0.035 |
| P(at least one big clash) (MC) | 79.50% | 78.29% | -1.20 pp |
| Expected mean coefficient gap per tie | 36.85 | 35.79 | -1.06 |
| Mean opponent entropy (bits, higher = less predictable) | 2.741 | 2.539 | -0.202 |

Big clubs (top 6 coefficients among the 16 clubs): Paris Saint-Germain, RB Leipzig, Bayern Munich, Real Madrid, Manchester City, Barcelona.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| RB Leipzig v Bayern Munich | 50.00% |
| RB Leipzig v Borussia Dortmund | 50.00% |
| **Any same-association tie** | **100.00%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| RB Leipzig v Bayern Munich ⚑ | 0.00% | 50.00% | +50.00 pp |
| RB Leipzig v Borussia Dortmund ⚑ | 0.00% | 50.00% | +50.00 pp |
| RB Leipzig v Arsenal | 20.00% | 0.00% | -20.00 pp |
| RB Leipzig v Real Madrid | 20.00% | 0.00% | -20.00 pp |
| RB Leipzig v Real Sociedad | 20.00% | 0.00% | -20.00 pp |
| RB Leipzig v Atletico Madrid | 20.00% | 0.00% | -20.00 pp |
| RB Leipzig v Barcelona | 20.00% | 0.00% | -20.00 pp |
| Copenhagen v Borussia Dortmund | 17.30% | 7.87% | -9.43 pp |
| Paris Saint-Germain v Bayern Munich | 17.30% | 7.87% | -9.43 pp |
| PSV Eindhoven v Bayern Munich | 16.54% | 8.43% | -8.11 pp |
| PSV Eindhoven v Borussia Dortmund | 16.54% | 8.43% | -8.11 pp |
| Napoli v Bayern Munich | 16.54% | 8.43% | -8.11 pp |
| Napoli v Borussia Dortmund | 16.54% | 8.43% | -8.11 pp |
| Inter Milan v Bayern Munich | 16.54% | 8.43% | -8.11 pp |
| Inter Milan v Borussia Dortmund | 16.54% | 8.43% | -8.11 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| RB Leipzig | 86.6 | 111.0 | +24.4 |
| Borussia Dortmund | 64.0 | 80.7 | +16.7 |
| Bayern Munich | 76.4 | 86.4 | +9.9 |
| Real Sociedad | 73.9 | 67.8 | -6.1 |
| Barcelona | 74.4 | 68.5 | -5.9 |
| Paris Saint-Germain | 103.8 | 98.3 | -5.4 |
| Real Madrid | 76.9 | 71.7 | -5.2 |
| Napoli | 98.4 | 93.4 | -5.0 |
| Atletico Madrid | 78.5 | 73.8 | -4.7 |
| Arsenal | 78.9 | 74.3 | -4.6 |
| Porto | 101.4 | 97.3 | -4.1 |
| Lazio | 102.6 | 98.8 | -3.7 |
| PSV Eindhoven | 104.8 | 101.8 | -3.1 |
| Inter Milan | 107.3 | 105.0 | -2.3 |
| Copenhagen | 95.1 | 94.4 | -0.7 |
| Manchester City | 71.1 | 70.9 | -0.2 |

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
| 6 | RB Leipzig (GER) | Bayern Munich (GER) | same-association tie |
| 7 | Inter Milan (ITA) | Atletico Madrid (ESP) |  |
| 8 | Copenhagen (DEN) | Real Madrid (ESP) |  |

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
| Copenhagen (DEN, A) | — | 15.74% | 15.74% | 15.74% | 15.74% | 7.87% | 13.44% | 15.74% |
| PSV Eindhoven (NED, B) | 8.43% | — | 17.13% | 17.13% | 17.13% | 8.43% | 14.63% | 17.13% |
| Napoli (ITA, C) | 8.43% | 17.13% | — | 17.13% | 17.13% | 8.43% | 14.63% | 17.13% |
| Inter Milan (ITA, D) | 8.43% | 17.13% | 17.13% | — | 17.13% | 8.43% | 14.63% | 17.13% |
| Lazio (ITA, E) | 8.43% | 17.13% | 17.13% | 17.13% | — | 8.43% | 14.63% | 17.13% |
| Paris Saint-Germain (FRA, F) | 7.87% | 15.74% | 15.74% | 15.74% | 15.74% | — | 13.44% | 15.74% |
| RB Leipzig (GER, G) | 50.00% ⚑ | 0 | 0 | 0 | 0 | 50.00% ⚑ | — | 0 |
| Porto (POR, H) | 8.43% | 17.13% | 17.13% | 17.13% | 17.13% | 8.43% | 14.63% | — |
