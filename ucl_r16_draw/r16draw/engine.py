"""The draw procedure.

How UEFA actually ran the old Round of 16 draw (and how we model it):

1. The runners-up pot is drawn first. One runner-up ball is drawn uniformly
   at random from the remaining runners-up.
2. The UEFA computer then lists the group winners that runner-up may face.
   A winner is listed only if
     a) the pairing obeys the rules (different group, different association
        -- or, under the modified rule, the one exception is still unused), AND
     b) the rest of the draw can still be completed legally afterwards
        (this "look-ahead" is what prevents dead ends late in the draw).
3. One winner ball is drawn uniformly from that list.
4. Repeat until every runner-up has an opponent.

Because of the sequential draw + look-ahead, the procedure does NOT give every
valid bracket equal probability. That's why we simulate the procedure itself
rather than just picking uniformly among valid brackets.

Internally teams are indices: runners-up r = 0..n-1, winners w = 0..n-1.
Sets of remaining teams are bitmasks so the look-ahead can be memoised.
"""

from __future__ import annotations

import random
from functools import lru_cache

from .rules import AT_MOST, DrawRules
from .teams import Season


def bits(mask: int):
    """Yield the indices of set bits in `mask`."""
    i = 0
    while mask:
        if mask & 1:
            yield i
        mask >>= 1
        i += 1


class DrawEngine:
    def __init__(self, season: Season, rules: DrawRules):
        self.season = season
        self.rules = rules
        self.winners = season.winners
        self.runners_up = season.runners_up
        self.n = len(self.winners)
        self.full_mask = (1 << self.n) - 1
        forbidden = {frozenset(p) for p in season.forbidden_association_pairs}

        # base_ok[r][w]: allowed ignoring the association rule (group etc.)
        # same_assoc[r][w]: is this a same-association tie?
        self.base_ok = [[True] * self.n for _ in range(self.n)]
        self.same_assoc = [[False] * self.n for _ in range(self.n)]
        for r, ru in enumerate(self.runners_up):
            for w, win in enumerate(self.winners):
                if rules.forbid_same_group and ru.group == win.group:
                    self.base_ok[r][w] = False
                # Political / security bans (e.g. RUS v UKR) are never relaxed.
                if frozenset((ru.association, win.association)) in forbidden \
                        and ru.association != win.association:
                    self.base_ok[r][w] = False
                self.same_assoc[r][w] = (
                    rules.forbid_same_association and ru.association == win.association
                )

        self.limit = rules.max_same_association_matches
        self.mode = rules.exception_mode
        # lru_cache on a bound method -> one cache per engine instance.
        self._feasible = lru_cache(maxsize=None)(self._feasible_uncached)

    # ------------------------------------------------------------------ rules
    def pair_cost(self, r: int, w: int) -> int | None:
        """None if the tie is never allowed; else 1 if it uses the
        same-association exception, 0 if it is a normal legal tie."""
        if not self.base_ok[r][w]:
            return None
        return 1 if self.same_assoc[r][w] else 0

    def _final_ok(self, used: int) -> bool:
        if self.mode == AT_MOST:
            return used <= self.limit
        return used == self.limit

    # ------------------------------------------------------------- look-ahead
    def _feasible_uncached(self, rmask: int, wmask: int, used: int) -> bool:
        """Can the remaining runners-up (rmask) be paired with the remaining
        winners (wmask) legally, given `used` exceptions already spent?"""
        if rmask == 0:
            return self._final_ok(used)
        r = (rmask & -rmask).bit_length() - 1        # lowest remaining runner-up
        rest_r = rmask & ~(1 << r)
        for w in bits(wmask):
            cost = self.pair_cost(r, w)
            if cost is None or used + cost > self.limit:
                continue
            if self._feasible(rest_r, wmask & ~(1 << w), used + cost):
                return True
        return False

    def feasible(self, rmask: int, wmask: int, used: int) -> bool:
        return self._feasible(rmask, wmask, used)

    def eligible_winners(self, r: int, rmask: int, wmask: int, used: int) -> list[int]:
        """Winners the computer would show for runner-up r (step 2 above)."""
        rest_r = rmask & ~(1 << r)
        out = []
        for w in bits(wmask):
            cost = self.pair_cost(r, w)
            if cost is None or used + cost > self.limit:
                continue
            if self._feasible(rest_r, wmask & ~(1 << w), used + cost):
                out.append(w)
        return out

    # ------------------------------------------------------------------ draw
    def draw(self, rng: random.Random) -> list[tuple[int, int]]:
        """Run one complete draw. Returns ties as (runner_up_idx, winner_idx)
        in the order they were drawn."""
        if not self.feasible(self.full_mask, self.full_mask, 0):
            raise RuntimeError(f"No legal draw exists under: {self.rules.describe()}")
        rmask = wmask = self.full_mask
        used = 0
        ties = []
        while rmask:
            r = rng.choice(list(bits(rmask)))                   # step 1
            options = self.eligible_winners(r, rmask, wmask, used)  # step 2
            w = rng.choice(options)                             # step 3
            ties.append((r, w))
            used += self.pair_cost(r, w)
            rmask &= ~(1 << r)
            wmask &= ~(1 << w)
        return ties

    # ------------------------------------------------------------ counting
    def count_valid_brackets(self) -> dict[int, int]:
        """Number of distinct legal brackets, split by how many
        same-association ties they contain. {num_exceptions: count}"""
        @lru_cache(maxsize=None)
        def count(i: int, wmask: int, used: int) -> tuple[int, ...]:
            # returns tuple indexed by final `used` value
            if i == self.n:
                res = [0] * (self.limit + 1)
                if self._final_ok(used):
                    res[used] = 1
                return tuple(res)
            total = [0] * (self.limit + 1)
            for w in bits(wmask):
                cost = self.pair_cost(i, w)
                if cost is None or used + cost > self.limit:
                    continue
                sub = count(i + 1, wmask & ~(1 << w), used + cost)
                total = [a + b for a, b in zip(total, sub)]
            return tuple(total)

        return {k: v for k, v in enumerate(count(0, self.full_mask, 0))}

    # ------------------------------------------------------------- helpers
    def tie_names(self, ties: list[tuple[int, int]]) -> list[tuple[str, str]]:
        return [(self.runners_up[r].name, self.winners[w].name) for r, w in ties]
