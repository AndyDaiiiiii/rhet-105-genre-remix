"""Probabilities and impact metrics.

Two independent methods are used and cross-checked:

* exact_probabilities(): walks every possible state of the draw procedure
  (forward dynamic programming over bitmask states) and returns the EXACT
  probability of each runner-up v winner tie. No sampling noise.
* monte_carlo(): actually runs the draw N times with a seeded RNG. Used for
  per-draw distributions (e.g. how many big clashes in a single draw) and to
  validate the exact numbers.
"""

from __future__ import annotations

import math
import random
from collections import Counter, defaultdict
from dataclasses import dataclass, field

from .engine import DrawEngine, bits


# --------------------------------------------------------------------- exact
@dataclass
class ExactResult:
    pair_prob: list[list[float]]           # [r][w]
    exceptions_dist: dict[int, float]      # P(draw ends with k same-assoc ties)


def exact_probabilities(engine: DrawEngine) -> ExactResult:
    n = engine.n
    pair = [[0.0] * n for _ in range(n)]
    reach: dict[tuple[int, int, int], float] = defaultdict(float)
    start = (engine.full_mask, engine.full_mask, 0)
    if not engine.feasible(*start):
        raise RuntimeError(f"No legal draw exists under: {engine.rules.describe()}")
    reach[start] = 1.0
    final: dict[int, float] = defaultdict(float)

    # Process states level by level (k = runners-up still to be drawn).
    for k in range(n, 0, -1):
        level = [(s, p) for s, p in reach.items() if bin(s[0]).count("1") == k]
        for (rmask, wmask, used), p in level:
            for r in bits(rmask):                       # runner-up ball, prob 1/k
                opts = engine.eligible_winners(r, rmask, wmask, used)
                q = p / k / len(opts)                   # winner ball, prob 1/len
                for w in opts:
                    pair[r][w] += q
                    nxt = (rmask & ~(1 << r), wmask & ~(1 << w),
                           used + engine.pair_cost(r, w))
                    if nxt[0] == 0:
                        final[nxt[2]] += q
                    else:
                        reach[nxt] += q
            del reach[(rmask, wmask, used)]
    return ExactResult(pair_prob=pair, exceptions_dist=dict(final))


# --------------------------------------------------------------- monte carlo
@dataclass
class MonteCarloResult:
    n_sims: int
    pair_counts: list[list[int]]
    exceptions_per_draw: Counter = field(default_factory=Counter)
    big_clashes_per_draw: Counter = field(default_factory=Counter)
    mean_gap_per_draw: list[float] = field(default_factory=list)
    same_assoc_ties: Counter = field(default_factory=Counter)   # (r, w) -> count
    bracket_counts: Counter = field(default_factory=Counter)    # frozenset -> count
    sample_draws: list[list[tuple[int, int]]] = field(default_factory=list)

    @property
    def pair_freq(self) -> list[list[float]]:
        return [[c / self.n_sims for c in row] for row in self.pair_counts]


def big_club_flags(engine: DrawEngine, top_n: int) -> tuple[list[bool], list[bool]]:
    """Mark the top_n clubs (by coefficient, across all 16) as 'big clubs'."""
    if not engine.season.has_coefficients:
        return [False] * engine.n, [False] * engine.n
    everyone = [(t.coefficient, ("r", i)) for i, t in enumerate(engine.runners_up)] + \
               [(t.coefficient, ("w", i)) for i, t in enumerate(engine.winners)]
    everyone.sort(key=lambda x: -x[0])
    top = {tag for _, tag in everyone[:top_n]}
    return ([("r", i) in top for i in range(engine.n)],
            [("w", i) in top for i in range(engine.n)])


def coef_gap(engine: DrawEngine, r: int, w: int) -> float:
    a, b = engine.runners_up[r].coefficient, engine.winners[w].coefficient
    return abs(a - b) if a is not None and b is not None else 0.0


def monte_carlo(engine: DrawEngine, n_sims: int, seed: int, big_top_n: int,
                keep_samples: int = 5) -> MonteCarloResult:
    rng = random.Random(seed)
    n = engine.n
    big_r, big_w = big_club_flags(engine, big_top_n)
    res = MonteCarloResult(n_sims=n_sims, pair_counts=[[0] * n for _ in range(n)])
    for i in range(n_sims):
        ties = engine.draw(rng)
        exc = big = 0
        gap = 0.0
        for r, w in ties:
            res.pair_counts[r][w] += 1
            if engine.pair_cost(r, w) == 1:
                exc += 1
                res.same_assoc_ties[(r, w)] += 1
            if big_r[r] and big_w[w]:
                big += 1
            gap += coef_gap(engine, r, w)
        res.exceptions_per_draw[exc] += 1
        res.big_clashes_per_draw[big] += 1
        res.mean_gap_per_draw.append(gap / n)
        res.bracket_counts[frozenset(ties)] += 1
        if i < keep_samples:
            res.sample_draws.append(ties)
    return res


# ------------------------------------------------------------- fairness check
FAIRNESS_LINE = 2.0   # most likely allowed opponent / least likely allowed opponent


