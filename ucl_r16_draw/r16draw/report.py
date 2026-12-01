"""Write results to disk: CSV tables, a JSON summary and a Markdown report."""

from __future__ import annotations

import csv
import json
from pathlib import Path

from .engine import DrawEngine


def _pct(p: float) -> str:
    return f"{100 * p:.2f}%"


def _matrix_md(engine: DrawEngine, P) -> str:
    """Runner-up rows x winner columns probability table in Markdown."""
    hdr = "| Runner-up \\ Winner | " + " | ".join(
        f"{w.name} ({w.association}, {w.group})" for w in engine.winners) + " |"
    sep = "|" + "---|" * (engine.n + 1)
    rows = []
    for r, ru in enumerate(engine.runners_up):
        cells = []
        for w in range(engine.n):
            cost = engine.pair_cost(r, w)
            if cost is None:
                cells.append("—")                     # never possible
            elif P[r][w] == 0:
                cells.append("0")
            else:
                cells.append(_pct(P[r][w]) + (" ⚑" if cost == 1 else ""))
        rows.append(f"| {ru.name} ({ru.association}, {ru.group}) | " + " | ".join(cells) + " |")
    return "\n".join([hdr, sep, *rows])


def _draw_md(engine: DrawEngine, ties) -> str:
    lines = ["| # | Runner-up (1st leg home) | Group winner (2nd leg home) | Note |",
             "|---|---|---|---|"]
    for i, (r, w) in enumerate(ties, 1):
        note = "same-association tie" if engine.pair_cost(r, w) == 1 else ""
        ru, win = engine.runners_up[r], engine.winners[w]
        lines.append(f"| {i} | {ru.name} ({ru.association}) | {win.name} ({win.association}) | {note} |")
    return "\n".join(lines)


def write_outputs(out_dir: Path, runs: dict, cfg: dict) -> Path:
    """`runs` maps a key ('original'/'modified') to a dict with
    engine, exact, mc, summary."""
    out_dir.mkdir(parents=True, exist_ok=True)
    keys = list(runs)
    base = runs[keys[0]]["engine"]
    n = base.n

    # ---- 1. long-format matchup probability table (side by side + delta)
    rows = []
    for r in range(n):
        for w in range(n):
            if base.pair_cost(r, w) is None:
                continue
            row = {
                "runner_up": base.runners_up[r].name,
                "runner_up_assoc": base.runners_up[r].association,
                "winner": base.winners[w].name,
                "winner_assoc": base.winners[w].association,
                "same_association": base.runners_up[r].association == base.winners[w].association,
            }
            for k in keys:
                row[f"p_{k}_exact"] = round(runs[k]["exact"].pair_prob[r][w], 6)
                row[f"p_{k}_montecarlo"] = round(runs[k]["mc"].pair_freq[r][w], 6)
            if len(keys) == 2:
                row["delta_exact"] = round(row[f"p_{keys[1]}_exact"] - row[f"p_{keys[0]}_exact"], 6)
            rows.append(row)
    with (out_dir / "matchup_probabilities.csv").open("w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)

    # ---- 2. sample draws
    with (out_dir / "sample_draws.csv").open("w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["rule_set", "draw_no", "tie_no", "runner_up", "winner", "same_association"])
        for k in keys:
            eng = runs[k]["engine"]
            for d, ties in enumerate(runs[k]["mc"].sample_draws, 1):
                for t, (r, w) in enumerate(ties, 1):
                    wr.writerow([k, d, t, eng.runners_up[r].name, eng.winners[w].name,
                                 eng.pair_cost(r, w) == 1])

    # ---- 3. JSON summary
    summary = {"season": base.season.label, "config": cfg,
               **{k: runs[k]["summary"] for k in keys}}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, default=str))

    # ---- 4. Markdown report
    (out_dir / "report.md").write_text(_report_md(runs, keys, cfg, rows))
    return out_dir


