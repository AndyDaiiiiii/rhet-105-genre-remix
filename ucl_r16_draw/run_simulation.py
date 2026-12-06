#!/usr/bin/env python3
"""Compare the old UCL Round of 16 draw with and without the one-tie
same-association exception.

Examples
--------
  # default: every season file in data/, original vs modified (at most 1 exception)
  python run_simulation.py

  # one season, more sims
  python run_simulation.py --data data/ucl_2022_23.json --sims 200000

  # force exactly one domestic tie instead of "at most one"
  python run_simulation.py --exception-mode exactly

  # toggle OFF: only run the original rules
  python run_simulation.py --only original

  # your own team list (JSON or CSV)
  python run_simulation.py --data data/example_custom_teams.csv
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from r16draw import DrawEngine, load_season, modified_rules, original_rules
from r16draw.analysis import exact_probabilities, fairness_check, monte_carlo, summarize
from r16draw.report import write_outputs, write_overview

HERE = Path(__file__).resolve().parent


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data", nargs="+", type=Path,
                   default=sorted((HERE / "data").glob("ucl_*.json")),
                   help="season file(s), .json or .csv (default: data/ucl_*.json)")
    p.add_argument("--sims", type=int, default=100_000, help="Monte Carlo draws per rule set")
    p.add_argument("--seed", type=int, default=2024)
    # ---- the toggle --------------------------------------------------------
    p.add_argument("--exception-limit", type=int, default=1,
                   help="same-association ties allowed under the MODIFIED rules "
                        "(0 makes the modified run identical to the original)")
    p.add_argument("--exception-mode", choices=["at_most", "exactly"], default="at_most",
                   help="'at_most': up to N such ties may happen; "
                        "'exactly': the draw is forced to contain N")
    p.add_argument("--only", choices=["both", "original", "modified"], default="both",
                   help="which rule set(s) to run")
    # ------------------------------------------------------------------------
    p.add_argument("--big-top-n", type=int, default=6,
                   help="a 'big clash' = both clubs in the top N coefficients of the 16")
    p.add_argument("--out", type=Path, default=HERE / "results")
    return p.parse_args()


def main() -> None:
    a = parse_args()
    rule_sets = {}
    if a.only in ("both", "original"):
        rule_sets["original"] = original_rules()
    if a.only in ("both", "modified"):
        rule_sets["modified"] = modified_rules(a.exception_limit, a.exception_mode)

    cfg = {"sims": a.sims, "seed": a.seed, "exception_limit": a.exception_limit,
           "exception_mode": a.exception_mode, "big_top_n": a.big_top_n}

    all_runs = {}
    for path in a.data:
        season = load_season(path)
        print(f"\n=== {season.label} ===")
        runs = {}
        for key, rules in rule_sets.items():
            t0 = time.time()
            eng = DrawEngine(season, rules)
            exact = exact_probabilities(eng)
            mc = monte_carlo(eng, a.sims, a.seed, a.big_top_n)
            summ = summarize(eng, exact, mc, a.big_top_n)
            runs[key] = {"engine": eng, "exact": exact, "mc": mc, "summary": summ}
            print(f"  [{key}] {rules.describe()}")
            print(f"      legal brackets: {summ['valid_brackets_total']:,} | "
                  f"P(same-assoc tie): {summ['p_same_association_tie_in_draw']:.2%} | "
                  f"E[big clashes]: {summ['expected_big_clashes_per_draw']:.3f} | "
                  f"exact-vs-MC max err: {summ['max_abs_error_exact_vs_mc']:.4f} | "
                  f"{time.time() - t0:.1f}s")
        if {"original", "modified"} <= runs.keys():
            o, m = runs["original"], runs["modified"]
            check = fairness_check(o["engine"], o["exact"].pair_prob, m["engine"], m["exact"].pair_prob)
            m["summary"]["fairness_check"] = check
            print(f"  [2x fairness check] worst gap {check['worst_gap_old']:.2f}x ({check['worst_club_old']}) "
                  f"-> {check['worst_gap_new']:.2f}x ({check['worst_club_new']}): {check['verdict']}")
        out = write_outputs(a.out / path.stem, runs, cfg)
        print(f"  -> results written to {out}")
        all_runs[path.stem] = runs
    print(f"\nOverview: {write_overview(a.out, all_runs, cfg)}")


if __name__ == "__main__":
    main()
