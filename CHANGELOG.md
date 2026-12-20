# Changelog

## 0.2.0

- Add `highlight_html()` for displaying matches in plain text on web pages.
- Add type information for editors, a SQLite example and a runnable notebook.
- Keep the same search key for combined and decomposed Cyrillic letters before `е`. Rebuild stored keys if your data includes decomposed `й` followed by `е`.
- Read UTF-8 input with an optional byte order mark from pipes as well as files.
- Add `uzmatch --version` and reduce memory used to track source positions.

## 0.1.0

- Introduce `search_key()`, `finditer()`, original text offsets and a JSON Lines command-line interface.
