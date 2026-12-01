"""Team / season data model and loaders.

Team lists live in data files (JSON or CSV), never in the code, so you can
swap in any season or a made-up field of 16 clubs.

JSON format
-----------
{
  "label": "Free-text name of the season",
  "teams": [
    {"name": "...", "association": "ENG", "group": "A",
     "position": "winner" | "runner_up", "coefficient": 123.0},
    ...
  ],
  "actual_draw": [["<runner-up name>", "<winner name>"], ...],      # optional
  "forbidden_association_pairs": [["RUS", "UKR"]]                  # optional
}

CSV format
----------
Header: name,association,group,position[,coefficient]
(no actual_draw / forbidden pairs in CSV; label = file name)
"""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass, field
from pathlib import Path

WINNER = "winner"
RUNNER_UP = "runner_up"

# Accept a few spellings for the position column.
_POSITION_ALIASES = {
    "winner": WINNER, "w": WINNER, "1": WINNER, "1st": WINNER, "seeded": WINNER,
    "runner_up": RUNNER_UP, "runner-up": RUNNER_UP, "runnerup": RUNNER_UP,
    "ru": RUNNER_UP, "2": RUNNER_UP, "2nd": RUNNER_UP, "unseeded": RUNNER_UP,
}


@dataclass(frozen=True)
class Team:
    name: str
    association: str          # national association code, e.g. "ENG"
    group: str                # group-stage group letter
    position: str             # WINNER or RUNNER_UP
    coefficient: float | None = None   # used only for strength metrics


@dataclass
class Season:
    label: str
    winners: list[Team]
    runners_up: list[Team]
    actual_draw: list[tuple[str, str]] | None = None   # (runner_up, winner)
    forbidden_association_pairs: list[tuple[str, str]] = field(default_factory=list)
    notes: str = ""

    def validate(self) -> None:
        """Basic sanity checks so bad data fails loudly."""
        if len(self.winners) != len(self.runners_up):
            raise ValueError(
                f"Need the same number of group winners ({len(self.winners)}) "
                f"and runners-up ({len(self.runners_up)})."
            )
        names = [t.name for t in self.winners + self.runners_up]
        dupes = {n for n in names if names.count(n) > 1}
        if dupes:
            raise ValueError(f"Duplicate team names: {sorted(dupes)}")
        for pool, label in ((self.winners, "winner"), (self.runners_up, "runner-up")):
            groups = [t.group for t in pool]
            if len(set(groups)) != len(groups):
                raise ValueError(f"Two {label}s share a group: {groups}")
        if self.actual_draw:
            w = {t.name for t in self.winners}
            r = {t.name for t in self.runners_up}
            for ru, win in self.actual_draw:
                if ru not in r or win not in w:
                    raise ValueError(f"actual_draw pair {ru!r} v {win!r} not in team list")

    @property
    def has_coefficients(self) -> bool:
        return all(t.coefficient is not None for t in self.winners + self.runners_up)


def _make_team(row: dict) -> Team:
    pos_raw = str(row["position"]).strip().lower()
    if pos_raw not in _POSITION_ALIASES:
        raise ValueError(f"Unknown position {row['position']!r} for {row['name']!r}")
    coef = row.get("coefficient")
    coef = float(coef) if coef not in (None, "") else None
    return Team(
        name=str(row["name"]).strip(),
        association=str(row["association"]).strip().upper(),
        group=str(row["group"]).strip().upper(),
        position=_POSITION_ALIASES[pos_raw],
        coefficient=coef,
    )


def load_season(path: str | Path) -> Season:
    """Load a season from a .json or .csv file."""
    path = Path(path)
    if path.suffix.lower() == ".json":
        raw = json.loads(path.read_text(encoding="utf-8"))
        teams = [_make_team(r) for r in raw["teams"]]
        label = raw.get("label", path.stem)
        actual = [tuple(p) for p in raw.get("actual_draw", [])] or None
        forbidden = [tuple(p) for p in raw.get("forbidden_association_pairs", [])]
        notes = raw.get("notes", "")
    elif path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8") as fh:
            teams = [_make_team(r) for r in csv.DictReader(fh)]
        label, actual, forbidden, notes = path.stem, None, [], ""
    else:
        raise ValueError(f"Unsupported file type: {path.suffix} (use .json or .csv)")

    season = Season(
        label=label,
        # Sort by group letter so output tables are in a stable, readable order.
        winners=sorted([t for t in teams if t.position == WINNER], key=lambda t: t.group),
        runners_up=sorted([t for t in teams if t.position == RUNNER_UP], key=lambda t: t.group),
        actual_draw=actual,
        forbidden_association_pairs=forbidden,
        notes=notes,
    )
    season.validate()
    return season
