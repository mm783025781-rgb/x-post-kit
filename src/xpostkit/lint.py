"""Pre-publish checks for market posts."""
from __future__ import annotations

import re
from dataclasses import dataclass

from .count import MAX_WEIGHT, weighted_length

# Cashtags that are stock tickers, not the spot asset people usually mean.
AMBIGUOUS_CASHTAGS = {
    "$GOLD": "#Gold (spot gold); $GOLD is a stock ticker",
    "$SILVER": "#Silver; $SILVER is not spot silver",
    "$OIL": "#Oil or $CL_F; $OIL is an ETN ticker",
}

_HEDGE_WORDS = re.compile(r"\b(reportedly|sources say|rumou?r(ed)?)\b", re.IGNORECASE)
_SAYS = re.compile(r"\b(says|said|according to|per)\b", re.IGNORECASE)
_NUMBER = re.compile(r"[$€£¥]?\d[\d,]*(?:\.\d+)?%?")


@dataclass(frozen=True)
class Issue:
    level: str  # "error" | "warn" | "info"
    code: str
    message: str

    def __str__(self) -> str:
        return f"[{self.level}] {self.code}: {self.message}"


def lint(text: str, limit: int = MAX_WEIGHT) -> list[Issue]:
    issues: list[Issue] = []
    n = weighted_length(text)
    if n > limit:
        issues.append(Issue("error", "too-long", f"{n}/{limit}, cut {n - limit}"))

    for tag, fix in AMBIGUOUS_CASHTAGS.items():
        if re.search(re.escape(tag) + r"\b", text, re.IGNORECASE):
            issues.append(Issue("warn", "ambiguous-cashtag", f"{tag}: use {fix}"))

    cashtags = re.findall(r"\$[A-Za-z]{1,6}\b", text)
    if len({c.upper() for c in cashtags}) > 2:
        issues.append(Issue("warn", "cashtag-spam", "more than 2 cashtags reads as spam"))

    if "\n\n\n" in text:
        issues.append(Issue("warn", "extra-blank-lines", "blank lines count toward the limit"))

    if _HEDGE_WORDS.search(text) and not _SAYS.search(text):
        issues.append(Issue("warn", "unsourced-claim", "name who says it"))

    if not _NUMBER.search(text):
        issues.append(Issue("info", "no-number", "market posts land better with one hard number"))

    last = text.strip().splitlines()[-1] if text.strip() else ""
    if last.lower().rstrip("?!. ") in {"thoughts", "what do you think", "agree"}:
        issues.append(Issue("info", "generic-cta", "ask a specific, answerable question"))
    return issues
