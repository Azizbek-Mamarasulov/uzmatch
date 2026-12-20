# Contributing to UzMatch

You can write issues in English or Uzbek. A short example of a missed match or a false match is useful even without a patch.

## Show the problem

1. Use invented text. Include both the source and the exact query, preserving apostrophes.
2. Include your Python and UzMatch versions and the options you used.
3. Give the expected substring, its offsets and the actual result. For an ambiguous rule, include a nearby word that should stay distinct.

## Run the tests

With Python 3.10 or newer, run these commands at the repository root.

```sh
python -m unittest discover -s tests -v
python -m examples.catalog
```

For development checks, install Ruff and mypy in a virtual environment.

```sh
python -m pip install ruff mypy
ruff check .
ruff format --check .
mypy --strict uzmatch
```

Please keep each pull request focused. Add a failing example before changing matching behavior. Check that `text[hit.start:hit.end] == hit.text` and document any new option in both guides. Discuss changes to the default search key first, since people may have stored it in a database.
