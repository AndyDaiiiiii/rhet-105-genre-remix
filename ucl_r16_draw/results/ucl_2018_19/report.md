# R16 draw comparison — UEFA Champions League 2018/19 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (at most 1 same-association tie): winners v runners-up; no same-group ties; at most 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 3,694 | 9,221 | +5,527 |
| P(draw contains a same-association tie) | 0.00% | 73.61% | +73.61 pp |
| Expected big clashes per draw | 0.555 | 0.654 | +0.099 |
| P(at least one big clash) (MC) | 55.39% | 65.53% | +10.14 pp |
| Expected mean coefficient gap per tie | 49.58 | 48.51 | -1.07 |
| Mean opponent entropy (bits, higher = less predictable) | 2.533 | 2.774 | +0.241 |

Big clubs (top 6 coefficients among the 16 clubs): Atletico Madrid, Barcelona, Paris Saint-Germain, Bayern Munich, Real Madrid, Juventus.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Liverpool v Manchester City | 8.88% |
| Tottenham Hotspur v Manchester City | 8.86% |
| Manchester United v Manchester City | 8.84% |
| Atletico Madrid v Barcelona | 8.02% |
| Atletico Madrid v Real Madrid | 7.99% |
| Schalke 04 v Borussia Dortmund | 7.95% |
| Schalke 04 v Bayern Munich | 7.84% |
| Lyon v Paris Saint-Germain | 7.76% |
| Roma v Juventus | 7.48% |
| **Any same-association tie** | **73.61%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Atletico Madrid v Manchester City | 28.19% | 18.92% | -9.27 pp |
| Liverpool v Manchester City ⚑ | 0.00% | 8.88% | +8.88 pp |
| Tottenham Hotspur v Manchester City ⚑ | 0.00% | 8.86% | +8.86 pp |
| Manchester United v Manchester City ⚑ | 0.00% | 8.84% | +8.84 pp |
| Schalke 04 v Manchester City | 27.25% | 18.83% | -8.42 pp |
| Atletico Madrid v Barcelona ⚑ | 0.00% | 8.02% | +8.02 pp |
| Atletico Madrid v Real Madrid ⚑ | 0.00% | 7.99% | +7.99 pp |
| Schalke 04 v Borussia Dortmund ⚑ | 0.00% | 7.95% | +7.95 pp |
| Schalke 04 v Bayern Munich ⚑ | 0.00% | 7.84% | +7.84 pp |
| Lyon v Paris Saint-Germain ⚑ | 0.00% | 7.76% | +7.76 pp |
| Roma v Juventus ⚑ | 0.00% | 7.48% | +7.48 pp |
| Roma v Manchester City | 23.76% | 18.30% | -5.46 pp |
| Ajax v Manchester City | 20.80% | 17.36% | -3.43 pp |
| Atletico Madrid v Paris Saint-Germain | 18.55% | 16.27% | -2.28 pp |
| Atletico Madrid v Juventus | 18.51% | 16.44% | -2.07 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Barcelona | 64.9 | 71.0 | +6.1 |
| Atletico Madrid | 110.7 | 116.7 | +6.0 |
| Real Madrid | 65.5 | 71.5 | +6.0 |
| Manchester City | 86.1 | 80.5 | -5.7 |
| Paris Saint-Germain | 82.2 | 79.4 | -2.8 |
| Liverpool | 122.7 | 120.4 | -2.3 |
| Manchester United | 118.8 | 116.8 | -1.9 |
| Tottenham Hotspur | 118.3 | 116.5 | -1.8 |
| Lyon | 122.7 | 120.9 | -1.8 |
| Roma | 107.5 | 109.1 | +1.6 |
| Bayern Munich | 79.0 | 77.4 | -1.6 |
| Juventus | 76.5 | 75.1 | -1.4 |
| Porto | 78.0 | 77.5 | -0.5 |
| Ajax | 113.6 | 114.0 | +0.4 |
| Borussia Dortmund | 65.9 | 65.6 | -0.3 |
| Schalke 04 | 121.7 | 121.5 | -0.2 |

## Example draws (first simulated draw of each rule set)

### original

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Manchester United (ENG) | Barcelona (ESP) |  |
| 2 | Lyon (FRA) | Juventus (ITA) |  |
| 3 | Liverpool (ENG) | Porto (POR) |  |
| 4 | Ajax (NED) | Manchester City (ENG) |  |
| 5 | Tottenham Hotspur (ENG) | Real Madrid (ESP) |  |
| 6 | Schalke 04 (GER) | Paris Saint-Germain (FRA) |  |
| 7 | Atletico Madrid (ESP) | Bayern Munich (GER) |  |
| 8 | Roma (ITA) | Borussia Dortmund (GER) |  |

