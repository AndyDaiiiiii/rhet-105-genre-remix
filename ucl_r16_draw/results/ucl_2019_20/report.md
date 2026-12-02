# R16 draw comparison — UEFA Champions League 2019/20 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (at most 1 same-association tie): winners v runners-up; no same-group ties; at most 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 2,002 | 6,304 | +4,302 |
| P(draw contains a same-association tie) | 0.00% | 84.82% | +84.82 pp |
| Expected big clashes per draw | 1.019 | 1.007 | -0.012 |
| P(at least one big clash) (MC) | 82.03% | 79.69% | -2.34 pp |
| Expected mean coefficient gap per tie | 40.97 | 41.00 | +0.02 |
| Mean opponent entropy (bits, higher = less predictable) | 2.413 | 2.727 | +0.314 |

Big clubs (top 6 coefficients among the 16 clubs): Real Madrid, Atletico Madrid, Bayern Munich, Manchester City, Juventus, Barcelona.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Atletico Madrid v Valencia | 6.85% |
| Atletico Madrid v Barcelona | 6.81% |
| Chelsea v Manchester City | 6.76% |
| Chelsea v Liverpool | 6.76% |
| Real Madrid v Valencia | 6.74% |
| Real Madrid v Barcelona | 6.71% |
| Tottenham Hotspur v Liverpool | 6.64% |
| Tottenham Hotspur v Manchester City | 6.64% |
| Atalanta v Juventus | 6.29% |
| Napoli v Juventus | 6.29% |
| Borussia Dortmund v Bayern Munich | 6.26% |
| Borussia Dortmund v RB Leipzig | 6.22% |
| Lyon v Paris Saint-Germain | 5.85% |
| **Any same-association tie** | **84.82%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Atletico Madrid v Valencia ⚑ | 0.00% | 6.85% | +6.85 pp |
| Atletico Madrid v Barcelona ⚑ | 0.00% | 6.81% | +6.81 pp |
| Chelsea v Manchester City ⚑ | 0.00% | 6.76% | +6.76 pp |
| Chelsea v Liverpool ⚑ | 0.00% | 6.76% | +6.76 pp |
| Real Madrid v Valencia ⚑ | 0.00% | 6.74% | +6.74 pp |
| Real Madrid v Barcelona ⚑ | 0.00% | 6.71% | +6.71 pp |
| Tottenham Hotspur v Manchester City ⚑ | 0.00% | 6.64% | +6.64 pp |
| Tottenham Hotspur v Liverpool ⚑ | 0.00% | 6.64% | +6.64 pp |
| Atalanta v Juventus ⚑ | 0.00% | 6.29% | +6.29 pp |
| Napoli v Juventus ⚑ | 0.00% | 6.29% | +6.29 pp |
| Borussia Dortmund v Bayern Munich ⚑ | 0.00% | 6.26% | +6.26 pp |
| Borussia Dortmund v RB Leipzig ⚑ | 0.00% | 6.22% | +6.22 pp |
| Lyon v Paris Saint-Germain ⚑ | 0.00% | 5.85% | +5.85 pp |
| Chelsea v Barcelona | 23.28% | 18.69% | -4.59 pp |
| Atletico Madrid v Manchester City | 22.40% | 18.17% | -4.22 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Valencia | 64.6 | 74.0 | +9.4 |
| Barcelona | 66.6 | 75.2 | +8.6 |
| Juventus | 93.9 | 87.5 | -6.4 |
| Manchester City | 102.2 | 98.6 | -3.6 |
| Liverpool | 90.1 | 87.4 | -2.6 |
| Chelsea | 111.8 | 109.3 | -2.5 |
| Paris Saint-Germain | 81.9 | 79.8 | -2.1 |
| Bayern Munich | 90.1 | 88.3 | -1.8 |
| Atalanta | 96.5 | 98.3 | +1.8 |
| Napoli | 99.1 | 100.6 | +1.6 |
| RB Leipzig | 92.5 | 91.1 | -1.4 |
| Real Madrid | 101.8 | 101.3 | -0.5 |
| Borussia Dortmund | 96.6 | 96.3 | -0.4 |
| Tottenham Hotspur | 97.5 | 97.2 | -0.2 |
| Atletico Madrid | 97.2 | 97.4 | +0.2 |
| Lyon | 107.6 | 107.7 | +0.1 |

## Example draws (first simulated draw of each rule set)

### original

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Chelsea (ENG) | Bayern Munich (GER) |  |
| 2 | Borussia Dortmund (GER) | Valencia (ESP) |  |
| 3 | Atalanta (ITA) | Liverpool (ENG) |  |
| 4 | Napoli (ITA) | Barcelona (ESP) |  |
| 5 | Tottenham Hotspur (ENG) | RB Leipzig (GER) |  |
| 6 | Lyon (FRA) | Juventus (ITA) |  |
| 7 | Atletico Madrid (ESP) | Paris Saint-Germain (FRA) |  |
| 8 | Real Madrid (ESP) | Manchester City (ENG) |  |

