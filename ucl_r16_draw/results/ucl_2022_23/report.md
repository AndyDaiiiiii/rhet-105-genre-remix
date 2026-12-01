# R16 draw comparison — UEFA Champions League 2022/23 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (at most 1 same-association tie): winners v runners-up; no same-group ties; at most 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 3,876 | 9,818 | +5,942 |
| P(draw contains a same-association tie) | 0.00% | 72.16% | +72.16 pp |
| Expected big clashes per draw | 1.166 | 1.134 | -0.033 |
| P(at least one big clash) (MC) | 86.49% | 83.76% | -2.73 pp |
| Expected mean coefficient gap per tie | 36.73 | 37.01 | +0.28 |
| Mean opponent entropy (bits, higher = less predictable) | 2.539 | 2.781 | +0.242 |

Big clubs (top 6 coefficients among the 16 clubs): Liverpool, Paris Saint-Germain, Bayern Munich, Chelsea, Real Madrid, Manchester City.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Liverpool v Tottenham Hotspur | 9.28% |
| Liverpool v Manchester City | 9.28% |
| Liverpool v Chelsea | 9.26% |
| Eintracht Frankfurt v Bayern Munich | 8.99% |
| Borussia Dortmund v Bayern Munich | 8.99% |
| Inter Milan v Napoli | 8.94% |
| RB Leipzig v Bayern Munich | 8.82% |
| AC Milan v Napoli | 8.60% |
| **Any same-association tie** | **72.16%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Liverpool v Bayern Munich | 37.12% | 18.79% | -18.33 pp |
| Liverpool v Tottenham Hotspur ⚑ | 0.00% | 9.28% | +9.28 pp |
| Liverpool v Manchester City ⚑ | 0.00% | 9.28% | +9.28 pp |
| Liverpool v Chelsea ⚑ | 0.00% | 9.26% | +9.26 pp |
| Eintracht Frankfurt v Bayern Munich ⚑ | 0.00% | 8.99% | +8.99 pp |
| Borussia Dortmund v Bayern Munich ⚑ | 0.00% | 8.99% | +8.99 pp |
| Inter Milan v Napoli ⚑ | 0.00% | 8.94% | +8.94 pp |
| RB Leipzig v Bayern Munich ⚑ | 0.00% | 8.82% | +8.82 pp |
| AC Milan v Napoli ⚑ | 0.00% | 8.60% | +8.60 pp |
| AC Milan v Bayern Munich | 23.95% | 18.66% | -5.29 pp |
| Eintracht Frankfurt v Napoli | 22.22% | 17.11% | -5.11 pp |
| Borussia Dortmund v Napoli | 22.22% | 17.11% | -5.11 pp |
| RB Leipzig v Napoli | 21.34% | 17.00% | -4.34 pp |
| Liverpool v Real Madrid | 21.28% | 17.83% | -3.45 pp |
| Liverpool v Porto | 20.80% | 17.78% | -3.02 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Bayern Munich | 90.8 | 81.4 | -9.4 |
| Manchester City | 67.7 | 74.3 | +6.6 |
| Tottenham Hotspur | 70.8 | 77.0 | +6.2 |
| Chelsea | 74.8 | 80.6 | +5.8 |
| AC Milan | 107.2 | 102.6 | -4.6 |
| Borussia Dortmund | 90.5 | 94.9 | +4.4 |
| Napoli | 76.7 | 72.8 | -3.9 |
| Inter Milan | 102.4 | 99.0 | -3.4 |
| RB Leipzig | 93.9 | 97.2 | +3.3 |
| Eintracht Frankfurt | 99.8 | 103.0 | +3.2 |
| Liverpool | 106.5 | 104.3 | -2.2 |
| Benfica | 78.2 | 76.1 | -2.2 |
| Real Madrid | 81.3 | 79.4 | -1.9 |
| Porto | 84.7 | 83.4 | -1.3 |
| Club Brugge | 106.8 | 106.3 | -0.5 |
| Paris Saint-Germain | 108.9 | 108.7 | -0.2 |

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
| 5 | Club Brugge (BEL) | Benfica (POR) |  |
| 6 | Eintracht Frankfurt (GER) | Chelsea (ENG) |  |
| 7 | Liverpool (ENG) | Bayern Munich (GER) |  |
| 8 | Borussia Dortmund (GER) | Napoli (ITA) |  |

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
| Liverpool (ENG, A) | — | 17.78% | 18.79% | 9.28% ⚑ | 9.26% ⚑ | 17.83% | 9.28% ⚑ | 17.78% |
| Club Brugge (BEL, B) | 15.62% | — | 17.88% | 13.87% | 14.01% | 12.46% | 13.87% | 12.30% |
| Inter Milan (ITA, C) | 8.94% ⚑ | 14.23% | — | 15.89% | 16.23% | 14.59% | 15.89% | 14.23% |
| Eintracht Frankfurt (GER, D) | 17.11% | 14.05% | 8.99% ⚑ | — | 15.59% | 14.44% | 15.76% | 14.05% |
| AC Milan (ITA, E) | 8.60% ⚑ | 13.62% | 18.66% | 15.85% | — | 13.79% | 15.85% | 13.62% |
| RB Leipzig (GER, F) | 17.00% | 13.97% | 8.82% ⚑ | 15.47% | 15.30% | — | 15.47% | 13.97% |
| Borussia Dortmund (GER, G) | 17.11% | 14.05% | 8.99% ⚑ | 15.76% | 15.59% | 14.44% | — | 14.05% |
| Paris Saint-Germain (FRA, H) | 15.62% | 12.30% | 17.88% | 13.87% | 14.01% | 12.46% | 13.87% | — |
