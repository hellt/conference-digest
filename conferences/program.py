"""The program items of a prompt: what a pick's heading points back to.

`prompts/<key>.md` ends with the conference program, one `###` block per talk.
links.py reads each item's link lines from here and scripts/build_site.py the
abstract, so this module needs nothing outside the standard library (the site
build does not install requests).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Optional

# A URL runs to the end of its " | " part: some file names contain spaces.
LINK_LINE = re.compile(r"^(page|pdf|slides|video|materials):\s*(https?://.+?)\s*$")
SEPARATOR = re.compile(r"^=+ *PROGRAM TEXT *=+$", re.M)
MD_LINK = re.compile(r"\[([^\]\n]+)\]\((https?://[^)\s]+)\)")
PEOPLE_LINE = re.compile(r"^(?:Speakers?|Authors?|Presenters?):")


@dataclass
class Item:
    title: str
    text: str
    links: dict[str, str] = field(default_factory=dict)

    @property
    def abstract(self) -> str:
        """The item's text without its speaker and link lines."""
        return "\n".join(
            line for line in self.text.splitlines()
            if not PEOPLE_LINE.match(line) and not LINK_LINE.match(line.split(" | ")[0].strip())
        ).strip()


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def program_items(prompt: str) -> list[Item]:
    """Items (### headings) of a prompt's PROGRAM TEXT, with their link lines."""
    m = SEPARATOR.search(prompt)
    program = prompt[m.end():] if m else prompt
    items: list[Item] = []
    for block in re.split(r"^(?=### )", program, flags=re.M):
        if not block.startswith("### "):
            continue
        title, _, text = block.partition("\n")
        item = Item(title[4:].strip(), text)
        for line in text.splitlines():
            for part in line.split(" | "):
                lm = LINK_LINE.match(part.strip())
                if not lm:
                    continue
                key = lm.group(1)
                if key == "slides" and "slides" in item.links:
                    key = "slides2"   # a second format of the deck
                item.links.setdefault(key, lm.group(2))
        items.append(item)
    return items


def match_item(heading: str, items: list[Item]) -> Optional[Item]:
    """The program item a pick heading names (the longest title that fits)."""
    n = norm(MD_LINK.sub(r"\1", heading))
    best = None
    for item in items:
        t = norm(item.title)
        if len(t) >= 8 and (t in n or (len(n) >= 12 and n in t)):
            if best is None or len(t) > len(norm(best.title)):
                best = item
    return best


# --------------------------------------------------------------- talk pages --
