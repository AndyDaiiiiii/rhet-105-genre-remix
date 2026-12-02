# R16 draw comparison — UEFA Champions League 2019/20 Round of 16

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (exactly 1 same-association tie): winners v runners-up; no same-group ties; exactly 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 2,002 | 4,302 | +2,300 |
| P(draw contains a same-association tie) | 0.00% | 100.00% | +100.00 pp |
| Expected big clashes per draw | 1.019 | 1.005 | -0.014 |
| P(at least one big clash) (MC) | 82.03% | 79.31% | -2.72 pp |
| Expected mean coefficient gap per tie | 40.97 | 41.01 | +0.04 |
| Mean opponent entropy (bits, higher = less predictable) | 2.413 | 2.751 | +0.338 |

Big clubs (top 6 coefficients among the 16 clubs): Real Madrid, Atletico Madrid, Bayern Munich, Manchester City, Juventus, Barcelona.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Atletico Madrid v Valencia | 8.05% |
| Atletico Madrid v Barcelona | 8.01% |
| Chelsea v Manchester City | 7.91% |
| Chelsea v Liverpool | 7.91% |
| Real Madrid v Valencia | 7.90% |
| Real Madrid v Barcelona | 7.88% |
| Tottenham Hotspur v Manchester City | 7.76% |
| Tottenham Hotspur v Liverpool | 7.76% |
| Napoli v Juventus | 7.46% |
| Atalanta v Juventus | 7.46% |
| Borussia Dortmund v Bayern Munich | 7.44% |
| Borussia Dortmund v RB Leipzig | 7.35% |
| Lyon v Paris Saint-Germain | 7.11% |
| **Any same-association tie** | **100.00%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Atletico Madrid v Valencia ⚑ | 0.00% | 8.05% | +8.05 pp |
| Atletico Madrid v Barcelona ⚑ | 0.00% | 8.01% | +8.01 pp |
| Chelsea v Manchester City ⚑ | 0.00% | 7.91% | +7.91 pp |
| Chelsea v Liverpool ⚑ | 0.00% | 7.91% | +7.91 pp |
| Real Madrid v Valencia ⚑ | 0.00% | 7.90% | +7.90 pp |
| Real Madrid v Barcelona ⚑ | 0.00% | 7.88% | +7.88 pp |
| Tottenham Hotspur v Manchester City ⚑ | 0.00% | 7.76% | +7.76 pp |
| Tottenham Hotspur v Liverpool ⚑ | 0.00% | 7.76% | +7.76 pp |
| Atalanta v Juventus ⚑ | 0.00% | 7.46% | +7.46 pp |
| Napoli v Juventus ⚑ | 0.00% | 7.46% | +7.46 pp |
| Borussia Dortmund v Bayern Munich ⚑ | 0.00% | 7.44% | +7.44 pp |
| Borussia Dortmund v RB Leipzig ⚑ | 0.00% | 7.35% | +7.35 pp |
| Lyon v Paris Saint-Germain ⚑ | 0.00% | 7.11% | +7.11 pp |
| Chelsea v Barcelona | 23.28% | 17.97% | -5.30 pp |
| Atletico Madrid v Manchester City | 22.40% | 17.41% | -4.99 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Valencia | 64.6 | 75.7 | +11.0 |
| Barcelona | 66.6 | 76.8 | +10.2 |
| Juventus | 93.9 | 86.4 | -7.5 |
| Manchester City | 102.2 | 98.0 | -4.3 |
| Liverpool | 90.1 | 86.8 | -3.3 |
| Chelsea | 111.8 | 108.9 | -2.9 |
| Paris Saint-Germain | 81.9 | 79.5 | -2.4 |
| Bayern Munich | 90.1 | 88.0 | -2.1 |
| Atalanta | 96.5 | 98.6 | +2.1 |
| Napoli | 99.1 | 101.0 | +1.9 |
| RB Leipzig | 92.5 | 91.0 | -1.6 |
| Real Madrid | 101.8 | 101.2 | -0.6 |
| Borussia Dortmund | 96.6 | 96.1 | -0.5 |
| Tottenham Hotspur | 97.5 | 97.1 | -0.4 |
| Atletico Madrid | 97.2 | 97.4 | +0.2 |
| Lyon | 107.6 | 107.7 | +0.2 |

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
| Real Madrid (ESP, A) | — | 16.08% | 17.14% | 17.75% | 17.14% | 7.88% ⚑ | 16.10% | 7.90% ⚑ |
| Tottenham Hotspur (ENG, B) | 15.85% | — | 7.76% ⚑ | 17.48% | 7.76% ⚑ | 17.30% | 16.10% | 17.76% |
| Atalanta (ITA, C) | 14.23% | 14.61% | — | 7.46% ⚑ | 16.97% | 16.30% | 14.21% | 16.23% |
| Atletico Madrid (ESP, D) | 16.71% | 16.20% | 17.41% | — | 17.41% | 8.01% ⚑ | 16.19% | 8.05% ⚑ |
| Napoli (ITA, E) | 14.23% | 14.61% | 16.97% | 7.46% ⚑ | — | 16.30% | 14.21% | 16.23% |
| Borussia Dortmund (GER, F) | 15.89% | 7.44% ⚑ | 17.20% | 16.94% | 17.20% | — | 7.35% ⚑ | 17.96% |
| Lyon (FRA, G) | 7.11% ⚑ | 14.31% | 15.60% | 15.27% | 15.60% | 16.23% | — | 15.88% |
| Chelsea (ENG, H) | 15.98% | 16.74% | 7.91% ⚑ | 17.65% | 7.91% ⚑ | 17.97% | 15.85% | — |
