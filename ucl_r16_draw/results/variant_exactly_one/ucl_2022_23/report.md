# R16 draw comparison — UEFA Champions League 2022/23 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (exactly 1 same-association tie): winners v runners-up; no same-group ties; exactly 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 3,876 | 5,942 | +2,066 |
| P(draw contains a same-association tie) | 0.00% | 100.00% | +100.00 pp |
| Expected big clashes per draw | 1.166 | 1.124 | -0.043 |
| P(at least one big clash) (MC) | 86.49% | 82.89% | -3.60 pp |
| Expected mean coefficient gap per tie | 36.73 | 37.11 | +0.38 |
| Mean opponent entropy (bits, higher = less predictable) | 2.539 | 2.801 | +0.262 |

Big clubs (top 6 coefficients among the 16 clubs): Liverpool, Paris Saint-Germain, Bayern Munich, Chelsea, Real Madrid, Manchester City.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Inter Milan v Napoli | 13.98% |
| AC Milan v Napoli | 12.89% |
| Liverpool v Tottenham Hotspur | 12.47% |
| Liverpool v Manchester City | 12.47% |
| Liverpool v Chelsea | 12.38% |
| Borussia Dortmund v Bayern Munich | 12.03% |
| Eintracht Frankfurt v Bayern Munich | 12.03% |
| RB Leipzig v Bayern Munich | 11.75% |
| **Any same-association tie** | **100.00%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Liverpool v Bayern Munich | 37.12% | 12.04% | -25.08 pp |
| Inter Milan v Napoli ⚑ | 0.00% | 13.98% | +13.98 pp |
| AC Milan v Napoli ⚑ | 0.00% | 12.89% | +12.89 pp |
| Liverpool v Tottenham Hotspur ⚑ | 0.00% | 12.47% | +12.47 pp |
| Liverpool v Manchester City ⚑ | 0.00% | 12.47% | +12.47 pp |
| Liverpool v Chelsea ⚑ | 0.00% | 12.38% | +12.38 pp |
| Eintracht Frankfurt v Bayern Munich ⚑ | 0.00% | 12.03% | +12.03 pp |
| Borussia Dortmund v Bayern Munich ⚑ | 0.00% | 12.03% | +12.03 pp |
| RB Leipzig v Bayern Munich ⚑ | 0.00% | 11.75% | +11.75 pp |
| Eintracht Frankfurt v Napoli | 22.22% | 14.72% | -7.50 pp |
| Borussia Dortmund v Napoli | 22.22% | 14.72% | -7.50 pp |
| AC Milan v Bayern Munich | 23.95% | 16.93% | -7.03 pp |
| RB Leipzig v Napoli | 21.34% | 14.89% | -6.45 pp |
| Liverpool v Real Madrid | 21.28% | 16.80% | -4.48 pp |
| Inter Milan v Tottenham Hotspur | 18.89% | 14.51% | -4.38 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Bayern Munich | 90.8 | 77.9 | -12.8 |
| Manchester City | 67.7 | 76.7 | +9.0 |
| Tottenham Hotspur | 70.8 | 79.2 | +8.5 |
| Chelsea | 74.8 | 82.6 | +7.8 |
| AC Milan | 107.2 | 100.8 | -6.4 |
| Borussia Dortmund | 90.5 | 96.6 | +6.1 |
| Napoli | 76.7 | 70.7 | -6.0 |
| Inter Milan | 102.4 | 97.4 | -5.0 |
| Eintracht Frankfurt | 99.8 | 104.3 | +4.6 |
| RB Leipzig | 93.9 | 98.3 | +4.4 |
| Liverpool | 106.5 | 103.2 | -3.3 |
| Benfica | 78.2 | 75.5 | -2.7 |
| Real Madrid | 81.3 | 79.0 | -2.3 |
| Porto | 84.7 | 83.3 | -1.4 |
| Club Brugge | 106.8 | 106.4 | -0.4 |
| Paris Saint-Germain | 108.9 | 109.0 | +0.0 |

## Example draws (first simulated draw of each rule set)

### original

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Paris Saint-Germain (FRA) | Porto (POR) |  |
| 2 | RB Leipzig (GER) | Benfica (POR) |  |
| 3 | Inter Milan (ITA) | Chelsea (ENG) |  |
| 4 | AC Milan (ITA) | Real Madrid (ESP) |  |
| 5 | Club Brugge (BEL) | Manchester City (ENG) |  |
| 6 | Borussia Dortmund (GER) | Tottenham Hotspur (ENG) |  |
| 7 | Eintracht Frankfurt (GER) | Napoli (ITA) |  |
| 8 | Liverpool (ENG) | Bayern Munich (GER) |  |

