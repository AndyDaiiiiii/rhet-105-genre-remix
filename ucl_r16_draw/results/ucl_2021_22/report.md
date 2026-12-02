# R16 draw comparison — UEFA Champions League 2021/22 Round of 16 (re-drawn after the software error)

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (at most 1 same-association tie): winners v runners-up; no same-group ties; at most 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 4,781 | 10,929 | +6,148 |
| P(draw contains a same-association tie) | 0.00% | 66.62% | +66.62 pp |
| Expected big clashes per draw | 0.511 | 0.548 | +0.037 |
| P(at least one big clash) (MC) | 51.03% | 54.87% | +3.85 pp |
| Expected mean coefficient gap per tie | 43.61 | 43.62 | +0.01 |
| Mean opponent entropy (bits, higher = less predictable) | 2.583 | 2.791 | +0.207 |

Big clubs (top 6 coefficients among the 16 clubs): Atletico Madrid, Manchester City, Liverpool, Real Madrid, Bayern Munich, Juventus.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Chelsea v Manchester United | 10.34% |
| Chelsea v Liverpool | 10.34% |
| Chelsea v Manchester City | 10.31% |
| Atletico Madrid v Real Madrid | 9.16% |
| Villarreal v Real Madrid | 9.16% |
| Inter Milan v Juventus | 8.90% |
| Paris Saint-Germain v Lille | 8.40% |
| **Any same-association tie** | **66.62%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Chelsea v Real Madrid | 31.27% | 17.54% | -13.73 pp |
| Chelsea v Liverpool ⚑ | 0.00% | 10.34% | +10.34 pp |
| Chelsea v Manchester United ⚑ | 0.00% | 10.34% | +10.34 pp |
| Chelsea v Manchester City ⚑ | 0.00% | 10.31% | +10.31 pp |
| Atletico Madrid v Real Madrid ⚑ | 0.00% | 9.16% | +9.16 pp |
| Villarreal v Real Madrid ⚑ | 0.00% | 9.16% | +9.16 pp |
| Inter Milan v Juventus ⚑ | 0.00% | 8.90% | +8.90 pp |
| Paris Saint-Germain v Lille ⚑ | 0.00% | 8.40% | +8.40 pp |
| Chelsea v Lille | 25.19% | 17.64% | -7.55 pp |
| Chelsea v Ajax | 21.77% | 16.92% | -4.85 pp |
| Chelsea v Bayern Munich | 21.77% | 16.92% | -4.85 pp |
| Atletico Madrid v Manchester United | 18.71% | 15.62% | -3.09 pp |
| Villarreal v Liverpool | 18.71% | 15.62% | -3.09 pp |
| Inter Milan v Liverpool | 18.71% | 15.67% | -3.04 pp |
| Inter Milan v Manchester United | 18.71% | 15.67% | -3.04 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Paris Saint-Germain | 115.4 | 108.0 | -7.4 |
| Chelsea | 94.5 | 100.4 | +5.9 |
| Juventus | 80.2 | 76.7 | -3.5 |
| Liverpool | 68.6 | 71.3 | +2.7 |
| Manchester City | 69.3 | 71.6 | +2.3 |
| Atletico Madrid | 100.4 | 102.0 | +1.7 |
| Bayern Munich | 82.4 | 80.9 | -1.5 |
| Ajax | 83.3 | 81.9 | -1.4 |
| Benfica | 103.7 | 102.3 | -1.4 |
| Manchester United | 77.4 | 78.6 | +1.2 |
| Villarreal | 103.2 | 104.4 | +1.2 |
| Lille | 77.8 | 78.9 | +1.0 |
| Inter Milan | 100.4 | 101.3 | +0.9 |
| Real Madrid | 81.0 | 80.2 | -0.8 |
| Sporting CP | 109.6 | 109.1 | -0.5 |
| Red Bull Salzburg | 116.9 | 116.5 | -0.4 |

## Example draws (first simulated draw of each rule set)

### original

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Chelsea (ENG) | Real Madrid (ESP) |  |
| 2 | Villarreal (ESP) | Lille (FRA) |  |
| 3 | Sporting CP (POR) | Liverpool (ENG) |  |
| 4 | Benfica (POR) | Manchester United (ENG) |  |
| 5 | Atletico Madrid (ESP) | Juventus (ITA) |  |
| 6 | Inter Milan (ITA) | Ajax (NED) |  |
| 7 | Paris Saint-Germain (FRA) | Bayern Munich (GER) |  |
| 8 | Red Bull Salzburg (AUT) | Manchester City (ENG) |  |

