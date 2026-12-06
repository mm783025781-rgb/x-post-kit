"""Weighted character counting that follows twitter-text v3 rules.

X counts most Latin characters as 1 and CJK, most emoji and other wide
characters as 2. Every URL counts as 23, whatever its length.
Text is NFC-normalised first, as X does.
"""
from __future__ import annotations

import re
import unicodedata

MAX_WEIGHT = 280
URL_WEIGHT = 23

# (start, end) code point ranges that weigh 1 (scale 100 in twitter-text).
_LIGHT_RANGES = (
    (0x0000, 0x10FF),
    (0x2000, 0x200D),
    (0x2010, 0x201F),
    (0x2032, 0x2037),
)

_URL_RE = re.compile(
    r"(?:https?://|www\.)[^\s<>\"']+|\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|net|org|io|ai|dev|app|co|run|sh|xyz)(?:/[^\s<>\"']*)?",
    re.IGNORECASE,
)

# Emoji sequences (ZWJ, skin tones, flags, keycaps) count as one emoji = 2.
_EMOJI_RE = re.compile(
    "(?:[\U0001F1E6-\U0001F1FF]{2})"
    "|(?:[0-9#*]\uFE0F?\u20E3)"
    "|(?:[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF]"
    "[\uFE0F\U0001F3FB-\U0001F3FF]*"
    "(?:\u200D[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF][\uFE0F\U0001F3FB-\U0001F3FF]*)*)"
)


def _char_weight(ch: str) -> int:
    cp = ord(ch)
    for lo, hi in _LIGHT_RANGES:
        if lo <= cp <= hi:
            return 1
    return 2


def weighted_length(text: str) -> int:
    """Return the length X would show for ``text``."""
    text = unicodedata.normalize("NFC", text)
    total = 0
    pos = 0
    tokens = []
    for m in _URL_RE.finditer(text):
        tokens.append((m.start(), m.end(), "url"))
    for m in _EMOJI_RE.finditer(text):
        if not any(s <= m.start() < e for s, e, _ in tokens):
            tokens.append((m.start(), m.end(), "emoji"))
    tokens.sort()
    for start, end, kind in tokens:
        total += sum(_char_weight(c) for c in text[pos:start])
        total += URL_WEIGHT if kind == "url" else 2
        pos = end
    total += sum(_char_weight(c) for c in text[pos:])
    return total


def remaining(text: str, limit: int = MAX_WEIGHT) -> int:
    return limit - weighted_length(text)


def fits(text: str, limit: int = MAX_WEIGHT) -> bool:
    return weighted_length(text) <= limit
