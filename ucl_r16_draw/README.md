# UCL Round of 16 draw simulator: old rules vs a "one domestic tie" exception

This project simulates the **UEFA Champions League Round of 16 draw as it worked
before the 2024/25 league-phase ("Swiss model") reform**. It compares it with a
modified version where **exactly one tie in the whole R16 may break the
same-association rule**.

---

## Web app: genre remix of the position essay

`app/index.html` is a self-contained website (no build step) that remixes the
position essay *How Fair Is the Champions League Draw? Rethinking the
Association Restriction* for younger fans. It argues the essay's position:
keep the winner v runner-up and same-group rules, and relax the same-country
rule to allow at most one same-country game, only when a fairness check says
the old rule is too lopsided.

Sections:
* **Hero.** The claim, plus PSG's 2017/18 opponents as live bars (Chelsea 29.4% v Porto 10.5%, matching Boczoń and Wilson), switchable to the modified rule.
* **Three rules, keep two.** Which restrictions stay and which gets rethought.
* **The fix.** Set a 2× line in advance, let the computer check, then draw the balls as normal.
* **The check, season by season.** Each season's worst opponent gap under both rules, and the verdict.
* **See the odds yourself.** The transparency tool: an odds grid, a club picker and a live draw.
* **Research, objections, conclusion, Works Cited and an "About this remix" note.**

### The 2× fairness check

For each club, the *opponent gap* is its most likely allowed opponent's
probability divided by its least likely one. The check switches to the relaxed
rule only if some club's gap is at least 2× under the old rule **and** the
relaxed rule lowers the worst gap. The CLI prints this verdict for every season
(`fairness_check` in `r16draw/analysis.py`).

| Season | Worst gap, old rule | Worst gap, relaxed rule | Verdict |
|---|---|---|---|
| 2017/18 | 2.86× (Barcelona) | 2.10× | switch |
| 2018/19 | 1.78× | 2.45× | keep |
| 2019/20 | 1.33× | 2.97× | keep |
| 2020/21 | 1.94× | 2.47× | keep |
| 2021/22 | 1.93× | 2.10× | keep |
| 2022/23 | 1.94× | 2.17× | keep |
| 2023/24 | 1.51× | 1.00× | keep |

In 5 of 7 seasons, relaxing the rule anyway would have *raised* the worst gap,
because newly allowed same-country games tend to get small probabilities.

---

## 1. The old Round of 16 draw rules (2003/04 – 2023/24)

From 2003/04, when the second group stage was scrapped, until 2023/24, the R16
was drawn in December, right after the group stage of 8 groups of 4.
Three rules decided who could meet whom:

| Rule | What it said | Why it existed |
|---|---|---|
| **Seeding rule (winners v runners-up)** | The 8 group winners were seeded and the 8 runners-up unseeded. Every tie was **group winner v group runner-up**. Two winners never met, and neither did two runners-up. | It rewarded winning the group: you faced a weaker team on paper. |
| **Home-advantage rule** | The group winner played the **second leg at home**. | This was the second reward for winning the group. |
| **Group rule** | Clubs from the **same group could not meet**. | They had just played each other twice. |
| **Association (country) rule** | Clubs from the **same national association could not meet** (e.g. no Premier League v Premier League tie). | It protected the "European" character of early knockout ties and kept domestic derbies for later. |

These protections applied **only to the R16**. From the quarter-finals on, the
draw was open, so any two clubs could meet. UEFA could also ban
politically sensitive pairings (e.g. Russia v Ukraine), mostly in earlier stages.

### How the draw procedure actually ran

1. A **runner-up** ball was drawn at random.
2. UEFA's computer showed which **group winners** that runner-up could still
   face. A winner was shown only if the tie was legal **and** the rest of the
   draw could still be completed legally (a "look-ahead" that avoids dead ends).
3. One of those winners was drawn at random.
4. Steps 1–3 repeated until all 8 ties were set.

Because of this sequential draw with look-ahead, **all legal brackets are not
equally likely**, and some matchups are more probable than others. This
simulator copies that procedure exactly instead of picking a legal bracket
uniformly at random. The look-ahead was not just theory. The December 2021 R16
draw was **re-run** after a software error showed Manchester United as a
possible opponent for Villarreal, a club from their own group.