### modified

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Manchester United (ENG) | Barcelona (ESP) |  |
| 2 | Lyon (FRA) | Real Madrid (ESP) |  |
| 3 | Liverpool (ENG) | Porto (POR) |  |
| 4 | Ajax (NED) | Manchester City (ENG) |  |
| 5 | Tottenham Hotspur (ENG) | Juventus (ITA) |  |
| 6 | Schalke 04 (GER) | Paris Saint-Germain (FRA) |  |
| 7 | Atletico Madrid (ESP) | Bayern Munich (GER) |  |
| 8 | Roma (ITA) | Borussia Dortmund (GER) |  |

### Real draw (for reference)

| Runner-up | Winner |
|---|---|
| Schalke 04 | Manchester City |
| Atletico Madrid | Juventus |
| Manchester United | Paris Saint-Germain |
| Tottenham Hotspur | Borussia Dortmund |
| Lyon | Barcelona |
| Roma | Porto |
| Ajax | Real Madrid |
| Liverpool | Bayern Munich |

## Full matchup probability matrices

`—` = impossible (same group); `0` = blocked by the association rule; `⚑` = same-association tie allowed by the exception.

### original

| Runner-up \ Winner | Borussia Dortmund (GER, A) | Barcelona (ESP, B) | Paris Saint-Germain (FRA, C) | Porto (POR, D) | Bayern Munich (GER, E) | Manchester City (ENG, F) | Real Madrid (ESP, G) | Juventus (ITA, H) |
|---|---|---|---|---|---|---|---|---|
| Atletico Madrid (ESP, A) | — | 0 | 18.55% | 16.35% | 18.41% | 28.19% | 0 | 18.51% |
| Tottenham Hotspur (ENG, B) | 17.56% | — | 17.38% | 14.60% | 16.57% | 0 | 17.11% | 16.78% |
| Liverpool (ENG, C) | 17.50% | 17.38% | — | 14.65% | 16.62% | 0 | 17.04% | 16.82% |
| Schalke 04 (GER, D) | 0 | 18.50% | 18.04% | — | 0 | 27.25% | 18.31% | 17.89% |
| Ajax (NED, E) | 13.96% | 13.57% | 13.30% | 11.71% | — | 20.80% | 13.48% | 13.18% |
| Lyon (FRA, F) | 17.50% | 17.38% | 0 | 14.65% | 16.62% | — | 17.04% | 16.82% |
| Roma (ITA, G) | 16.13% | 15.92% | 15.42% | 13.49% | 15.28% | 23.76% | — | 0 |
| Manchester United (ENG, H) | 17.36% | 17.26% | 17.31% | 14.55% | 16.51% | 0 | 17.03% | — |

### modified

| Runner-up \ Winner | Borussia Dortmund (GER, A) | Barcelona (ESP, B) | Paris Saint-Germain (FRA, C) | Porto (POR, D) | Bayern Munich (GER, E) | Manchester City (ENG, F) | Real Madrid (ESP, G) | Juventus (ITA, H) |
|---|---|---|---|---|---|---|---|---|
| Atletico Madrid (ESP, A) | — | 8.02% ⚑ | 16.27% | 15.68% | 16.69% | 18.92% | 7.99% ⚑ | 16.44% |
| Tottenham Hotspur (ENG, B) | 15.54% | — | 15.67% | 14.25% | 15.05% | 8.86% ⚑ | 15.35% | 15.28% |
| Liverpool (ENG, C) | 15.50% | 15.46% | — | 14.34% | 15.15% | 8.88% ⚑ | 15.26% | 15.39% |
| Schalke 04 (GER, D) | 7.95% ⚑ | 16.50% | 16.07% | — | 7.84% ⚑ | 18.83% | 16.68% | 16.13% |
| Ajax (NED, E) | 14.37% | 13.92% | 13.70% | 12.99% | — | 17.37% | 13.93% | 13.73% |
| Lyon (FRA, F) | 15.74% | 15.61% | 7.76% ⚑ | 14.51% | 15.36% | — | 15.48% | 15.54% |
| Roma (ITA, G) | 15.48% | 15.10% | 14.83% | 13.96% | 14.85% | 18.30% | — | 7.48% ⚑ |
| Manchester United (ENG, H) | 15.42% | 15.39% | 15.70% | 14.27% | 15.07% | 8.84% ⚑ | 15.31% | — |