def opponent_gap(probs) -> float:
    """Ratio between a club's most likely and least likely allowed opponent."""
    ps = [p for p in probs if p > 1e-9]
    return max(ps) / min(ps)


def worst_gap(engine: DrawEngine, P) -> tuple[float, str]:
    """The largest opponent gap of any club in the draw, and which club has it."""
    n = engine.n
    gaps = [(opponent_gap(P[r]), engine.runners_up[r].name) for r in range(n)]
    gaps += [(opponent_gap([P[r][w] for r in range(n)]), engine.winners[w].name) for w in range(n)]
    return max(gaps)


def fairness_check(old: DrawEngine, P_old, new: DrawEngine, P_new,
                   line: float = FAIRNESS_LINE) -> dict:
    """The essay's proposal: switch to the relaxed rule only if the old rule
    pushes some club past the line AND the relaxed rule lowers the worst gap."""
    g_old, c_old = worst_gap(old, P_old)
    g_new, c_new = worst_gap(new, P_new)
    switch = g_old >= line and g_new < g_old
    return {"line": line, "worst_gap_old": g_old, "worst_club_old": c_old,
            "worst_gap_new": g_new, "worst_club_new": c_new,
            "verdict": "switch to relaxed rule" if switch else "keep old rule"}


# ------------------------------------------------------------------- metrics
def entropy_bits(probs) -> float:
    return -sum(p * math.log2(p) for p in probs if p > 0)


def summarize(engine: DrawEngine, exact: ExactResult, mc: MonteCarloResult,
              big_top_n: int) -> dict:
    """Headline numbers for one rule set. Expected values are computed from the
    exact pair probabilities (they are linear in the pair probabilities)."""
    n = engine.n
    P = exact.pair_prob
    big_r, big_w = big_club_flags(engine, big_top_n)

    exp_big = sum(P[r][w] for r in range(n) for w in range(n) if big_r[r] and big_w[w])
    exp_gap = sum(P[r][w] * coef_gap(engine, r, w) for r in range(n) for w in range(n)) / n

    # How unpredictable is each club's opponent? (Shannon entropy, bits)
    ent_r = [entropy_bits(P[r]) for r in range(n)]
    ent_w = [entropy_bits([P[r][w] for r in range(n)]) for w in range(n)]
    possible_opps = [sum(1 for w in range(n) if P[r][w] > 0) for r in range(n)]

    # Expected opponent strength for each club (who got a harder/easier draw?)
    def exp_opp_coef_r(r):
        return sum(P[r][w] * (engine.winners[w].coefficient or 0) for w in range(n))

    def exp_opp_coef_w(w):
        return sum(P[r][w] * (engine.runners_up[r].coefficient or 0) for r in range(n))

    gaps = mc.mean_gap_per_draw
    mean = sum(gaps) / len(gaps)
    sd = math.sqrt(sum((g - mean) ** 2 for g in gaps) / max(1, len(gaps) - 1))

    p_same = max(0.0, 1.0 - exact.exceptions_dist.get(0, 0.0))
    same_pairs = sorted(
        ((engine.runners_up[r].name, engine.winners[w].name, P[r][w])
         for r in range(n) for w in range(n) if engine.pair_cost(r, w) == 1 and P[r][w] > 0),
        key=lambda x: -x[2])

    brackets = engine.count_valid_brackets()
    return {
        "rules": engine.rules.describe(),
        "valid_brackets_total": sum(brackets.values()),
        "valid_brackets_by_same_assoc_ties": brackets,
        "distinct_brackets_seen_in_simulation": len(mc.bracket_counts),
        "p_same_association_tie_in_draw": p_same,
        "same_association_ties_dist_exact": exact.exceptions_dist,
        "same_association_tie_probabilities": [
            {"runner_up": a, "winner": b, "probability": p} for a, b, p in same_pairs],
        "big_club_definition": f"top {big_top_n} coefficients among the {2*n} clubs",
        "big_clubs": [t.name for i, t in enumerate(engine.runners_up) if big_r[i]] +
                     [t.name for i, t in enumerate(engine.winners) if big_w[i]],
        "expected_big_clashes_per_draw": exp_big,
        "p_at_least_one_big_clash_mc": 1 - mc.big_clashes_per_draw.get(0, 0) / mc.n_sims,
        "big_clashes_per_draw_dist_mc": {k: v / mc.n_sims
                                          for k, v in sorted(mc.big_clashes_per_draw.items())},
        "expected_mean_coefficient_gap_per_tie": exp_gap,
        "mean_coefficient_gap_sd_across_draws_mc": sd,
        "mean_opponent_entropy_bits": (sum(ent_r) + sum(ent_w)) / (2 * n),
        "possible_opponents_per_runner_up": {
            engine.runners_up[r].name: possible_opps[r] for r in range(n)},
        "expected_opponent_coefficient": {
            **{engine.runners_up[r].name: exp_opp_coef_r(r) for r in range(n)},
            **{engine.winners[w].name: exp_opp_coef_w(w) for w in range(n)},
        },
        "max_abs_error_exact_vs_mc": max(
            abs(P[r][w] - mc.pair_freq[r][w]) for r in range(n) for w in range(n)),
    }
