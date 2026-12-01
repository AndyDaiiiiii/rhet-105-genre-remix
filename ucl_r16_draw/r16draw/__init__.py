"""Simulation of the pre-2024/25 UEFA Champions League Round of 16 draw.

Modules
-------
teams     : loading team lists (JSON or CSV) so clubs are never hardcoded.
rules     : the DrawRules config object, including the same-association
            exception toggle.
engine    : the draw procedure itself (feasibility check + sequential draw).
analysis  : exact matchup probabilities, Monte Carlo runs and metrics.
report    : writing CSV / JSON / Markdown outputs.
"""

from .teams import Team, Season, load_season
from .rules import DrawRules, original_rules, modified_rules
from .engine import DrawEngine

__all__ = [
    "Team", "Season", "load_season",
    "DrawRules", "original_rules", "modified_rules",
    "DrawEngine",
]
