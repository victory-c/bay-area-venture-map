"""Shared firm-name normalisation.

Used by the build's seed/scraped dedup and by the EDGAR name lookup. Lives in
its own module so :mod:`scraper.edgar` can use it without a circular import
with :mod:`scraper.build`.
"""

from __future__ import annotations

import re

_DEDUP_SUFFIXES = (
    # Long-form legal suffixes (must come before their shorter prefixes).
    " a delaware limited liability company",
    " a california limited liability company",
    " a delaware limited partnership",
    " a delaware corporation",
    " limited liability company", " limited partnership",
    # Generic descriptors.
    " capital partners", " venture partners", " ventures", " capital",
    " partners", " management", " operations", " holdings", " group",
    " associates", " advisers", " advisors", " fund", " funds",
    " corporation", " corp", " company", " co",
    " llc", " l.l.c.", " lp", " l.p.", " inc", " inc.", " ltd",
)


def dedup_key_from_name(name: str) -> str:
    s = name.lower().replace(".", "")
    s = re.sub(r"\s*\([^)]*\)\s*", " ", s)  # drop parenthetical aliases like "(a16z)"
    s = s.strip(" ,.")
    while True:
        stripped = s
        for suffix in _DEDUP_SUFFIXES:
            if stripped.endswith(suffix):
                stripped = stripped[: -len(suffix)].rstrip(" ,.")
                break
        if stripped == s:
            break
        s = stripped
    return "".join(ch for ch in s if ch.isalnum())
