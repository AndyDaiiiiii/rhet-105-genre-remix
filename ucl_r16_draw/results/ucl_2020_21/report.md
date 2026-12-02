# R16 draw comparison — UEFA Champions League 2020/21 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (at most 1 same-association tie): winners v runners-up; no same-group ties; at most 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 3,305 | 9,092 | +5,787 |
| P(draw contains a same-association tie) | 0.00% | 76.32% | +76.32 pp |
| Expected big clashes per draw | 0.696 | 0.796 | +0.100 |
| P(at least one big clash) (MC) | 59.94% | 66.76% | +6.82 pp |
| Expected mean coefficient gap per tie | 47.19 | 45.94 | -1.25 |
| Mean opponent entropy (bits, higher = less predictable) | 2.509 | 2.773 | +0.264 |

Big clubs (top 6 coefficients among the 16 clubs): Atletico Madrid, Barcelona, Bayern Munich, Real Madrid, Manchester City, Juventus.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Borussia Monchengladbach v Bayern Munich | 9.06% |
| Borussia Monchengladbach v Borussia Dortmund | 9.01% |
| Atletico Madrid v Real Madrid | 8.85% |
| Barcelona v Real Madrid | 8.74% |
| Sevilla v Real Madrid | 8.51% |
| RB Leipzig v Bayern Munich | 8.44% |
| RB Leipzig v Borussia Dortmund | 8.40% |
| Lazio v Juventus | 7.76% |
| Atalanta v Juventus | 7.55% |
| **Any same-association tie** | **76.32%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| RB Leipzig v Real Madrid | 30.47% | 19.36% | -11.11 pp |
| Borussia Monchengladbach v Bayern Munich ⚑ | 0.00% | 9.06% | +9.06 pp |
| Borussia Monchengladbach v Borussia Dortmund ⚑ | 0.00% | 9.01% | +9.01 pp |
| Atletico Madrid v Real Madrid ⚑ | 0.00% | 8.85% | +8.85 pp |
| Barcelona v Real Madrid ⚑ | 0.00% | 8.74% | +8.74 pp |
| Sevilla v Real Madrid ⚑ | 0.00% | 8.51% | +8.51 pp |
| RB Leipzig v Bayern Munich ⚑ | 0.00% | 8.44% | +8.44 pp |
| RB Leipzig v Borussia Dortmund ⚑ | 0.00% | 8.40% | +8.40 pp |
| Lazio v Juventus ⚑ | 0.00% | 7.76% | +7.76 pp |
| Borussia Monchengladbach v Juventus | 25.58% | 17.88% | -7.69 pp |
| Atalanta v Juventus ⚑ | 0.00% | 7.55% | +7.55 pp |
| Lazio v Real Madrid | 25.36% | 18.64% | -6.71 pp |
| Atletico Madrid v Borussia Dortmund | 22.80% | 17.39% | -5.41 pp |
| Barcelona v Bayern Munich | 22.23% | 17.07% | -5.17 pp |
| Atalanta v Real Madrid | 23.70% | 18.62% | -5.08 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Real Madrid | 57.4 | 73.7 | +16.4 |
| Borussia Dortmund | 98.7 | 88.0 | -10.7 |
| Bayern Munich | 80.3 | 73.5 | -6.8 |
| Juventus | 78.3 | 74.8 | -3.6 |
| Atletico Madrid | 101.5 | 104.8 | +3.3 |
| RB Leipzig | 113.7 | 111.1 | -2.6 |
| Lazio | 117.6 | 115.4 | -2.2 |
| Barcelona | 106.3 | 108.1 | +1.8 |
| Sevilla | 111.4 | 113.2 | +1.8 |
| Liverpool | 80.3 | 82.0 | +1.7 |
| Porto | 112.4 | 111.0 | -1.4 |
| Chelsea | 71.5 | 72.6 | +1.1 |
| Atalanta | 113.6 | 112.6 | -1.0 |
| Paris Saint-Germain | 76.3 | 77.3 | +1.0 |
| Manchester City | 73.1 | 74.0 | +0.9 |
| Borussia Monchengladbach | 106.4 | 106.7 | +0.3 |

## Example draws (first simulated draw of each rule set)

### original

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | RB Leipzig (GER) | Manchester City (ENG) |  |
| 2 | Lazio (ITA) | Paris Saint-Germain (FRA) |  |
| 3 | Porto (POR) | Real Madrid (ESP) |  |
| 4 | Sevilla (ESP) | Borussia Dortmund (GER) |  |
| 5 | Borussia Monchengladbach (GER) | Juventus (ITA) |  |
| 6 | Barcelona (ESP) | Liverpool (ENG) |  |
| 7 | Atalanta (ITA) | Bayern Munich (GER) |  |
| 8 | Atletico Madrid (ESP) | Chelsea (ENG) |  |

