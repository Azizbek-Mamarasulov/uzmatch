# UzMatch

**Find Uzbek text across Latin and Cyrillic scripts. Highlight the original spelling.**

[Oʻzbekcha qoʻllanma](README.uz.md) · Python 3.10+ · MIT · No runtime dependencies

A customer types `o'zbekiston`. The document says `Ўзбекистон`. UzMatch returns the exact substring and its location, even when one Cyrillic character expands into several Latin characters.

```python
from uzmatch import finditer

text = "Тошкент — Ўзбекистон | O‘zbekiston"
for hit in finditer(text, "o'zbekiston"):
    print(hit.start, hit.end, text[hit.start : hit.end])
```

```text
10 20 Ўзбекистон
23 34 O‘zbekiston
```

## Install

```sh
python -m pip install git+https://github.com/ravshanbek-ds/uzmatch.git
```

Or clone the repository and run `python -m pip install .` in its root. All searches run locally.

## Choose how to match

| Input | Query | Option | Matches |
| --- | --- | --- | --- |
| `Ғиждувон` | `g'ijduvon` | default | `Ғиждувон` |
| `Qo‘qon Қўқон` | `qoqon` | `loose=True` | `Qo‘qon`, `Қўқон` |
| `Тошкентда Toshkent` | `toshkent` | `whole_word=True` | `Toshkent` |
| `olma oʻlma` | `olma` | default | `olma` |

`finditer(text, query, *, loose=False, whole_word=False)` yields non-overlapping `Match(start, end, text)` objects in order. Offsets are Python string indices, with the end excluded. They count Unicode code points, not bytes. An empty search key raises `ValueError` when iteration starts.

For exact lookup in a table, build keys once and keep every original label in each group.

```python
from collections import defaultdict
from uzmatch import search_key

places = defaultdict(list)
for name in ["Qoʻqon", "Қўқон", "Qarshi"]:
    places[search_key(name)].append(name)

assert places[search_key("qo'qon")] == ["Qoʻqon", "Қўқон"]
```

## Search a file

From the repository root, run the example or substitute a UTF-8 file. Omit the file to read standard input.

```sh
uzmatch toshkent examples/places.txt --whole-word
```

```jsonl
{"line": 1, "start": 0, "end": 7, "text": "Тошкент"}
{"line": 2, "start": 13, "end": 21, "text": "Toshkent"}
```

The CLI processes one line at a time. Line numbers start at 1, and offsets start at 0 on each line. Exit codes are 0 for matches, 1 for no matches, and 2 for invalid input. Use `--loose` for queries typed without apostrophes.

## Matching rules and limits

- Matching is literal and case insensitive. Straight, curly and modifier apostrophes share one search key. Latin `oʻ` and `gʻ` remain distinct from `o` and `g` by default. A quote immediately after o or g can be interpreted as a letter mark.
- `loose=True` ignores apostrophes and can merge different words. Keep the source text for display and avoid using these keys as unique identifiers.
- Cyrillic `ш`, `ч`, `ц` map to `sh`, `ch`, `ts`. A match cannot start or end inside a single expanded Cyrillic character. The soft sign is ignored. Initial `е` and `е` after vowels or signs map to `ye`.
- These are search heuristics. Spelling exceptions, suffix removal, typo correction and translation are outside the scope of this release.

## Contribute

Run `python -m unittest discover -s tests -v`. For a new spelling case, include an example with the input, query and expected span. Use invented examples without personal information.

[MIT license](LICENSE)
