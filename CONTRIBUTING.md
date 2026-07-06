# Contributing to Sema

Thank you! Sema is CC0 and community-built, but it is a *specification project*: consistency beats creativity. Please read this before opening a PR.

## Golden rule
**`data/` is the source of truth.** Never hand-edit tables in `docs/` or `paper/` — change the data, run the generators, commit both.

```bash
pip install -r requirements.txt
python tools/lexicon_audit.py      # must exit 0
python tools/generate_tables.py    # must print ALL CONSISTENCY ASSERTIONS PASS
python tools/glyphs.py             # if you touched glyph geometry
```

## What you can contribute now (v0.2.x)
- **New roots** (`data/roots.csv`): must pass the auditor (phonotactically legal (C)V(n), no dangerous minimal pair with ANY existing word, family quota ≤25%). In the PR, state the root's source language(s) and why it is cross-culturally recognizable. Offensive or trademarked strings are rejected.
- **Corrections**: typos, contradictions between spec sections, translation-example errors.
- **Tooling**: better audits, converters, fonts, keyboards — new deps need prior discussion.
- **Translations of the spec/README** into other languages (very welcome; keep filenames like `README.hi.md`).

## What is frozen or restricted
Per the governance charter (spec §23): the core phoneme inventory, letter topology and the Right-Side Rule, core grammar, CC0 licensing, ASCII round-trip losslessness, and the **Mother Tongue Protection Clause** are not amendable via PR. Proposals touching extended phonemes, orthography clarifications, or Strict sub-profiles need a linked discussion issue first.

## Style
- Data files: UTF-8, ASCII-fallback spellings for all Sema text.
- Commits: imperative mood, reference the issue. One logical change per PR.
- Be honest in claims: measured results only; label projections as projections.

## Conduct
Be respectful; assume good faith; no harassment. Debates about language design get spirited — critique ideas, not people. Maintainers may close disrespectful threads.