### modified

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Paris Saint-Germain (FRA) | Porto (POR) |  |
| 2 | RB Leipzig (GER) | Manchester City (ENG) |  |
| 3 | Inter Milan (ITA) | Tottenham Hotspur (ENG) |  |
| 4 | AC Milan (ITA) | Real Madrid (ESP) |  |
| 5 | Club Brugge (BEL) | Chelsea (ENG) |  |
| 6 | Borussia Dortmund (GER) | Bayern Munich (GER) | same-association tie |
| 7 | Eintracht Frankfurt (GER) | Napoli (ITA) |  |
| 8 | Liverpool (ENG) | Benfica (POR) |  |

### Real draw (for reference)

| Runner-up | Winner |
|---|---|
| RB Leipzig | Manchester City |
| Club Brugge | Benfica |
| Liverpool | Real Madrid |
| AC Milan | Tottenham Hotspur |
| Eintracht Frankfurt | Napoli |
| Borussia Dortmund | Chelsea |
| Inter Milan | Porto |
| Paris Saint-Germain | Bayern Munich |

## Full matchup probability matrices

`—` = impossible (same group); `0` = blocked by the association rule; `⚑` = same-association tie allowed by the exception.

### original

| Runner-up \ Winner | Napoli (ITA, A) | Porto (POR, B) | Bayern Munich (GER, C) | Tottenham Hotspur (ENG, D) | Chelsea (ENG, E) | Real Madrid (ESP, F) | Manchester City (ENG, G) | Benfica (POR, H) |
|---|---|---|---|---|---|---|---|---|
| Liverpool (ENG, A) | — | 20.80% | 37.12% | 0 | 0 | 21.28% | 0 | 20.80% |
| Club Brugge (BEL, B) | 17.11% | — | 19.46% | 13.88% | 13.90% | 10.98% | 13.88% | 10.79% |
| Inter Milan (ITA, C) | 0 | 14.22% | — | 18.89% | 19.08% | 14.70% | 18.89% | 14.22% |
| Eintracht Frankfurt (GER, D) | 22.22% | 13.75% | 0 | — | 17.95% | 14.20% | 18.14% | 13.75% |
| AC Milan (ITA, E) | 0 | 13.40% | 23.95% | 17.80% | — | 13.65% | 17.80% | 13.40% |
| RB Leipzig (GER, F) | 21.34% | 13.30% | 0 | 17.41% | 17.23% | — | 17.41% | 13.30% |
| Borussia Dortmund (GER, G) | 22.22% | 13.75% | 0 | 18.14% | 17.95% | 14.20% | — | 13.75% |
| Paris Saint-Germain (FRA, H) | 17.11% | 10.79% | 19.46% | 13.88% | 13.90% | 10.98% | 13.88% | — |

### modified

| Runner-up \ Winner | Napoli (ITA, A) | Porto (POR, B) | Bayern Munich (GER, C) | Tottenham Hotspur (ENG, D) | Chelsea (ENG, E) | Real Madrid (ESP, F) | Manchester City (ENG, G) | Benfica (POR, H) |
|---|---|---|---|---|---|---|---|---|
| Liverpool (ENG, A) | — | 16.93% | 12.04% | 12.47% ⚑ | 12.38% ⚑ | 16.80% | 12.47% ⚑ | 16.93% |
| Club Brugge (BEL, B) | 14.40% | — | 17.61% | 13.89% | 14.10% | 13.09% | 13.89% | 13.01% |
| Inter Milan (ITA, C) | 13.98% ⚑ | 13.85% | — | 14.51% | 15.12% | 14.17% | 14.51% | 13.85% |
| Eintracht Frankfurt (GER, D) | 14.72% | 14.23% | 12.03% ⚑ | — | 14.84% | 14.71% | 15.24% | 14.23% |
| AC Milan (ITA, E) | 12.89% ⚑ | 13.37% | 16.92% | 15.01% | — | 13.43% | 15.01% | 13.37% |
| RB Leipzig (GER, F) | 14.89% | 14.38% | 11.75% ⚑ | 14.99% | 14.62% | — | 14.99% | 14.38% |
| Borussia Dortmund (GER, G) | 14.72% | 14.23% | 12.03% ⚑ | 15.24% | 14.84% | 14.71% | — | 14.23% |
| Paris Saint-Germain (FRA, H) | 14.40% | 13.01% | 17.61% | 13.89% | 14.10% | 13.09% | 13.89% | — |