def _report_md(runs, keys, cfg, rows) -> str:
    base = runs[keys[0]]["engine"]
    S = {k: runs[k]["summary"] for k in keys}
    md = [f"# R16 draw comparison — {base.season.label}", ""]
    if base.season.notes:
        md += [f"> {base.season.notes}", ""]
    md += [f"Simulations per rule set: **{cfg['sims']:,}** (seed {cfg['seed']}). "
           "Probabilities below are **exact** (computed over every state of the draw "
           "procedure); Monte Carlo is used for per-draw distributions and as a check.", ""]
    for k in keys:
        md.append(f"- **{k}**: {S[k]['rules']}")
    md.append("")

    # Headline comparison table
    md += ["## Headline impact", "", "| Metric | " + " | ".join(keys) +
           (" | Change |" if len(keys) == 2 else " |"),
           "|---|" + "---|" * (len(keys) + (1 if len(keys) == 2 else 0))]

    def line(label, f, fmt, dfmt=None):
        vals = [f(S[k]) for k in keys]
        cells = [fmt(v) for v in vals]
        if len(keys) == 2:
            d = vals[1] - vals[0]
            cells.append(("+" if d >= 0 else "") + (dfmt or fmt)(d))
        md.append(f"| {label} | " + " | ".join(cells) + " |")

    line("Legal brackets (distinct possible draws)", lambda s: s["valid_brackets_total"], lambda v: f"{v:,}")
    line("P(draw contains a same-association tie)", lambda s: s["p_same_association_tie_in_draw"], _pct, lambda v: f"{100*v:.2f} pp")
    line("Expected big clashes per draw", lambda s: s["expected_big_clashes_per_draw"], lambda v: f"{v:.3f}")
    line("P(at least one big clash) (MC)", lambda s: s["p_at_least_one_big_clash_mc"], _pct, lambda v: f"{100*v:.2f} pp")
    line("Expected mean coefficient gap per tie", lambda s: s["expected_mean_coefficient_gap_per_tie"], lambda v: f"{v:.2f}")
    line("Mean opponent entropy (bits, higher = less predictable)", lambda s: s["mean_opponent_entropy_bits"], lambda v: f"{v:.3f}")
    md += ["", f"Big clubs ({S[keys[0]]['big_club_definition']}): "
           + ", ".join(S[keys[0]]["big_clubs"]) + ".", ""]

    # Same-association ties
    if len(keys) == 2:
        md += ["## How often does the same-league tie happen?", ""]
        sp = S[keys[1]]["same_association_tie_probabilities"]
        if not sp:
            md += ["No same-association tie is possible with this team list "
                   "(the same-group rule or the pots rule it out).", ""]
        else:
            md += ["| Same-association tie | Probability (modified rules) |", "|---|---|"]
            md += [f"| {d['runner_up']} v {d['winner']} | {_pct(d['probability'])} |" for d in sp]
            md += [f"| **Any same-association tie** | **{_pct(S[keys[1]]['p_same_association_tie_in_draw'])}** |", ""]

        # Biggest movers
        movers = sorted(rows, key=lambda x: -abs(x["delta_exact"]))[:15]
        md += ["## Biggest probability shifts (modified − original)", "",
               "| Tie | Original | Modified | Δ |", "|---|---|---|---|"]
        for m in movers:
            flag = " ⚑" if m["same_association"] else ""
            md.append(f"| {m['runner_up']} v {m['winner']}{flag} | "
                      f"{_pct(m[f'p_{keys[0]}_exact'])} | {_pct(m[f'p_{keys[1]}_exact'])} | "
                      f"{'+' if m['delta_exact'] >= 0 else ''}{100*m['delta_exact']:.2f} pp |")
        md.append("")

        # Opponent strength shift per club
        md += ["## Expected opponent strength per club (avg coefficient of opponent)", "",
               "| Club | Original | Modified | Δ |", "|---|---|---|---|"]
        eo0, eo1 = S[keys[0]]["expected_opponent_coefficient"], S[keys[1]]["expected_opponent_coefficient"]
        for club in sorted(eo0, key=lambda c: -abs(eo1[c] - eo0[c])):
            md.append(f"| {club} | {eo0[club]:.1f} | {eo1[club]:.1f} | {eo1[club]-eo0[club]:+.1f} |")
        md.append("")

    # Sample draws side by side
    md += ["## Example draws (first simulated draw of each rule set)", ""]
    for k in keys:
        eng = runs[k]["engine"]
        md += [f"### {k}", "", _draw_md(eng, runs[k]["mc"].sample_draws[0]), ""]
    if base.season.actual_draw:
        md += ["### Real draw (for reference)", "", "| Runner-up | Winner |", "|---|---|"]
        md += [f"| {a} | {b} |" for a, b in base.season.actual_draw]
        md.append("")

    # Full matrices
    md += ["## Full matchup probability matrices", "",
           "`—` = impossible (same group); `0` = blocked by the association rule; "
           "`⚑` = same-association tie allowed by the exception.", ""]
    for k in keys:
        md += [f"### {k}", "", _matrix_md(runs[k]["engine"], runs[k]["exact"].pair_prob), ""]
    return "\n".join(md)


def write_overview(out_root: Path, all_runs: dict, cfg: dict) -> Path:
    """One table with the headline numbers for every season that was run."""
    md = ["# Overview — original vs modified R16 draw", "",
          f"Config: {cfg}", "",
          "| Season | Rule set | Legal brackets | P(same-assoc tie) | E[big clashes] | "
          "Mean coef. gap | Opponent entropy (bits) |",
          "|---|---|---|---|---|---|---|"]
    for season, runs in all_runs.items():
        for k, run in runs.items():
            s = run["summary"]
            md.append(f"| {season} | {k} | {s['valid_brackets_total']:,} | "
                      f"{_pct(s['p_same_association_tie_in_draw'])} | "
                      f"{s['expected_big_clashes_per_draw']:.3f} | "
                      f"{s['expected_mean_coefficient_gap_per_tie']:.2f} | "
                      f"{s['mean_opponent_entropy_bits']:.3f} |")
    md += ["", "See each season's `report.md` for matchup-level detail."]
    out_root.mkdir(parents=True, exist_ok=True)
    path = out_root / "overview.md"
    path.write_text("\n".join(md) + "\n")
    return path
