# R16 draw comparison — UEFA Champions League 2017/18 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (at most 1 same-association tie): winners v runners-up; no same-group ties; at most 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 4,238 | 11,001 | +6,763 |
| P(draw contains a same-association tie) | 0.00% | 69.86% | +69.86 pp |
| Expected big clashes per draw | 0.528 | 0.761 | +0.233 |
| P(at least one big clash) (MC) | 49.25% | 65.78% | +16.54 pp |
| Expected mean coefficient gap per tie | 46.84 | 45.78 | -1.05 |
| Mean opponent entropy (bits, higher = less predictable) | 2.554 | 2.790 | +0.236 |

Big clubs (top 6 coefficients among the 16 clubs): Bayern Munich, Juventus, Sevilla, Real Madrid, Paris Saint-Germain, Barcelona.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Chelsea v Liverpool | 11.27% |
| Chelsea v Tottenham Hotspur | 11.27% |
| Chelsea v Manchester United | 11.07% |
| Chelsea v Manchester City | 11.07% |
| Juventus v Roma | 8.61% |
| Sevilla v Barcelona | 8.28% |
| Real Madrid v Barcelona | 8.28% |
| **Any same-association tie** | **69.86%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Chelsea v Barcelona | 41.26% | 17.41% | -23.86 pp |
| Chelsea v Liverpool ⚑ | 0.00% | 11.27% | +11.27 pp |
| Chelsea v Tottenham Hotspur ⚑ | 0.00% | 11.27% | +11.27 pp |
| Chelsea v Manchester United ⚑ | 0.00% | 11.07% | +11.07 pp |
| Chelsea v Manchester City ⚑ | 0.00% | 11.07% | +11.07 pp |
| Chelsea v Paris Saint-Germain | 29.37% | 18.96% | -10.41 pp |
| Chelsea v Besiktas | 29.37% | 18.96% | -10.41 pp |
| Juventus v Roma ⚑ | 0.00% | 8.61% | +8.61 pp |
| Sevilla v Barcelona ⚑ | 0.00% | 8.28% | +8.28 pp |
| Real Madrid v Barcelona ⚑ | 0.00% | 8.28% | +8.28 pp |
| Sevilla v Tottenham Hotspur | 18.91% | 15.77% | -3.14 pp |
| Real Madrid v Liverpool | 18.91% | 15.77% | -3.14 pp |
| Juventus v Liverpool | 18.91% | 15.78% | -3.13 pp |
| Juventus v Tottenham Hotspur | 18.91% | 15.78% | -3.13 pp |
| Sevilla v Manchester United | 18.29% | 15.47% | -2.82 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Chelsea | 112.1 | 87.5 | -24.6 |
| Sevilla | 74.5 | 81.3 | +6.8 |
| Real Madrid | 76.4 | 82.8 | +6.4 |
| Barcelona | 99.2 | 105.6 | +6.4 |
| Manchester United | 122.8 | 119.6 | -3.2 |
| Manchester City | 121.5 | 118.4 | -3.1 |
| Liverpool | 117.9 | 114.9 | -3.0 |
| Porto | 81.0 | 83.7 | +2.7 |
| Shakhtar Donetsk | 79.0 | 81.5 | +2.5 |
| Basel | 80.5 | 82.9 | +2.4 |
| Besiktas | 112.9 | 114.9 | +2.0 |
| Juventus | 70.3 | 72.3 | +1.9 |
| Bayern Munich | 76.2 | 78.0 | +1.8 |
| Roma | 112.8 | 114.1 | +1.3 |
| Tottenham Hotspur | 107.3 | 106.1 | -1.2 |
| Paris Saint-Germain | 106.6 | 107.4 | +0.8 |

## Example draws (first simulated draw of each rule set)

### original

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Real Madrid (ESP) | Paris Saint-Germain (FRA) |  |
| 2 | Shakhtar Donetsk (UKR) | Besiktas (TUR) |  |
| 3 | Chelsea (ENG) | Barcelona (ESP) |  |
| 4 | Sevilla (ESP) | Manchester City (ENG) |  |
| 5 | Bayern Munich (GER) | Tottenham Hotspur (ENG) |  |
| 6 | Juventus (ITA) | Liverpool (ENG) |  |
| 7 | Basel (SUI) | Roma (ITA) |  |
| 8 | Porto (POR) | Manchester United (ENG) |  |