From 2024/25 the group stage became a 36-team league phase, and the knockout
bracket is now largely fixed by league position. The old country protection
no longer exists in the R16.

---

## 2. The modified rule studied here

> Relax the association rule so that **one single R16 tie** may involve two
> clubs from the same association. Every other tie must still follow the old
> rule. The group rule and the winners-v-runners-up rule are never relaxed.

The computer's look-ahead takes the exception into account. Once one domestic
tie has been drawn, no other domestic tie can be drawn. Before that, a domestic
tie is only allowed if the remaining draw can still be completed under the
rules.

Two readings are supported:

* **`at_most`** (default): up to one domestic tie is *allowed*. It only happens
  if the balls fall that way.
* **`exactly`**: the draw is *forced* to contain exactly one domestic tie. This
  is a "guaranteed derby" scenario.

---

## 3. How to switch the toggle on/off

The toggle is `max_same_association_matches` in `r16draw/rules.py`:

```python
from r16draw import DrawRules
DrawRules(max_same_association_matches=0)                            # OFF: original rules
DrawRules(max_same_association_matches=1)                            # ON: at most 1 domestic tie
DrawRules(max_same_association_matches=1, exception_mode="exactly")  # ON: exactly 1
```

From the command line:

```bash
python run_simulation.py                              # original vs modified (at most 1), both seasons
```

```bash
python run_simulation.py --only original              # toggle OFF only
```

```bash
python run_simulation.py --only modified              # toggle ON only
```

```bash
python run_simulation.py --exception-mode exactly     # force exactly one domestic tie
```

```bash
python run_simulation.py --exception-limit 2          # generalise: allow up to 2
```

```bash
python run_simulation.py --sims 200000 --seed 7 --big-top-n 8 --out my_results
```

`--exception-limit 0` makes the "modified" run identical to the original. A test
checks this.

---

## 4. Swapping team lists

Team names are **never hardcoded**. Each season is a data file in `data/`:

* `data/ucl_2017_18.json` … `data/ucl_2023_24.json`: the last seven seasons under the old format (2023/24 was the final one)
* `data/example_custom_teams.csv`: a made-up field showing the CSV format

To add your own, copy one of these files and edit it. In JSON, each team needs
`name`, `association`, `group`, `position` (`winner` / `runner_up`), and an
optional `coefficient`. `actual_draw` and `forbidden_association_pairs` are
optional. CSV uses the header `name,association,group,position,coefficient`.

```bash
python run_simulation.py --data path/to/my_season.json
```

The loader checks the data before running: equal numbers of winners and
runners-up, unique names, one winner and one runner-up per group. Any number of
groups works, not only 8.

> The `coefficient` values are **approximate** 5-year UEFA club coefficients.
> They are only used to rank clubs for the "big clash" and balance metrics.
> Replace them with official numbers if you need precision. The draw itself
> does not use them.

---

## 5. What gets computed

For each rule set:

* **Exact matchup probabilities.** A forward dynamic program runs over every
  state of the draw procedure, so these numbers have no sampling noise.
* **Monte Carlo draws** (100,000 by default, seeded). These give per-draw
  distributions and serve as an independent check on the exact numbers.
  The two methods agree to within about 0.3 percentage points.
* **Impact metrics:**
  * number of legal brackets
  * probability that a domestic tie occurs, overall and per tie
  * **big clashes**: both clubs in the top-N coefficients of the 16; expected
    number per draw and P(at least one)
  * **competitive balance**: expected mean coefficient gap per tie (lower means
    more even ties) and each club's expected opponent strength
  * **predictability**: mean entropy of each club's opponent distribution
  * the biggest probability shifts between the two rule sets

Both rule sets use the same random seed, so the "example draws" show what the
same balls produce under each rule set.

### Output files (`results/`)

| File | Contents |
|---|---|
| `overview.md` | Headline numbers for every season in one table |
| `<season>/report.md` | Side-by-side report: headline metrics, domestic-tie odds, biggest shifts, opponent strength, example draws, full probability matrices |
| `<season>/matchup_probabilities.csv` | Every legal tie: P(original), P(modified), exact and Monte Carlo, and the change |
| `<season>/summary.json` | All metrics in machine-readable form |
| `<season>/sample_draws.csv` | The first few simulated draws under each rule set |
| `variant_exactly_one/` | Same outputs for the `--exception-mode exactly` scenario |
| `custom_example/` | Outputs for the made-up CSV field |

