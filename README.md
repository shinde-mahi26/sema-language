# Sema — an open, auditable bridge language (draft v0.2.1)

**Sema** is a constructed *bridge language* with a strictly one-sound-one-symbol writing system (**Seli**), a zero-exception grammar, and a lexicon built under enforced fairness and safety constraints. It is designed for cross-cultural communication, accessibility, archiving, and machine processing.

**Sema is a second language for everyone and a first language for no one.** Its charter contains a binding, unamendable [Mother Tongue Protection Clause](docs/sema-spec-v0.2.1.md): no program may use Sema to displace or downgrade any community's first language.

> **Status: pre-release research draft (v0.2.1).** The phonology, script, and grammar are proposals under active review. Nothing here is frozen until v1.0. Do not build production systems on the Private Use Area codepoints yet (see [Encoding stability](#encoding-stability)).

---

## Why another constructed language?

Most writing systems and grammars accumulate irregularity: silent letters, mirror-confusable glyphs (b/d, p/q), irregular verbs, ambiguous modals in contracts. Sema is an experiment in designing those failure classes out *and proving it with software*:

- **One phoneme = one grapheme.** No silent letters, no digraphs, no spelling rules to memorize. Text-to-speech and spell-checking are rule-based with no exception dictionary, because there are no exceptions.
- **Mirror confusion is structurally impossible.** Every distinguishing stroke in the Seli script attaches on the right side of a letter (the *Right-Side Rule*), so flipping or rotating a letter produces a non-letter — verified by automated tests (worst mirror match 0.894, worst rotation 0.577; both below the 0.90 confusion threshold).
- **The lexicon is audited, not curated by vibes.** A CI-enforced auditor bans "dangerous minimal pairs" (word pairs differing only by a globally confusable contrast like p/b, l/r, e/i), rejects phonotactically illegal roots, and enforces a ≤25% cap on any single donor language family. Current seed: 108 roots, 0 violations, Romance 22.2% / Indic 18.5% / Bantu 16.7% / Semitic 13.0% / others smaller.
- **Sema Strict** is a machine-validatable subset for law, medicine, science, aviation, and contracts: mandatory copula, one referent per pronoun, a fixed deontic map (shall/may/must-not), digits-only numbers.
- **Source-of-truth data files.** Every table in the specification is generated from `data/` by `tools/generate_tables.py`. Hand-editing a table in the Markdown is a spec violation; the data is the language.

New here? Start with the reader-friendly writeup: **[ARTICLE.md](ARTICLE.md)**. Want to *say* it? See the **[Pronunciation guide](docs/PRONUNCIATION.md)** — how to pronounce every letter. Full design rationale, grammar, script construction, test results, adoption roadmap, and governance model: **[docs/sema-spec-v0.2.1.md](docs/sema-spec-v0.2.1.md)**. Academic-style summary: **[paper/sema-paper.md](paper/sema-paper.md)**. Quick reference: **[LANGUAGE_RULES.md](LANGUAGE_RULES.md)**.

## A taste of Sema

```
mi ama tu.                          I love you.
esa toto yomu kita.                 This child reads a book.
si matara kuru, mini bakia en baita.  If rain comes, we stay home.
santi bi masa aca den gera.         Peace is better than war.
tu su isima bi ke ka.               What is your name?
```

Grammar in one breath: SVO order; verbs never change (tense/aspect particles *pa/va/fin/ho* go before the verb); *no* negates; *ka* ends a question; *-ni* makes plurals; *su* links possession; no gender, no cases, no articles, no irregular anything.

## Repository layout

```
data/                  SOURCE OF TRUTH (edit these, never the generated tables)
  phonemes.json        26 phonemes, status, difficulty, dangerous contrasts
  encoding.json        canonical PUA map, keyboard, collation, punctuation
  roots.csv            the audited lexicon (108-root seed)
  grammar_rules.json   particles, suffixes, numerals, Strict profile
tools/
  lexicon_audit.py     bans dangerous minimal pairs, checks phonotactics & family quotas (CI gate; exit 1 on violation)
  generate_tables.py   renders the spec's tables from data/ with consistency assertions
  glyphs.py            vector glyph prototypes + automated small-size/mirror/rotation legibility audits
docs/
  sema-spec-v0.2.1.md  the full specification (25 sections, 8 tables)
paper/
  sema-paper.md        academic-style paper (design, methods, measured results, limitations)
assets/                generated: glyph specimen sheet (SVG/PNG), generated_tables.json
LANGUAGE_RULES.md      one-page learner/developer quick reference
```

## Quickstart

Requires Python ≥ 3.10. The tools are **fully offline** — they read `data/`, write to `assets/`, and make no network calls.

```bash
pip install -r requirements.txt   # pillow + numpy, pinned; nothing else
python tools/lexicon_audit.py     # exit 0 = lexicon clean (CI gate)
python tools/generate_tables.py   # regenerate spec tables + machine-readable JSON
python tools/glyphs.py            # render glyph specimen + run legibility audits
```

The GitHub Actions workflow (`.github/workflows/audit.yml`) runs the first two on every push and pull request. **A PR that adds a root which collides with an existing one, breaks phonotactics, or pushes a language family over quota will fail CI automatically.**

## Contributing a word (the short version)

1. Add a row to `data/roots.csv` (root, gloss, family, pos, tier).
2. Run `python tools/lexicon_audit.py` — it must exit 0.
3. Run `python tools/generate_tables.py` and commit the regenerated outputs.
4. Open a PR explaining the root's cross-family sourcing.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full rules (including what can never change, per the governance charter).

## Encoding stability

Seli glyphs currently live in the Unicode **Private Use Area** (letters U+E101–U+E11A in collation order, digits U+E120–E129, punctuation U+E130–E137), with a lossless 1:1 ASCII fallback (`a–z`; `c`=ch, `x`=sh, `q`=ng, `v`=extended /v/). **The ASCII form is the canonical storage format** until a formal Unicode proposal matures. PUA codepoints may still be renumbered before the v1.0 freeze; after v1.0 they are permanent. Interchange data should use the ASCII form.

## Security & trust posture

- **No secrets, no telemetry, no network.** The scripts never fetch, upload, or execute remote content. Dependencies are limited to `pillow` and `numpy`, pinned in `requirements.txt`.
- **SVG safety:** `assets/seli-specimen.svg` is generated from static path data only — no `<script>`, no external references, no event handlers. Regenerate it yourself from `tools/glyphs.py` rather than trusting a downloaded copy.
- **Data poisoning is the main threat model** for a language project: a malicious "vocabulary contribution" could smuggle in confusable or offensive roots. The CI auditor is the technical control; human review of meaning/sourcing is the social one. Lexicon PRs require maintainer review even when CI passes.
- Report vulnerabilities via [SECURITY.md](SECURITY.md) — please use private disclosure, not public issues.

## What this project is *not*

- Not a replacement for any natural language (charter-level rule).
- Not affiliated with the Unicode Consortium, ISO, or any government.
- Not finished: the accessibility results in the spec are **automated pixel-level proxies**, not human trials. Studies with children, dyslexic readers, and low-vision users are the gate before any v1.0 freeze — see the spec's roadmap.

## License

Everything in this repository — specification, data, code, glyphs, paper — is dedicated to the public domain under **[CC0 1.0](LICENSE)**. Attribution is appreciated but not required. See [CITATION.cff](CITATION.cff) for citing the project.

## Versioning

Semantic spec versioning: v0.x drafts may change anything; v1.0 freezes the charter items (phoneme inventory, letter topology, core grammar, Right-Side Rule, Mother Tongue Protection Clause, CC0 status, ASCII round-trip losslessness). See `docs/sema-spec-v0.2.1.md` §23 and [CHANGELOG.md](CHANGELOG.md).