### modified

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Chelsea (ENG) | Bayern Munich (GER) |  |
| 2 | Borussia Dortmund (GER) | RB Leipzig (GER) | same-association tie |
| 3 | Atalanta (ITA) | Liverpool (ENG) |  |
| 4 | Napoli (ITA) | Barcelona (ESP) |  |
| 5 | Tottenham Hotspur (ENG) | Valencia (ESP) |  |
| 6 | Lyon (FRA) | Juventus (ITA) |  |
| 7 | Atletico Madrid (ESP) | Paris Saint-Germain (FRA) |  |
| 8 | Real Madrid (ESP) | Manchester City (ENG) |  |

### Real draw (for reference)

| Runner-up | Winner |
|---|---|
| Borussia Dortmund | Paris Saint-Germain |
| Real Madrid | Manchester City |
| Atalanta | Valencia |
| Atletico Madrid | Liverpool |
| Chelsea | Bayern Munich |
| Lyon | Juventus |
| Tottenham Hotspur | RB Leipzig |
| Napoli | Barcelona |

## Full matchup probability matrices

`—` = impossible (same group); `0` = blocked by the association rule; `⚑` = same-association tie allowed by the exception.

### original

| Runner-up \ Winner | Paris Saint-Germain (FRA, A) | Bayern Munich (GER, B) | Manchester City (ENG, C) | Juventus (ITA, D) | Liverpool (ENG, E) | Barcelona (ESP, F) | RB Leipzig (GER, G) | Valencia (ESP, H) |
|---|---|---|---|---|---|---|---|---|
| Real Madrid (ESP, A) | — | 18.08% | 21.58% | 21.15% | 21.58% | 0 | 17.61% | 0 |
| Tottenham Hotspur (ENG, B) | 17.33% | — | 0 | 20.72% | 0 | 22.00% | 17.34% | 22.61% |
| Atalanta (ITA, C) | 14.54% | 15.03% | — | 0 | 18.44% | 18.55% | 14.50% | 18.94% |
| Atletico Madrid (ESP, D) | 18.43% | 18.69% | 22.40% | — | 22.40% | 0 | 18.08% | 0 |
| Napoli (ITA, E) | 14.54% | 15.03% | 18.44% | 0 | — | 18.55% | 14.50% | 18.94% |
| Borussia Dortmund (GER, F) | 16.99% | 0 | 20.62% | 20.01% | 20.62% | — | 0 | 21.77% |
| Lyon (FRA, G) | 0 | 14.26% | 16.97% | 16.46% | 16.97% | 17.61% | — | 17.74% |
| Chelsea (ENG, H) | 18.18% | 18.90% | 0 | 21.67% | 0 | 23.28% | 17.98% | — |

### modified

| Runner-up \ Winner | Paris Saint-Germain (FRA, A) | Bayern Munich (GER, B) | Manchester City (ENG, C) | Juventus (ITA, D) | Liverpool (ENG, E) | Barcelona (ESP, F) | RB Leipzig (GER, G) | Valencia (ESP, H) |
|---|---|---|---|---|---|---|---|---|
| Real Madrid (ESP, A) | — | 16.38% | 17.85% | 18.17% | 17.85% | 6.71% ⚑ | 16.28% | 6.74% ⚑ |
| Tottenham Hotspur (ENG, B) | 16.09% | — | 6.64% ⚑ | 17.97% | 6.64% ⚑ | 18.03% | 16.22% | 18.41% |
| Atalanta (ITA, C) | 14.36% | 14.72% | — | 6.29% ⚑ | 16.99% | 16.67% | 14.30% | 16.67% |
| Atletico Madrid (ESP, D) | 16.90% | 16.61% | 18.17% | — | 18.17% | 6.81% ⚑ | 16.48% | 6.85% ⚑ |
| Napoli (ITA, E) | 14.36% | 14.72% | 16.99% | 6.29% ⚑ | — | 16.67% | 14.30% | 16.67% |
| Borussia Dortmund (GER, F) | 16.08% | 6.26% ⚑ | 17.75% | 17.50% | 17.75% | — | 6.22% ⚑ | 18.45% |
| Lyon (FRA, G) | 5.85% ⚑ | 14.31% | 15.84% | 15.54% | 15.84% | 16.43% | — | 16.20% |
| Chelsea (ENG, H) | 16.36% | 16.99% | 6.76% ⚑ | 18.25% | 6.76% ⚑ | 18.69% | 16.20% | — |
