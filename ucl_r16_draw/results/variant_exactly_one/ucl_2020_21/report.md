# R16 draw comparison — UEFA Champions League 2020/21 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (exactly 1 same-association tie): winners v runners-up; no same-group ties; exactly 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 3,305 | 5,787 | +2,482 |
| P(draw contains a same-association tie) | 0.00% | 100.00% | +100.00 pp |
| Expected big clashes per draw | 0.696 | 0.826 | +0.130 |
| P(at least one big clash) (MC) | 59.94% | 68.68% | +8.74 pp |
| Expected mean coefficient gap per tie | 47.19 | 45.58 | -1.61 |
| Mean opponent entropy (bits, higher = less predictable) | 2.509 | 2.797 | +0.288 |

Big clubs (top 6 coefficients among the 16 clubs): Atletico Madrid, Barcelona, Bayern Munich, Real Madrid, Manchester City, Juventus.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Borussia Monchengladbach v Borussia Dortmund | 12.01% |
| Borussia Monchengladbach v Bayern Munich | 11.90% |
| Atletico Madrid v Real Madrid | 11.38% |
| Barcelona v Real Madrid | 11.30% |
| RB Leipzig v Bayern Munich | 10.98% |
| RB Leipzig v Borussia Dortmund | 10.94% |
| Sevilla v Real Madrid | 10.89% |
| Lazio v Juventus | 10.46% |
| Atalanta v Juventus | 10.14% |
| **Any same-association tie** | **100.00%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| RB Leipzig v Real Madrid | 30.47% | 16.36% | -14.11 pp |
| Borussia Monchengladbach v Borussia Dortmund ⚑ | 0.00% | 12.01% | +12.01 pp |
| Borussia Monchengladbach v Bayern Munich ⚑ | 0.00% | 11.90% | +11.90 pp |
| Atletico Madrid v Real Madrid ⚑ | 0.00% | 11.38% | +11.38 pp |
| Barcelona v Real Madrid ⚑ | 0.00% | 11.30% | +11.30 pp |
| RB Leipzig v Bayern Munich ⚑ | 0.00% | 10.98% | +10.98 pp |
| RB Leipzig v Borussia Dortmund ⚑ | 0.00% | 10.94% | +10.94 pp |
| Sevilla v Real Madrid ⚑ | 0.00% | 10.89% | +10.89 pp |
| Lazio v Juventus ⚑ | 0.00% | 10.46% | +10.46 pp |
| Borussia Monchengladbach v Juventus | 25.58% | 15.37% | -10.20 pp |
| Atalanta v Juventus ⚑ | 0.00% | 10.14% | +10.14 pp |
| Lazio v Real Madrid | 25.36% | 16.65% | -8.70 pp |
| Atletico Madrid v Borussia Dortmund | 22.80% | 16.00% | -6.80 pp |
| Atalanta v Real Madrid | 23.70% | 17.06% | -6.64 pp |
| Barcelona v Bayern Munich | 22.23% | 15.68% | -6.55 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Real Madrid | 57.4 | 78.5 | +21.1 |
| Borussia Dortmund | 98.7 | 84.7 | -14.0 |
| Bayern Munich | 80.3 | 71.6 | -8.6 |
| Juventus | 78.3 | 73.6 | -4.8 |
| Atletico Madrid | 101.5 | 105.7 | +4.2 |
| RB Leipzig | 113.7 | 110.4 | -3.3 |
| Lazio | 117.6 | 114.8 | -2.9 |
| Barcelona | 106.3 | 108.7 | +2.4 |
| Sevilla | 111.4 | 113.8 | +2.4 |
| Liverpool | 80.3 | 82.6 | +2.2 |
| Porto | 112.4 | 110.5 | -1.9 |
| Chelsea | 71.5 | 73.2 | +1.6 |
| Atalanta | 113.6 | 112.3 | -1.4 |
| Paris Saint-Germain | 76.3 | 77.6 | +1.2 |
| Manchester City | 73.1 | 74.3 | +1.2 |
| Borussia Monchengladbach | 106.4 | 106.8 | +0.4 |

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
| Atletico Madrid (ESP, A) | — | 11.38% ⚑ | 13.99% | 14.05% | 14.34% | 16.00% | 16.01% | 14.23% |
| Borussia Monchengladbach (GER, B) | 11.90% ⚑ | — | 14.92% | 14.93% | 15.07% | 12.01% ⚑ | 15.37% | 15.79% |
| Porto (POR, C) | 14.71% | 16.36% | — | 13.01% | 12.99% | 14.86% | 14.98% | 13.09% |
| Atalanta (ITA, D) | 15.04% | 17.06% | 13.90% | — | 13.95% | 15.81% | 10.14% ⚑ | 14.11% |
| Sevilla (ESP, E) | 15.70% | 10.89% ⚑ | 13.96% | 14.04% | — | 15.06% | 16.32% | 14.03% |
| Lazio (ITA, F) | 16.00% | 16.65% | 14.03% | 14.37% | 14.06% | — | 10.46% ⚑ | 14.43% |
| Barcelona (ESP, G) | 15.68% | 11.30% ⚑ | 14.24% | 14.51% | 14.63% | 15.32% | — | 14.32% |
| RB Leipzig (GER, H) | 10.98% ⚑ | 16.36% | 14.97% | 15.09% | 14.95% | 10.94% ⚑ | 16.71% | — |
