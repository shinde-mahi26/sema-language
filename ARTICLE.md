# I Built a Language You Can Unit-Test

*What happens when you treat a constructed language like a software project — with a single source of truth, executable design rules, and CI that fails your pull request if a new word is too easy to mishear.*

---

## The pitch in one sentence

**Sema** is a constructed "bridge" language with a one-sound-one-symbol script (**Seli**), zero irregular grammar, and — the part I actually care about — **every major design claim is checked by software over versioned data files, not asserted in prose.**

If a contributor adds a word that collides with an existing one, breaks the syllable rules, or pushes any single language family over a 25% share of the vocabulary, **the build fails.** Not a reviewer's opinion. A red X on the pull request.

That's the whole idea: *specification as software.*

## Why bother — haven't we done this before?

We have, and it's a graveyard. Volapük (1879), Esperanto (1887), Interlingua (1951): genuinely clever designs, all hobbled by the same recurring bugs —

- Euro-centric vocabularies that only feel "neutral" if you already speak a European language.
- Inherited orthographic flaws: silent letters, mirror-confusable glyphs (`b`/`d`, `p`/`q`), irregular verbs.
- Governance by informal authority and vibes.

Sema's bet isn't that I have better linguistic taste than Zamenhof. It's that **most of those failures are the kind of thing continuous integration catches** — if you're disciplined enough to make the rules executable.

## Three things designed *out*

**1. Ambiguity in spelling.** One phoneme = one grapheme. No silent letters, no digraphs, no spelling rules. Text-to-speech and spell-check need no exception dictionary, because there are no exceptions. Syllables are strictly `(C)V(n)` — no clusters, no tones, no vowel length. 5 vowels, 21 consonants drawn from the rough *intersection* of eight widely-spoken languages (Hindi, English, Mandarin, Arabic, Spanish, Swahili, Japanese, French).

**2. Mirror confusion in the script.** Every distinguishing stroke in Seli attaches on the **right side** of a letter (the *Right-Side Rule*). Flip or rotate any glyph and you get a non-letter — so the `b`/`d`/`p`/`q` reversal problem that plagues dyslexic and beginning readers is *geometrically impossible*, and I verify it: worst mirror match 0.894, worst rotation 0.577, both under the 0.90 confusion threshold on a pixel-correlation test.

**3. Ambiguity in high-stakes text.** **Sema Strict** is a machine-validatable subset for law, medicine, science, and aviation: mandatory copula, one referent per pronoun, a fixed deontic map (`musa` = must, `saka` = may, `musa no` = must-not), digits-only numbers, and a 300-word aviation profile with mandatory readback.

## A taste

```
mi ama tu.                             I love you.
esa toto yomu kita.                    This child reads a book.
si matara kuru, mini bakia en baita.   If rain comes, we stay home.
santi bi masa aca den gera.            Peace is better than war.
tu su isima bi ke ka.                  What is your name?
```

Grammar in one breath: SVO order; verbs never change (tense/aspect particles go *before* the verb); `no` negates; `ka` ends a question; `-ni` makes plurals; `su` links possession; no gender, no cases, no articles, no irregular anything.

## The part that's actually novel: CI for a language

Four data files are the source of truth — `phonemes.json`, `encoding.json`, `roots.csv`, `grammar_rules.json`. Everything human-readable is *generated* from them. Hand-editing a table in the spec is a bug, not an edit.

Two audits gate every pull request:

- **`lexicon_audit.py`** bans *dangerous minimal pairs* — word pairs that differ only by a globally confusable contrast (`p`/`b`, `l`/`r`, `e`/`i`, …), rejects phonotactically illegal roots, catches duplicates, and enforces the ≤25% family quota. Exit code 1 on any violation.
- **`glyphs.py`** renders the glyphs and runs small-size, mirror, rotation, and handwriting-jitter legibility tests.

Current seed: **108 roots, zero violations**, top family share 22.2% (Romance 22.2% / Indic 18.5% / Bantu 16.7% / Semitic 13.0% / the rest smaller).

### Did it actually catch anything?

Yes — and this is the money quote for the whole methodology. When I turned the prose rules into executable checks, the auditor immediately flagged defects that had **survived two rounds of careful human review**:

- five function/content words with illegal syllable codas, present since the first draft (`lerna`, `resta`, `mas`, `nur`, `por`);
- one letter (`y`) described in the text but never actually implemented in the glyph set;
- a contradictory Private-Use-Area codepoint assignment between two sections of the *same document*.

Human review reads what it expects to see. The build doesn't.

## The ethics aren't an afterthought

A language project can do real harm, so the charter has *unamendable* provisions. The load-bearing one is the **Mother Tongue Protection Clause**: **Sema is a second language for everyone and a first language for no one.** It may be taught only additively, never as a replacement medium for early literacy; converted works must ship with parallel mother-tongue editions. The whole thing is **CC0 public domain** — no rent extraction from a would-be commons.

## What this is *not*

Honesty section, because every project needs one:

- **The accessibility results are automated pixel-level proxies, not human trials.** Studies with children, dyslexic readers, and low-vision users are the declared gate before any v1.0 freeze. I can prove *no letter has a mirror twin*; I cannot yet prove *a child learns it faster*.
- **108 roots is a seed, not a language.** Homophone pressure grows with scale; the launch gate is a 2,000-root audited dictionary.
- **Neutrality is asymptotic.** SVO order, decimal numbers, and every root choice privilege *someone*. The quota minimizes and *discloses* bias; it doesn't erase it.
- Not affiliated with Unicode, ISO, or any government. Not finished. Not trying to be your country's official language — the charter explicitly disclaims that.

## Try it in 60 seconds

Requires Python ≥ 3.10. Fully offline — the tools read `data/`, write `assets/`, and make zero network calls.

```bash
pip install -r requirements.txt
python tools/lexicon_audit.py     # exit 0 = lexicon clean (this is the CI gate)
python tools/generate_tables.py   # regenerate every spec table from data/
python tools/glyphs.py            # render the glyph specimen + legibility audits
```

Add a word by appending a row to `data/roots.csv`, then let the auditor tell you whether the language will accept it.

---

*Sema is a pre-release research draft (v0.2.1). Everything — spec, data, code, glyphs, paper — is CC0 1.0 public domain. Full specification, the academic write-up, and the audit tooling are in the repository. Contributions, and especially adversarial "try to break the auditor" pull requests, are welcome.*
