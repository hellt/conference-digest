"""Finds the open-source projects a talk names (conferences/projects.yaml).

Deterministic on purpose: the catalog decides which names count and where they
link, so a talk page never shows a project or a URL somebody guessed.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

CATALOG = Path(__file__).resolve().parent / "projects.yaml"
# Link targets and addresses name projects only by accident (github.com/…).
URL = re.compile(r"\]\([^)\s]*\)|(?:https?://|www\.|github\.com/)\S+")


@dataclass(frozen=True)
class Project:
    name: str
    url: str
    about: str


class Catalog:
    def __init__(self, entries: dict[str, dict]):
        self.projects: list[Project] = []
        owner: dict[str, Project | None] = {}   # None: a phrase that means something else
        for name, entry in entries.items():
            unknown = set(entry) - {"repo", "url", "about", "also", "only", "not"}
            if unknown:
                raise ValueError(f"projects.yaml: {name}: unknown field {', '.join(sorted(unknown))}")
            if ("repo" in entry) == ("url" in entry) or not entry.get("about"):
                raise ValueError(f"projects.yaml: {name}: needs `about` and either `repo` or `url`")
            project = Project(name, entry.get("url") or f"https://github.com/{entry['repo']}", entry["about"])
            self.projects.append(project)
            spellings = entry.get("only") or [name, *entry.get("also", [])]
            for phrase, target in [(s, project) for s in spellings] + [(s, None) for s in entry.get("not", [])]:
                if owner.setdefault(phrase, target) != target:
                    raise ValueError(f"projects.yaml: {phrase!r} is claimed twice")
        self._owner = owner
        self._titles = {p.name: p for p in self.projects}
        # Longest first, so "Envoy Gateway" is taken whole before "Envoy", and
        # a `not` phrase swallows the name inside it.
        names = "|".join(re.escape(s) for s in sorted(owner, key=len, reverse=True))
        self._names = re.compile(rf"(?<![\w.@])(?:{names})(?![\w@])") if names else None

    def get(self, name: str) -> Project | None:
        """The project with this title or spelling."""
        return self._titles.get(name) or self._owner.get(name)

    def find(self, text: str) -> list[Project]:
        """Projects named in `text`, once each, in order of first mention."""
        if not self._names:
            return []
        text = re.sub(r"\s+", " ", URL.sub(" ", text))
        found = (self._owner[m.group(0)] for m in self._names.finditer(text))
        return list(dict.fromkeys(p for p in found if p))


def load_catalog(path: Path = CATALOG) -> Catalog:
    return Catalog(yaml.safe_load(path.read_text(encoding="utf-8")) or {})