---

## 6. Key findings (100,000 sims, seed 2024)

| Season | Rule set | Legal brackets | P(domestic tie) | E[big clashes] | Mean coef. gap | Opponent entropy |
|---|---|---|---|---|---|---|
| 2022/23 | original | 3,876 | 0% | 1.166 | 36.73 | 2.539 bits |
| 2022/23 | at most 1 | 9,818 | **72.2%** | 1.134 | 37.01 | 2.781 bits |
| 2023/24 | original | 10,595 | 0% | 0.992 | 36.85 | 2.741 bits |
| 2023/24 | at most 1 | 14,833 | **28.6%** | 1.000 | 36.57 | 2.807 bits |

* **How often the domestic tie happens depends on the field.** In 2022/23 there
  were 8 possible domestic pairings: Liverpool v Spurs, Chelsea or City; three
  German runners-up v Bayern; Inter or Milan v Napoli. A domestic tie then
  happens in **72%** of draws, and each pairing has a chance of about 9%. In
  2023/24 only RB Leipzig could meet compatriots (Bayern or Dortmund), and that
  happens in **28.6%** of draws.
* **2023/24 is the odd one out.** Across all seven seasons (see `results/overview.md`), the chance of a domestic tie is between 67% and 85% in every season except 2023/24, where it is 29%.
* **"At most one" can mean "no restriction at all".** In 2023/24 Leipzig was the
  only club with possible domestic opponents, and a club only plays one tie.
  So the modified rule is the same as dropping the association rule entirely.
  The result is 14,833 brackets (the number of derangements of 8), and every
  legal tie has a probability of exactly 1/7.
* **The draw becomes much less constrained and less predictable.** The number of
  legal brackets rises by 40% in 2023/24 and is about 2.5 times larger in
  2022/23. Opponent entropy rises too. Probability that was squeezed into a few
  pairings spreads out. For example, Liverpool v Bayern in 2022/23 drops
  **from 37.1% to 18.8%**, because Liverpool gains three English options.
* **Big clashes barely change in number. What changes is which big clashes
  happen.** Expected big clashes move by only -0.03 / +0.01 per draw. But new
  heavyweight domestic ties appear, such as Liverpool v Man City (9.3%) and
  Liverpool v Chelsea (9.3%) in 2022/23. Those come at the cost of
  cross-border big ties.
* **Competitive balance is almost unchanged on average** (mean coefficient gap
  changes by less than 1%). The effect on individual clubs is larger. In
  2022/23 Bayern's expected opponent gets **9.4 coefficient points weaker**,
  because Frankfurt, Leipzig and Dortmund become possible opponents. Man City,
  Spurs and Chelsea get about 6 points harder, because Liverpool can now be
  drawn against them. A single exception therefore redistributes luck
  between clubs, even though league-wide averages barely move.
* **The `exactly` variant** (forcing one derby) cuts the number of legal
  brackets in 2023/24 to 4,238. Leipzig must then face Bayern or Dortmund,
  which makes the draw *more* predictable than the original
  (see `results/variant_exactly_one/`).

---

## 7. Project layout

```
ucl_r16_draw/
├── app/index.html         # interactive web app (same engine in JS)
├── run_simulation.py      # CLI: runs both rule sets, writes all outputs
├── r16draw/
│   ├── teams.py           # Team/Season model, JSON + CSV loaders, validation
│   ├── rules.py           # DrawRules config, including THE TOGGLE
│   ├── engine.py          # draw procedure, look-ahead, bracket counting
│   ├── analysis.py        # exact probabilities, Monte Carlo, metrics
│   └── report.py          # CSV / JSON / Markdown writers
├── data/                  # swappable team lists
├── tests/test_draw.py     # brute-force checks, exact vs MC, toggle-off == original
└── results/               # generated outputs
```

Requirements: Python 3.10+ and the standard library only. `pytest` is optional,
because the tests also run with `python tests/test_draw.py`. One full run of
both seasons takes about 20 seconds.
