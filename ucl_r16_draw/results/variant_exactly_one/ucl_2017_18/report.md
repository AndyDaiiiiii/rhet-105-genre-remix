# R16 draw comparison — UEFA Champions League 2017/18 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (exactly 1 same-association tie): winners v runners-up; no same-group ties; exactly 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 4,238 | 6,763 | +2,525 |
| P(draw contains a same-association tie) | 0.00% | 100.00% | +100.00 pp |
| Expected big clashes per draw | 0.528 | 0.849 | +0.321 |
| P(at least one big clash) (MC) | 49.25% | 72.57% | +23.32 pp |
| Expected mean coefficient gap per tie | 46.84 | 45.32 | -1.52 |
| Mean opponent entropy (bits, higher = less predictable) | 2.554 | 2.801 | +0.246 |

Big clubs (top 6 coefficients among the 16 clubs): Bayern Munich, Juventus, Sevilla, Real Madrid, Paris Saint-Germain, Barcelona.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Juventus v Roma | 16.37% |
| Chelsea v Liverpool | 15.01% |
| Chelsea v Tottenham Hotspur | 15.01% |
| Chelsea v Manchester United | 14.57% |
| Chelsea v Manchester City | 14.57% |
| Real Madrid v Barcelona | 12.24% |
| Sevilla v Barcelona | 12.24% |
| **Any same-association tie** | **100.00%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Chelsea v Barcelona | 41.26% | 7.90% | -33.36 pp |
| Juventus v Roma ⚑ | 0.00% | 16.37% | +16.37 pp |
| Chelsea v Liverpool ⚑ | 0.00% | 15.01% | +15.01 pp |
| Chelsea v Tottenham Hotspur ⚑ | 0.00% | 15.01% | +15.01 pp |
| Chelsea v Manchester United ⚑ | 0.00% | 14.57% | +14.57 pp |
| Chelsea v Manchester City ⚑ | 0.00% | 14.57% | +14.57 pp |
| Chelsea v Paris Saint-Germain | 29.37% | 16.47% | -12.90 pp |
| Chelsea v Besiktas | 29.37% | 16.47% | -12.90 pp |
| Sevilla v Barcelona ⚑ | 0.00% | 12.24% | +12.24 pp |
| Real Madrid v Barcelona ⚑ | 0.00% | 12.24% | +12.24 pp |
| Juventus v Liverpool | 18.91% | 13.89% | -5.02 pp |
| Juventus v Tottenham Hotspur | 18.91% | 13.89% | -5.02 pp |
| Juventus v Manchester United | 18.29% | 13.87% | -4.41 pp |
| Juventus v Manchester City | 18.29% | 13.87% | -4.41 pp |
| Sevilla v Roma | 18.91% | 14.51% | -4.40 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Chelsea | 112.1 | 78.6 | -33.5 |
| Sevilla | 74.5 | 84.2 | +9.7 |
| Barcelona | 99.2 | 108.7 | +9.5 |
| Real Madrid | 76.4 | 85.7 | +9.3 |
| Manchester United | 122.8 | 118.3 | -4.4 |
| Manchester City | 121.5 | 117.2 | -4.3 |
| Liverpool | 117.9 | 113.6 | -4.3 |
| Porto | 81.0 | 84.6 | +3.6 |
| Shakhtar Donetsk | 79.0 | 82.0 | +3.0 |
| Basel | 80.5 | 83.4 | +2.9 |
| Roma | 112.8 | 115.5 | +2.7 |
| Juventus | 70.3 | 72.9 | +2.6 |
| Besiktas | 112.9 | 115.2 | +2.3 |
| Bayern Munich | 76.2 | 78.5 | +2.3 |
| Tottenham Hotspur | 107.3 | 105.3 | -2.0 |
| Paris Saint-Germain | 106.6 | 107.2 | +0.6 |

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
| 4 | Sevilla (ESP) | Tottenham Hotspur (ENG) |  |
| 5 | Juventus (ITA) | Roma (ITA) | same-association tie |
| 6 | Porto (POR) | Manchester City (ENG) |  |
| 7 | Bayern Munich (GER) | Manchester United (ENG) |  |
| 8 | Basel (SUI) | Liverpool (ENG) |  |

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
| Basel (SUI, A) | — | 13.37% | 13.69% | 16.69% | 14.24% | 14.39% | 13.37% | 14.24% |
| Bayern Munich (GER, B) | 14.02% | — | 13.62% | 17.12% | 13.89% | 14.02% | 13.43% | 13.89% |
| Chelsea (ENG, C) | 14.57% ⚑ | 16.47% | — | 7.90% | 15.01% ⚑ | 14.57% ⚑ | 16.47% | 15.01% ⚑ |
| Juventus (ITA, D) | 13.87% | 14.05% | 16.37% ⚑ | — | 13.89% | 13.87% | 14.05% | 13.89% |
| Sevilla (ESP, E) | 14.56% | 14.65% | 14.51% | 12.24% ⚑ | — | 14.56% | 14.65% | 14.84% |
| Shakhtar Donetsk (UKR, F) | 14.39% | 13.37% | 13.69% | 16.69% | 14.24% | — | 13.37% | 14.24% |
| Porto (POR, G) | 14.02% | 13.43% | 13.62% | 17.12% | 13.89% | 14.02% | — | 13.89% |
| Real Madrid (ESP, H) | 14.56% | 14.65% | 14.51% | 12.24% ⚑ | 14.84% | 14.56% | 14.65% | — |
