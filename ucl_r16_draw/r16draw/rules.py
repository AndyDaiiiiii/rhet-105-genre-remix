"""Draw rule configuration, including the same-association exception toggle.

The original (pre-2024/25) Round of 16 rules are:
  * group winners are drawn against runners-up (never winner v winner);
  * clubs from the same group cannot meet;
  * clubs from the same national association cannot meet.

The ONE knob this project adds is ``max_same_association_matches``:
  * 0  -> original rules (toggle OFF);
  * 1  -> at most one tie in the whole draw may be a same-association tie
          (toggle ON). Every other tie must still respect the association
          rule, and the same-group rule is never relaxed.

``exception_mode`` picks how the limit is read:
  * "at_most" (default) - the draw MAY contain up to N same-association ties.
                          It only happens if the balls fall that way.
  * "exactly"           - the draw MUST contain exactly N such ties
                          (the computer forces one in). Useful as a
                          "what if UEFA guaranteed a domestic derby" scenario.
"""

from __future__ import annotations

from dataclasses import dataclass

AT_MOST = "at_most"
EXACTLY = "exactly"


@dataclass(frozen=True)
class DrawRules:
    name: str = "Original old rules"
    forbid_same_group: bool = True
    forbid_same_association: bool = True
    # --- THE TOGGLE -------------------------------------------------------
    # How many ties in the draw are allowed to break the association rule.
    # 0 = original rules. 1 = the modified rule studied in this project.
    max_same_association_matches: int = 0
    exception_mode: str = AT_MOST
    # ----------------------------------------------------------------------

    def __post_init__(self) -> None:
        if self.max_same_association_matches < 0:
            raise ValueError("max_same_association_matches must be >= 0")
        if self.exception_mode not in (AT_MOST, EXACTLY):
            raise ValueError(f"exception_mode must be {AT_MOST!r} or {EXACTLY!r}")

    @property
    def exception_enabled(self) -> bool:
        return self.forbid_same_association and self.max_same_association_matches > 0

    def describe(self) -> str:
        if not self.forbid_same_association:
            assoc = "same-association ties allowed freely"
        elif self.max_same_association_matches == 0:
            assoc = "no same-association ties"
        else:
            word = "at most" if self.exception_mode == AT_MOST else "exactly"
            assoc = (f"{word} {self.max_same_association_matches} "
                     f"same-association tie(s) allowed")
        group = "no same-group ties" if self.forbid_same_group else "same-group ties allowed"
        return f"{self.name}: winners v runners-up; {group}; {assoc}"


def original_rules() -> DrawRules:
    """The pre-2024/25 rules exactly as UEFA applied them."""
    return DrawRules(name="Original old rules", max_same_association_matches=0)


def modified_rules(limit: int = 1, mode: str = AT_MOST) -> DrawRules:
    """Old rules with the association restriction relaxed for `limit` tie(s)."""
    word = "at most" if mode == AT_MOST else "exactly"
    return DrawRules(
        name=f"Modified rules ({word} {limit} same-association tie)",
        max_same_association_matches=limit,
        exception_mode=mode,
    )
