"""Correctness tests. Run with:  python -m pytest tests/  (or python tests/test_draw.py)"""

import itertools
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from r16draw import DrawEngine, load_season, modified_rules, original_rules  # noqa: E402
from r16draw.analysis import exact_probabilities, monte_carlo  # noqa: E402
from r16draw.rules import EXACTLY  # noqa: E402
from r16draw.teams import RUNNER_UP, WINNER  # noqa: E402

SEASONS = [load_season(p) for p in sorted((ROOT / "data").glob("*.*"))]
RULES = [original_rules(), modified_rules(1), modified_rules(1, EXACTLY), modified_rules(2)]


def brute_force_brackets(eng):
    """All legal brackets by checking all n! permutations directly."""
    out = []
    for perm in itertools.permutations(range(eng.n)):
        costs = [eng.pair_cost(r, w) for r, w in enumerate(perm)]
        if None in costs:
            continue
        if eng._final_ok(sum(costs)):
            out.append(perm)
    return out


def test_bracket_count_matches_brute_force():
    for season in SEASONS:
        for rules in RULES:
            eng = DrawEngine(season, rules)
            assert sum(eng.count_valid_brackets().values()) == len(brute_force_brackets(eng))


def test_draws_always_legal():
    rng = random.Random(0)
    for season in SEASONS:
        for rules in RULES:
            eng = DrawEngine(season, rules)
            for _ in range(500):
                ties = eng.draw(rng)
                assert sorted(r for r, _ in ties) == list(range(eng.n))
                assert sorted(w for _, w in ties) == list(range(eng.n))
                for r, w in ties:
                    # winner v runner-up rule is never relaxed
                    assert eng.runners_up[r].position == RUNNER_UP
                    assert eng.winners[w].position == WINNER
                    # same-group rule is never relaxed
                    assert eng.runners_up[r].group != eng.winners[w].group
                exc = sum(eng.pair_cost(r, w) for r, w in ties)
                assert eng._final_ok(exc)


def test_original_has_no_same_association_ties():
    for season in SEASONS:
        eng = DrawEngine(season, original_rules())
        P = exact_probabilities(eng).pair_prob
        for r, ru in enumerate(eng.runners_up):
            for w, win in enumerate(eng.winners):
                if ru.association == win.association:
                    assert P[r][w] == 0


def test_exact_probabilities_are_consistent():
    for season in SEASONS:
        for rules in RULES:
            P = exact_probabilities(DrawEngine(season, rules)).pair_prob
            for row in P:                      # each runner-up gets exactly one opponent
                assert abs(sum(row) - 1) < 1e-9
            for col in zip(*P):                # each winner gets exactly one opponent
                assert abs(sum(col) - 1) < 1e-9


def test_exact_matches_monte_carlo():
    season = SEASONS[0]
    for rules in (original_rules(), modified_rules(1)):
        eng = DrawEngine(season, rules)
        P = exact_probabilities(eng).pair_prob
        F = monte_carlo(eng, 40_000, seed=1, big_top_n=6).pair_freq
        assert max(abs(P[r][w] - F[r][w]) for r in range(eng.n) for w in range(eng.n)) < 0.012


def test_toggle_zero_equals_original():
    for season in SEASONS:
        a = exact_probabilities(DrawEngine(season, original_rules())).pair_prob
        b = exact_probabilities(DrawEngine(season, modified_rules(0))).pair_prob
        assert a == b


def test_reproduces_boczon_wilson_psg_2018():
    """Boczoń and Wilson (3479): PSG 29.4% v Chelsea, 10.5% v Porto."""
    season = load_season(ROOT / "data" / "ucl_2017_18.json")
    eng = DrawEngine(season, original_rules())
    P = exact_probabilities(eng).pair_prob
    w = [t.name for t in eng.winners].index("Paris Saint-Germain")
    names = [t.name for t in eng.runners_up]
    assert round(100 * P[names.index("Chelsea")][w], 1) == 29.4
    assert round(100 * P[names.index("Porto")][w], 1) == 10.5


def test_fairness_check_only_switches_2017_18():
    from r16draw.analysis import fairness_check
    for path in sorted((ROOT / "data").glob("ucl_*.json")):
        season = load_season(path)
        o, m = DrawEngine(season, original_rules()), DrawEngine(season, modified_rules(1))
        c = fairness_check(o, exact_probabilities(o).pair_prob, m, exact_probabilities(m).pair_prob)
        assert (c["verdict"] == "switch to relaxed rule") == (path.stem == "ucl_2017_18")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
