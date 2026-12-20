---
name: Report a matching problem
about: Share an unexpected result in English or Uzbek
---

**Source text and query / Matn va so‘rov**

Use invented examples without personal information. Preserve the exact spelling.

```python
from uzmatch import finditer

print(list(finditer("...", "...", loose=False, whole_word=False)))
```

**Expected / Kutilgan natija**

**Actual / Haqiqiy natija**

**Versions**

Please include the output of `python --version` and `uzmatch --version`.
