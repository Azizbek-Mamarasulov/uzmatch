"""Search strictly first, and only fall back to loose search when nothing matches.

Strict search keeps the apostrophe: ``olma`` and ``oʻlma`` are different
words, so a strict hit must never be widened by a loose pass. Loose search
drops apostrophes, which helps when someone types ``qoqon`` for ``Қўқон``
but would also return ``oʻlma`` for ``olma``. Trying strict first therefore
avoids that ambiguity while still finding apostrophe-less spellings when
there is no exact match. The package defaults are unchanged; this is only
a recipe for applications that want the fallback.
"""

from uzmatch import Match, finditer, search_key


def strict_first(text: str, query: str) -> tuple[str, list[Match]]:
    """Return ``(mode, matches)`` for the first pass that finds anything.

    ``mode`` is ``"strict"``, ``"loose"`` or ``"none"``. A pass is skipped
    when ``search_key`` leaves nothing searchable, so an empty query or a
    query of only apostrophes returns ``("none", [])`` instead of raising
    the ``ValueError`` that ``finditer`` raises for such a query.
    """
    if search_key(query):
        hits = list(finditer(text, query))
        if hits:
            return "strict", hits
    if search_key(query, loose=True):
        hits = list(finditer(text, query, loose=True))
        if hits:
            return "loose", hits
    return "none", []


def main() -> None:
    cases = [
        ("olma oʻlma", "olma"),  # strict hit suppresses the loose fallback
        ("Қўқон", "qoqon"),  # no strict hit, so loose search finds it
        ("olma", ""),  # nothing searchable, must not raise
        ("olma", "'"),  # an apostrophe alone has no loose key
        ("nothing here", "olma"),  # no hit in either pass
    ]
    for text, query in cases:
        mode, hits = strict_first(text, query)
        for hit in hits:
            assert text[hit.start : hit.end] == hit.text
        print(f"{mode:6} query={query!r} -> {[hit.text for hit in hits]}")

    assert strict_first("olma oʻlma", "olma") == ("strict", [Match(0, 4, "olma")])
    mode, hits = strict_first("Қўқон", "qoqon")
    assert mode == "loose"
    assert hits == [Match(0, 5, "Қўқон")]
    assert strict_first("olma", "") == ("none", [])
    assert strict_first("olma", "'") == ("none", [])
    assert strict_first("nothing here", "olma") == ("none", [])


if __name__ == "__main__":
    main()
