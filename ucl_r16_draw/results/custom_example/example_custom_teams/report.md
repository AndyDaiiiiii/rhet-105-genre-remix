# R16 draw comparison — example_custom_teams

Simulations per rule set: **100,000** (seed 2024). Probabilities below are **exact** (computed over every state of the draw procedure); Monte Carlo is used for per-draw distributions and as a check.

- **original**: Original old rules: winners v runners-up; no same-group ties; no same-association ties
- **modified**: Modified rules (at most 1 same-association tie): winners v runners-up; no same-group ties; at most 1 same-association tie(s) allowed

## Headline impact

| Metric | original | modified | Change |
|---|---|---|---|
| Legal brackets (distinct possible draws) | 2,616 | 7,668 | +5,052 |
| P(draw contains a same-association tie) | 0.00% | 80.87% | +80.87 pp |
| Expected big clashes per draw | 0.757 | 0.817 | +0.059 |
| P(at least one big clash) (MC) | 66.55% | 68.81% | +2.25 pp |
| Expected mean coefficient gap per tie | 35.37 | 35.07 | -0.30 |
| Mean opponent entropy (bits, higher = less predictable) | 2.465 | 2.753 | +0.288 |

Big clubs (top 6 coefficients among the 16 clubs): Club A2, Club B2, Club A1, Club B1, Club C1, Club D1.

## How often does the same-league tie happen?

| Same-association tie | Probability (modified rules) |
|---|---|
| Club A2 v Club B1 | 7.88% |
| Club B2 v Club A1 | 7.88% |
| Club A2 v Club G1 | 7.72% |
| Club E2 v Club A1 | 7.69% |
| Club B2 v Club F1 | 7.65% |
| Club H2 v Club B1 | 7.59% |
| Club E2 v Club F1 | 7.48% |
| Club H2 v Club G1 | 7.45% |
| Club G2 v Club E1 | 6.60% |
| Club C2 v Club D1 | 6.46% |
| Club D2 v Club C1 | 6.46% |
| **Any same-association tie** | **80.87%** |

## Biggest probability shifts (modified − original)

| Tie | Original | Modified | Δ |
|---|---|---|---|
| Club A2 v Club B1 ⚑ | 0.00% | 7.88% | +7.88 pp |
| Club B2 v Club A1 ⚑ | 0.00% | 7.88% | +7.88 pp |
| Club A2 v Club G1 ⚑ | 0.00% | 7.72% | +7.72 pp |
| Club E2 v Club A1 ⚑ | 0.00% | 7.69% | +7.69 pp |
| Club B2 v Club F1 ⚑ | 0.00% | 7.65% | +7.65 pp |
| Club H2 v Club B1 ⚑ | 0.00% | 7.59% | +7.59 pp |
| Club E2 v Club F1 ⚑ | 0.00% | 7.48% | +7.48 pp |
| Club H2 v Club G1 ⚑ | 0.00% | 7.45% | +7.45 pp |
| Club G2 v Club E1 ⚑ | 0.00% | 6.60% | +6.60 pp |
| Club C2 v Club D1 ⚑ | 0.00% | 6.46% | +6.46 pp |
| Club D2 v Club C1 ⚑ | 0.00% | 6.46% | +6.46 pp |
| Club B2 v Club G1 | 25.08% | 18.72% | -6.36 pp |
| Club E2 v Club B1 | 25.03% | 18.70% | -6.33 pp |
| Club A2 v Club F1 | 24.66% | 18.51% | -6.15 pp |
| Club H2 v Club A1 | 24.61% | 18.52% | -6.09 pp |

## Expected opponent strength per club (avg coefficient of opponent)

| Club | Original | Modified | Δ |
|---|---|---|---|
| Club A1 | 47.5 | 51.8 | +4.2 |
| Club B2 | 75.5 | 78.9 | +3.4 |
| Club E1 | 66.5 | 63.6 | -2.9 |
| Club G2 | 92.5 | 90.5 | -2.0 |
| Club H2 | 92.9 | 91.3 | -1.6 |
| Club G1 | 66.3 | 64.9 | -1.4 |
| Club E2 | 83.4 | 84.7 | +1.3 |
| Club F1 | 59.8 | 61.0 | +1.2 |
| Club A2 | 78.0 | 79.1 | +1.1 |
| Club F2 | 89.4 | 88.4 | -1.0 |
| Club H1 | 67.2 | 66.1 | -1.0 |
| Club C2 | 84.1 | 83.2 | -0.9 |
| Club B1 | 54.9 | 55.8 | +0.9 |
| Club C1 | 58.9 | 58.1 | -0.8 |
| Club D2 | 84.1 | 83.9 | -0.2 |
| Club D1 | 58.9 | 58.7 | -0.2 |