### modified

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | RB Leipzig (GER) | Real Madrid (ESP) |  |
| 2 | Lazio (ITA) | Juventus (ITA) | same-association tie |
| 3 | Porto (POR) | Liverpool (ENG) |  |
| 4 | Sevilla (ESP) | Borussia Dortmund (GER) |  |
| 5 | Borussia Monchengladbach (GER) | Paris Saint-Germain (FRA) |  |
| 6 | Barcelona (ESP) | Manchester City (ENG) |  |
| 7 | Atalanta (ITA) | Bayern Munich (GER) |  |
| 8 | Atletico Madrid (ESP) | Chelsea (ENG) |  |

### Real draw (for reference)

| Runner-up | Winner |
|---|---|
| Borussia Monchengladbach | Manchester City |
| Lazio | Bayern Munich |
| Atletico Madrid | Chelsea |
| RB Leipzig | Liverpool |
| Porto | Juventus |
| Barcelona | Paris Saint-Germain |
| Sevilla | Borussia Dortmund |
| Atalanta | Real Madrid |

## Full matchup probability matrices

`—` = impossible (same group); `0` = blocked by the association rule; `⚑` = same-association tie allowed by the exception.

### original

| Runner-up \ Winner | Bayern Munich (GER, A) | Real Madrid (ESP, B) | Manchester City (ENG, C) | Liverpool (ENG, D) | Chelsea (ENG, E) | Borussia Dortmund (GER, F) | Juventus (ITA, G) | Paris Saint-Germain (FRA, H) |
|---|---|---|---|---|---|---|---|---|
| Atletico Madrid (ESP, A) | — | 0 | 13.98% | 14.23% | 14.48% | 22.80% | 19.71% | 14.81% |
| Borussia Monchengladbach (GER, B) | 0 | — | 18.04% | 18.38% | 18.62% | 0 | 25.58% | 19.38% |
| Porto (POR, C) | 16.42% | 20.47% | — | 10.63% | 10.67% | 16.18% | 14.68% | 10.95% |
| Atalanta (ITA, D) | 19.22% | 23.70% | 12.40% | — | 12.65% | 19.06% | 0 | 12.96% |
| Sevilla (ESP, E) | 21.17% | 0 | 13.08% | 13.30% | — | 20.40% | 18.32% | 13.72% |
| Lazio (ITA, F) | 20.95% | 25.36% | 13.07% | 13.43% | 13.35% | — | 0 | 13.84% |
| Barcelona (ESP, G) | 22.23% | 0 | 13.68% | 14.04% | 14.16% | 21.55% | — | 14.35% |
| RB Leipzig (GER, H) | 0 | 30.47% | 15.74% | 15.99% | 16.08% | 0 | 21.72% | — |

### modified

| Runner-up \ Winner | Bayern Munich (GER, A) | Real Madrid (ESP, B) | Manchester City (ENG, C) | Liverpool (ENG, D) | Chelsea (ENG, E) | Borussia Dortmund (GER, F) | Juventus (ITA, G) | Paris Saint-Germain (FRA, H) |
|---|---|---|---|---|---|---|---|---|
| Atletico Madrid (ESP, A) | — | 8.85% ⚑ | 14.01% | 14.14% | 14.33% | 17.39% | 16.86% | 14.42% |
| Borussia Monchengladbach (GER, B) | 9.06% ⚑ | — | 15.71% | 15.82% | 15.97% | 9.01% ⚑ | 17.88% | 16.54% |
| Porto (POR, C) | 15.18% | 17.28% | — | 12.36% | 12.37% | 15.26% | 15.03% | 12.53% |
| Atalanta (ITA, D) | 16.22% | 18.62% | 13.49% | — | 13.64% | 16.64% | 7.55% ⚑ | 13.83% |
| Sevilla (ESP, E) | 16.85% | 8.51% ⚑ | 13.68% | 13.82% | — | 16.42% | 16.77% | 13.95% |
| Lazio (ITA, F) | 17.18% | 18.64% | 13.88% | 14.17% | 14.02% | — | 7.76% ⚑ | 14.36% |
| Barcelona (ESP, G) | 17.07% | 8.74% ⚑ | 14.10% | 14.39% | 14.45% | 16.87% | — | 14.38% |
| RB Leipzig (GER, H) | 8.44% ⚑ | 19.36% | 15.12% | 15.30% | 15.23% | 8.40% ⚑ | 18.15% | — |
