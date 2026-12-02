# R16 draw comparison — UEFA Champions League 2021/22 Round of 16 (re-drawn after the software error)

> Coefficients are APPROXIMATE 5-year UEFA club coefficients around the time of the draw, included only to rank clubs for the 'big clash' / balance metrics. Replace them with official values if you need precision.

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (exactly 1 same-association tie): winners v runners-up; no same-group ties; exactly 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 4,781 | 6,148 | +1,367 |
| P(draw contains a same-association tie) | 0.00% | 100.00% | +100.00 pp |
| Expected big clashes per draw | 0.511 | 0.566 | +0.054 |
| P(at least one big clash) (MC) | 51.03% | 56.45% | +5.42 pp |
| Expected mean coefficient gap per tie | 43.61 | 43.82 | +0.21 |
| Mean opponent entropy (bits, higher = less predictable) | 2.583 | 2.806 | +0.223 |

Big clubs (top 6 coefficients among the 16 clubs): Atletico Madrid, Manchester City, Liverpool, Real Madrid, Bayern Munich, Juventus.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Inter Milan v Juventus | 15.45% |
| Chelsea v Liverpool | 14.46% |
| Chelsea v Manchester United | 14.46% |
| Chelsea v Manchester City | 14.42% |
| Paris Saint-Germain v Lille | 13.79% |
| Atletico Madrid v Real Madrid | 13.71% |
| Villarreal v Real Madrid | 13.71% |
| **Any same-association tie** | **100.00%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Chelsea v Real Madrid | 31.27% | 11.64% | -19.63 pp |
| Inter Milan v Juventus ⚑ | 0.00% | 15.45% | +15.45 pp |
| Chelsea v Liverpool ⚑ | 0.00% | 14.46% | +14.46 pp |
| Chelsea v Manchester United ⚑ | 0.00% | 14.46% | +14.46 pp |
| Chelsea v Manchester City ⚑ | 0.00% | 14.42% | +14.42 pp |
| Paris Saint-Germain v Lille ⚑ | 0.00% | 13.79% | +13.79 pp |
| Atletico Madrid v Real Madrid ⚑ | 0.00% | 13.71% | +13.71 pp |
| Villarreal v Real Madrid ⚑ | 0.00% | 13.71% | +13.71 pp |
| Chelsea v Lille | 25.19% | 14.60% | -10.59 pp |
| Chelsea v Ajax | 21.77% | 15.21% | -6.56 pp |
| Chelsea v Bayern Munich | 21.77% | 15.21% | -6.56 pp |
| Inter Milan v Liverpool | 18.71% | 14.04% | -4.67 pp |
| Inter Milan v Manchester United | 18.71% | 14.04% | -4.67 pp |
| Atletico Madrid v Juventus | 18.71% | 14.24% | -4.46 pp |
| Villarreal v Juventus | 18.71% | 14.24% | -4.46 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Paris Saint-Germain | 115.4 | 103.2 | -12.2 |
| Chelsea | 94.5 | 102.7 | +8.2 |
| Juventus | 80.2 | 74.4 | -5.8 |
| Liverpool | 68.6 | 72.3 | +3.7 |
| Manchester City | 69.3 | 72.5 | +3.2 |
| Atletico Madrid | 100.4 | 103.1 | +2.8 |
| Lille | 77.8 | 80.1 | +2.3 |
| Bayern Munich | 82.4 | 80.2 | -2.2 |
| Villarreal | 103.2 | 105.3 | +2.2 |
| Inter Milan | 100.4 | 102.5 | +2.1 |
| Ajax | 83.3 | 81.3 | -2.0 |
| Benfica | 103.7 | 101.7 | -2.0 |
| Manchester United | 77.4 | 79.2 | +1.8 |
| Real Madrid | 81.0 | 80.0 | -1.0 |
| Red Bull Salzburg | 116.9 | 116.3 | -0.6 |
| Sporting CP | 109.6 | 109.0 | -0.5 |

## Example draws (first simulated draw of each rule set)

### original

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Chelsea (ENG) | Real Madrid (ESP) |  |
| 2 | Villarreal (ESP) | Lille (FRA) |  |
| 3 | Sporting CP (POR) | Liverpool (ENG) |  |
| 4 | Benfica (POR) | Manchester United (ENG) |  |
| 5 | Atletico Madrid (ESP) | Juventus (ITA) |  |
| 6 | Inter Milan (ITA) | Ajax (NED) |  |
| 7 | Paris Saint-Germain (FRA) | Bayern Munich (GER) |  |
| 8 | Red Bull Salzburg (AUT) | Manchester City (ENG) |  |