### modified

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Real Madrid (ESP) | Paris Saint-Germain (FRA) |  |
| 2 | Shakhtar Donetsk (UKR) | Besiktas (TUR) |  |
| 3 | Chelsea (ENG) | Barcelona (ESP) |  |
| 4 | Sevilla (ESP) | Manchester City (ENG) |  |
| 5 | Bayern Munich (GER) | Tottenham Hotspur (ENG) |  |
| 6 | Juventus (ITA) | Roma (ITA) | same-association tie |
| 7 | Basel (SUI) | Liverpool (ENG) |  |
| 8 | Porto (POR) | Manchester United (ENG) |  |

### Real draw (for reference)

| Runner-up | Winner |
|---|---|
| Juventus | Tottenham Hotspur |
| Basel | Manchester City |
| Porto | Liverpool |
| Sevilla | Manchester United |
| Real Madrid | Paris Saint-Germain |
| Shakhtar Donetsk | Roma |
| Chelsea | Barcelona |
| Bayern Munich | Besiktas |

## Full matchup probability matrices

`—` = impossible (same group); `0` = blocked by the association rule; `⚑` = same-association tie allowed by the exception.

### original

| Runner-up \ Winner | Manchester United (ENG, A) | Paris Saint-Germain (FRA, B) | Roma (ITA, C) | Barcelona (ESP, D) | Liverpool (ENG, E) | Manchester City (ENG, F) | Besiktas (TUR, G) | Tottenham Hotspur (ENG, H) |
|---|---|---|---|---|---|---|---|---|
| Basel (SUI, A) | — | 10.85% | 15.93% | 14.96% | 15.93% | 15.54% | 10.85% | 15.93% |
| Bayern Munich (GER, B) | 14.80% | — | 15.16% | 14.41% | 15.16% | 14.80% | 10.53% | 15.16% |
| Chelsea (ENG, C) | 0 | 29.37% | — | 41.26% | 0 | 0 | 29.37% | 0 |
| Juventus (ITA, D) | 18.29% | 12.80% | 0 | — | 18.91% | 18.29% | 12.80% | 18.91% |
| Sevilla (ESP, E) | 18.29% | 12.80% | 18.91% | 0 | — | 18.29% | 12.80% | 18.91% |
| Shakhtar Donetsk (UKR, F) | 15.54% | 10.85% | 15.93% | 14.96% | 15.93% | — | 10.85% | 15.93% |
| Porto (POR, G) | 14.80% | 10.53% | 15.16% | 14.41% | 15.16% | 14.80% | — | 15.16% |
| Real Madrid (ESP, H) | 18.29% | 12.80% | 18.91% | 0 | 18.91% | 18.29% | 12.80% | — |

### modified

| Runner-up \ Winner | Manchester United (ENG, A) | Paris Saint-Germain (FRA, B) | Roma (ITA, C) | Barcelona (ESP, D) | Liverpool (ENG, E) | Manchester City (ENG, F) | Besiktas (TUR, G) | Tottenham Hotspur (ENG, H) |
|---|---|---|---|---|---|---|---|---|
| Basel (SUI, A) | — | 12.71% | 14.81% | 16.50% | 14.45% | 14.37% | 12.71% | 14.45% |
| Bayern Munich (GER, B) | 14.04% | — | 14.56% | 16.51% | 14.13% | 14.04% | 12.58% | 14.13% |
| Chelsea (ENG, C) | 11.07% ⚑ | 18.96% | — | 17.41% | 11.27% ⚑ | 11.07% ⚑ | 18.96% | 11.27% ⚑ |
| Juventus (ITA, D) | 15.55% | 14.36% | 8.61% ⚑ | — | 15.78% | 15.55% | 14.36% | 15.78% |
| Sevilla (ESP, E) | 15.47% | 14.34% | 16.32% | 8.28% ⚑ | — | 15.47% | 14.34% | 15.77% |
| Shakhtar Donetsk (UKR, F) | 14.37% | 12.71% | 14.81% | 16.50% | 14.45% | — | 12.71% | 14.45% |
| Porto (POR, G) | 14.04% | 12.58% | 14.56% | 16.51% | 14.13% | 14.04% | — | 14.13% |
| Real Madrid (ESP, H) | 15.47% | 14.34% | 16.32% | 8.28% ⚑ | 15.77% | 15.47% | 14.34% | — |
