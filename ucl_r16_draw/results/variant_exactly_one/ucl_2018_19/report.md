# R16 draw comparison — UEFA Champions League 2018/19 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (exactly 1 same-association tie): winners v runners-up; no same-group ties; exactly 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 3,694 | 5,527 | +1,833 |
| P(draw contains a same-association tie) | 0.00% | 100.00% | +100.00 pp |
| Expected big clashes per draw | 0.555 | 0.685 | +0.131 |
| P(at least one big clash) (MC) | 55.39% | 68.60% | +13.21 pp |
| Expected mean coefficient gap per tie | 49.58 | 48.14 | -1.45 |
| Mean opponent entropy (bits, higher = less predictable) | 2.533 | 2.798 | +0.265 |

Big clubs (top 6 coefficients among the 16 clubs): Atletico Madrid, Barcelona, Paris Saint-Germain, Bayern Munich, Real Madrid, Juventus.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Tottenham Hotspur v Manchester City | 11.53% |
| Liverpool v Manchester City | 11.53% |
| Manchester United v Manchester City | 11.51% |
| Lyon v Paris Saint-Germain | 11.36% |
| Schalke 04 v Borussia Dortmund | 10.94% |
| Atletico Madrid v Real Madrid | 10.86% |
| Atletico Madrid v Barcelona | 10.84% |
| Roma v Juventus | 10.76% |
| Schalke 04 v Bayern Munich | 10.66% |
| **Any same-association tie** | **100.00%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Atletico Madrid v Manchester City | 28.19% | 15.95% | -12.24 pp |
| Tottenham Hotspur v Manchester City ⚑ | 0.00% | 11.53% | +11.53 pp |
| Liverpool v Manchester City ⚑ | 0.00% | 11.53% | +11.53 pp |
| Manchester United v Manchester City ⚑ | 0.00% | 11.51% | +11.51 pp |
| Lyon v Paris Saint-Germain ⚑ | 0.00% | 11.36% | +11.36 pp |
| Schalke 04 v Manchester City | 27.25% | 16.05% | -11.20 pp |
| Schalke 04 v Borussia Dortmund ⚑ | 0.00% | 10.94% | +10.94 pp |
| Atletico Madrid v Real Madrid ⚑ | 0.00% | 10.86% | +10.86 pp |
| Atletico Madrid v Barcelona ⚑ | 0.00% | 10.84% | +10.84 pp |
| Roma v Juventus ⚑ | 0.00% | 10.76% | +10.76 pp |
| Schalke 04 v Bayern Munich ⚑ | 0.00% | 10.66% | +10.66 pp |
| Roma v Manchester City | 23.76% | 16.78% | -6.98 pp |
| Ajax v Manchester City | 20.80% | 16.65% | -4.15 pp |
| Atletico Madrid v Paris Saint-Germain | 18.55% | 15.14% | -3.40 pp |
| Atletico Madrid v Juventus | 18.51% | 15.46% | -3.05 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Barcelona | 64.9 | 73.2 | +8.3 |
| Real Madrid | 65.5 | 73.7 | +8.2 |
| Atletico Madrid | 110.7 | 118.8 | +8.2 |
| Manchester City | 86.1 | 78.6 | -7.5 |
| Paris Saint-Germain | 82.2 | 78.1 | -4.1 |
| Liverpool | 122.7 | 119.7 | -3.0 |
| Lyon | 122.7 | 120.1 | -2.6 |
| Manchester United | 118.8 | 116.3 | -2.5 |
| Tottenham Hotspur | 118.3 | 116.0 | -2.4 |
| Roma | 107.5 | 109.8 | +2.2 |
| Juventus | 76.5 | 74.5 | -2.0 |
| Bayern Munich | 79.0 | 77.0 | -2.0 |
| Porto | 78.0 | 77.4 | -0.5 |
| Ajax | 113.6 | 114.0 | +0.4 |
| Borussia Dortmund | 65.9 | 65.5 | -0.4 |
| Schalke 04 | 121.7 | 121.4 | -0.3 |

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
| 6 | Schalke 04 (GER) | Bayern Munich (GER) | same-association tie |
| 7 | Atletico Madrid (ESP) | Paris Saint-Germain (FRA) |  |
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
| Atletico Madrid (ESP, A) | — | 10.84% ⚑ | 15.14% | 15.51% | 16.24% | 15.95% | 10.86% ⚑ | 15.46% |
| Tottenham Hotspur (ENG, B) | 14.85% | — | 15.21% | 14.18% | 14.54% | 11.53% ⚑ | 14.85% | 14.84% |
| Liverpool (ENG, C) | 14.82% | 14.98% | — | 14.31% | 14.70% | 11.53% ⚑ | 14.65% | 15.02% |
| Schalke 04 (GER, D) | 10.94% ⚑ | 15.78% | 15.11% | — | 10.66% ⚑ | 16.05% | 16.16% | 15.29% |
| Ajax (NED, E) | 14.56% | 13.94% | 13.62% | 13.52% | — | 16.65% | 14.01% | 13.70% |
| Lyon (FRA, F) | 14.99% | 14.89% | 11.36% ⚑ | 14.30% | 14.78% | — | 14.75% | 14.93% |
| Roma (ITA, G) | 15.10% | 14.67% | 14.25% | 13.96% | 14.49% | 16.78% | — | 10.76% ⚑ |
| Manchester United (ENG, H) | 14.73% | 14.91% | 15.31% | 14.23% | 14.59% | 11.51% ⚑ | 14.72% | — |