## Example draws (first simulated draw of each rule set)

### original

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Club H2 (ESP) | Club C1 (GER) |  |
| 2 | Club F2 (NED) | Club G1 (ESP) |  |
| 3 | Club C2 (ITA) | Club B1 (ESP) |  |
| 4 | Club E2 (ENG) | Club H1 (POR) |  |
| 5 | Club B2 (ENG) | Club E1 (FRA) |  |
| 6 | Club D2 (GER) | Club F1 (ENG) |  |
| 7 | Club A2 (ESP) | Club D1 (ITA) |  |
| 8 | Club G2 (FRA) | Club A1 (ENG) |  |

### modified

| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |
|---|---|---|---|
| 1 | Club H2 (ESP) | Club B1 (ESP) | same-association tie |
| 2 | Club F2 (NED) | Club G1 (ESP) |  |
| 3 | Club C2 (ITA) | Club E1 (FRA) |  |
| 4 | Club E2 (ENG) | Club H1 (POR) |  |
| 5 | Club D2 (GER) | Club A1 (ENG) |  |
| 6 | Club G2 (FRA) | Club F1 (ENG) |  |
| 7 | Club B2 (ENG) | Club D1 (ITA) |  |
| 8 | Club A2 (ESP) | Club C1 (GER) |  |

## Full matchup probability matrices

`—` = impossible (same group); `0` = blocked by the association rule; `⚑` = same-association tie allowed by the exception.

### original

| Runner-up \ Winner | Club A1 (ENG, A) | Club B1 (ESP, B) | Club C1 (GER, C) | Club D1 (ITA, D) | Club E1 (FRA, E) | Club F1 (ENG, F) | Club G1 (ESP, G) | Club H1 (POR, H) |
|---|---|---|---|---|---|---|---|---|
| Club A2 (ESP, A) | — | 0 | 18.98% | 18.98% | 19.90% | 24.66% | 0 | 17.48% |
| Club B2 (ENG, B) | 0 | — | 18.89% | 18.89% | 20.03% | 0 | 25.08% | 17.11% |
| Club C2 (ITA, C) | 18.92% | 18.84% | — | 0 | 14.40% | 17.49% | 17.82% | 12.54% |
| Club D2 (GER, D) | 18.92% | 18.84% | 0 | — | 14.40% | 17.49% | 17.82% | 12.54% |
| Club E2 (ENG, E) | 0 | 25.03% | 17.83% | 17.83% | — | 0 | 23.17% | 16.13% |
| Club F2 (NED, F) | 17.69% | 17.19% | 12.43% | 12.43% | 13.01% | — | 16.11% | 11.14% |
| Club G2 (FRA, G) | 19.86% | 20.09% | 14.38% | 14.38% | 0 | 18.24% | — | 13.06% |
| Club H2 (ESP, H) | 24.61% | 0 | 17.49% | 17.49% | 18.27% | 22.13% | 0 | — |

### modified

| Runner-up \ Winner | Club A1 (ENG, A) | Club B1 (ESP, B) | Club C1 (GER, C) | Club D1 (ITA, D) | Club E1 (FRA, E) | Club F1 (ENG, F) | Club G1 (ESP, G) | Club H1 (POR, H) |
|---|---|---|---|---|---|---|---|---|
| Club A2 (ESP, A) | — | 7.88% ⚑ | 16.48% | 16.48% | 16.88% | 18.51% | 7.72% ⚑ | 16.05% |
| Club B2 (ENG, B) | 7.88% ⚑ | — | 16.47% | 16.47% | 17.16% | 7.65% ⚑ | 18.72% | 15.63% |
| Club C2 (ITA, C) | 16.46% | 16.48% | — | 6.46% ⚑ | 14.58% | 16.19% | 16.42% | 13.41% |
| Club D2 (GER, D) | 16.46% | 16.48% | 6.46% ⚑ | — | 14.58% | 16.19% | 16.42% | 13.41% |
| Club E2 (ENG, E) | 7.69% ⚑ | 18.70% | 16.43% | 16.43% | — | 7.48% ⚑ | 17.96% | 15.32% |
| Club F2 (NED, F) | 16.14% | 15.66% | 13.37% | 13.37% | 13.74% | — | 15.32% | 12.42% |
| Club G2 (FRA, G) | 16.86% | 17.21% | 14.58% | 14.58% | 6.60% ⚑ | 16.42% | — | 13.76% |
| Club H2 (ESP, H) | 18.52% | 7.59% ⚑ | 16.21% | 16.21% | 16.46% | 17.56% | 7.45% ⚑ | — |