### modified

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Chelsea (ENG) | Liverpool (ENG) | same-association tie |
| 2 | Villarreal (ESP) | Juventus (ITA) |  |
| 3 | Sporting CP (POR) | Real Madrid (ESP) |  |
| 4 | Benfica (POR) | Manchester United (ENG) |  |
| 5 | Atletico Madrid (ESP) | Lille (FRA) |  |
| 6 | Inter Milan (ITA) | Ajax (NED) |  |
| 7 | Paris Saint-Germain (FRA) | Bayern Munich (GER) |  |
| 8 | Red Bull Salzburg (AUT) | Manchester City (ENG) |  |

### Real draw (for reference)

| Runner-up | Winner |
|---|---|
| Red Bull Salzburg | Bayern Munich |
| Sporting CP | Manchester City |
| Benfica | Ajax |
| Chelsea | Lille |
| Atletico Madrid | Manchester United |
| Villarreal | Juventus |
| Inter Milan | Liverpool |
| Paris Saint-Germain | Real Madrid |

## Full matchup probability matrices

`—` = impossible (same group); `0` = blocked by the association rule; `⚑` = same-association tie allowed by the exception.

### original

| Runner-up \ Winner | Manchester City (ENG, A) | Liverpool (ENG, B) | Ajax (NED, C) | Real Madrid (ESP, D) | Bayern Munich (GER, E) | Manchester United (ENG, F) | Lille (FRA, G) | Juventus (ITA, H) |
|---|---|---|---|---|---|---|---|---|
| Paris Saint-Germain (FRA, A) | — | 17.86% | 13.53% | 19.36% | 13.53% | 17.86% | 0 | 17.86% |
| Atletico Madrid (ESP, B) | 18.44% | — | 13.98% | 0 | 13.98% | 18.71% | 16.18% | 18.71% |
| Sporting CP (POR, C) | 14.75% | 14.82% | — | 16.37% | 11.28% | 14.82% | 13.13% | 14.82% |
| Inter Milan (ITA, D) | 18.44% | 18.71% | 13.98% | — | 13.98% | 18.71% | 16.18% | 0 |
| Benfica (POR, E) | 14.75% | 14.82% | 11.28% | 16.37% | — | 14.82% | 13.13% | 14.82% |
| Villarreal (ESP, F) | 18.44% | 18.71% | 13.98% | 0 | 13.98% | — | 16.18% | 18.71% |
| Red Bull Salzburg (AUT, G) | 15.17% | 15.08% | 11.48% | 16.62% | 11.48% | 15.08% | — | 15.08% |
| Chelsea (ENG, H) | 0 | 0 | 21.77% | 31.27% | 21.77% | 0 | 25.19% | — |

### modified

| Runner-up \ Winner | Manchester City (ENG, A) | Liverpool (ENG, B) | Ajax (NED, C) | Real Madrid (ESP, D) | Bayern Munich (GER, E) | Manchester United (ENG, F) | Lille (FRA, G) | Juventus (ITA, H) |
|---|---|---|---|---|---|---|---|---|
| Paris Saint-Germain (FRA, A) | — | 15.45% | 14.11% | 16.80% | 14.11% | 15.45% | 8.40% ⚑ | 15.68% |
| Atletico Madrid (ESP, B) | 15.46% | — | 14.28% | 9.16% ⚑ | 14.28% | 15.62% | 15.31% | 15.88% |
| Sporting CP (POR, C) | 14.31% | 14.27% | — | 15.72% | 12.96% | 14.27% | 13.97% | 14.51% |
| Inter Milan (ITA, D) | 15.59% | 15.67% | 14.38% | — | 14.38% | 15.67% | 15.41% | 8.90% ⚑ |
| Benfica (POR, E) | 14.31% | 14.27% | 12.96% | 15.72% | — | 14.27% | 13.97% | 14.51% |
| Villarreal (ESP, F) | 15.46% | 15.62% | 14.28% | 9.16% ⚑ | 14.28% | — | 15.31% | 15.88% |
| Red Bull Salzburg (AUT, G) | 14.56% | 14.38% | 13.07% | 15.90% | 13.07% | 14.38% | — | 14.63% |
| Chelsea (ENG, H) | 10.31% ⚑ | 10.34% ⚑ | 16.92% | 17.54% | 16.92% | 10.34% ⚑ | 17.64% | — |