### modified

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Chelsea (ENG) | Liverpool (ENG) | same-association tie |
| 2 | Villarreal (ESP) | Juventus (ITA) |  |
| 3 | Sporting CP (POR) | Real Madrid (ESP) |  |
| 4 | Benfica (POR) | Manchester United (ENG) |  |
| 5 | Atletico Madrid (ESP) | Lille (FRA) |  |
| 6 | Inter Milan (ITA) | Ajax (NED) |  |
| 7 | Paris Saint-Germain (FRA) | Bayern Munich (GER) |  |
| 8 | Red Bull Salzburg (AUT) | Manchester City (ENG) |  |

### Real draw (for reference)

| Runner-up | Winner |
|---|---|
| Red Bull Salzburg | Bayern Munich |
| Sporting CP | Manchester City |
| Benfica | Ajax |
| Chelsea | Lille |
| Atletico Madrid | Manchester United |
| Villarreal | Juventus |
| Inter Milan | Liverpool |
| Paris Saint-Germain | Real Madrid |

## Full matchup probability matrices

`—` = impossible (same group); `0` = blocked by the association rule; `⚑` = same-association tie allowed by the exception.

### original

| Runner-up \ Winner | Manchester City (ENG, A) | Liverpool (ENG, B) | Ajax (NED, C) | Real Madrid (ESP, D) | Bayern Munich (GER, E) | Manchester United (ENG, F) | Lille (FRA, G) | Juventus (ITA, H) |
|---|---|---|---|---|---|---|---|---|
| Paris Saint-Germain (FRA, A) | — | 17.86% | 13.53% | 19.36% | 13.53% | 17.86% | 0 | 17.86% |
| Atletico Madrid (ESP, B) | 18.44% | — | 13.98% | 0 | 13.98% | 18.71% | 16.18% | 18.71% |
| Sporting CP (POR, C) | 14.75% | 14.82% | — | 16.37% | 11.28% | 14.82% | 13.13% | 14.82% |
| Inter Milan (ITA, D) | 18.44% | 18.71% | 13.98% | — | 13.98% | 18.71% | 16.18% | 0 |
| Benfica (POR, E) | 14.75% | 14.82% | 11.28% | 16.37% | — | 14.82% | 13.13% | 14.82% |
| Villarreal (ESP, F) | 18.44% | 18.71% | 13.98% | 0 | 13.98% | — | 16.18% | 18.71% |
| Red Bull Salzburg (AUT, G) | 15.17% | 15.08% | 11.48% | 16.62% | 11.48% | 15.08% | — | 15.08% |
| Chelsea (ENG, H) | 0 | 0 | 21.77% | 31.27% | 21.77% | 0 | 25.19% | — |

### modified

| Runner-up \ Winner | Manchester City (ENG, A) | Liverpool (ENG, B) | Ajax (NED, C) | Real Madrid (ESP, D) | Bayern Munich (GER, E) | Manchester United (ENG, F) | Lille (FRA, G) | Juventus (ITA, H) |
|---|---|---|---|---|---|---|---|---|
| Paris Saint-Germain (FRA, A) | — | 14.41% | 14.11% | 15.11% | 14.11% | 14.41% | 13.79% ⚑ | 14.06% |
| Atletico Madrid (ESP, B) | 14.28% | — | 14.32% | 13.71% ⚑ | 14.32% | 14.63% | 14.49% | 14.24% |
| Sporting CP (POR, C) | 14.29% | 14.16% | — | 15.23% | 13.99% | 14.16% | 14.17% | 14.00% |
| Inter Milan (ITA, D) | 13.99% | 14.04% | 14.10% | — | 14.10% | 14.04% | 14.29% | 15.45% ⚑ |
| Benfica (POR, E) | 14.29% | 14.16% | 13.99% | 15.23% | — | 14.16% | 14.17% | 14.00% |
| Villarreal (ESP, F) | 14.28% | 14.63% | 14.32% | 13.71% ⚑ | 14.32% | — | 14.49% | 14.24% |
| Red Bull Salzburg (AUT, G) | 14.45% | 14.14% | 13.95% | 15.38% | 13.95% | 14.14% | — | 13.99% |
| Chelsea (ENG, H) | 14.42% ⚑ | 14.46% ⚑ | 15.21% | 11.64% | 15.21% | 14.46% ⚑ | 14.60% | — |
