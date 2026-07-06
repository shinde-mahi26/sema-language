# Sema: Designing an Auditable Bridge Language with Software-Enforced Fairness, Legibility, and Ambiguity Constraints

**The Sema Project Contributors** · Draft v0.2.1 · July 2026 · License: CC0 1.0
Artifacts: specification, data files, and audit tooling at the accompanying repository.

## Abstract

We present **Sema**, a constructed auxiliary ("bridge") language, and **Seli**, its featural writing system, designed under an unusual methodological constraint: every major design claim must be *checkable by software over versioned data files*, not merely asserted in prose. Sema combines (i) a 26-phoneme inventory drawn from the approximate intersection of eight widely spoken reference languages, with strict (C)V(n) phonotactics; (ii) a script whose distinguishing strokes attach only on the right side of each letter, making mirror- and rotation-confusable letter pairs geometrically impossible; (iii) a zero-exception grammar with a machine-validatable **Strict** register for law, medicine, science, and aviation; and (iv) a lexicon governed by two enforced constraints — a ≤25% cap on any donor language family and a ban on "dangerous minimal pairs" (word pairs distinguished solely by a globally confusable phonemic contrast). We describe the audit toolchain and report measured results: the seed lexicon (108 roots) passes with zero violations and a maximum family share of 22.2%; automated legibility testing of the glyph prototypes finds no letter pair exceeding a 0.90 pixel-correlation confusion threshold at a 12×17 stress raster, and no mirror or rotation twin (worst cases 0.894 and 0.577). The audit process itself surfaced five phonotactically illegal words and one unimplemented letter that had survived two rounds of human review, supporting our central methodological claim: language specifications, like software, benefit from continuous integration against a single source of truth. We discuss limitations — all accessibility results are automated proxies pending human trials — and the project's binding ethical charter, including a Mother Tongue Protection Clause that constitutionally restricts Sema to an additive, non-displacing role.

**Keywords:** constructed languages, international auxiliary languages, featural scripts, orthographic depth, dyslexia-aware type design, controlled natural languages, language policy.

## 1. Introduction

International auxiliary language (IAL) projects have a long history — Volapük (1879), Esperanto (1887), Interlingua (1951) — and a consistent pattern of partial success: linguistic designs of real merit, undermined by Euro-centric vocabularies, inherited orthographic flaws, and governance by informal authority. Separately, engineered writing systems such as Hangul demonstrated that *featural* scripts (where glyph shape encodes articulation) can achieve exceptional learnability, and modern work on orthographic depth shows that shallow, regular orthographies (Finnish, Korean) dramatically accelerate decoding acquisition relative to deep ones (English).

Sema's contribution is not primarily a new inventory of linguistic ideas — most individual choices have precedents — but a **methodology**: treating a language specification as a versioned software artifact in which (a) machine-readable data files are the single source of truth, (b) design constraints are executable audits run in continuous integration, and (c) any human-readable document is generated from, and assertion-checked against, the data. We argue this discipline is what most IAL projects lacked, and we present evidence from our own development history that it catches errors human review does not.

Three design goals structure the language itself:

1. **Global pronounceability without ambiguity.** Speakers of the reference set (Hindi, English, Mandarin, Arabic, Spanish, Swahili, Japanese, French) should be able to pronounce any Sema utterance acceptably, and no plausible substitution error should map one word onto another.
2. **A script with confusion designed out**, targeting dyslexic readers, children, low-vision users, low-resolution rendering, and OCR simultaneously.
3. **A bridge, not a replacement.** Displacement of first languages is treated as a failure mode to be constitutionally prevented, not merely discouraged.

## 2. Related work

**Esperanto** demonstrated the viability of a regular agglutinative IAL but retains consonant clusters (*scii*, *kvar*), an accusative case, gender-asymmetric derivation, mirror-confusable Latin letters, and a heavily European lexicon. **Interlingua** optimizes recognizability for Romance-language readers at the cost of neutrality. **Lojban** achieves syntactic unambiguity but at a learnability cost few users bear; Sema's Strict register borrows the goal for high-stakes registers only, leaving everyday speech natural. **Toki Pona** shows the appeal of tiny phonologies and strict phonotactics, which Sema adopts in moderated form (26 phonemes vs. Toki Pona's 14). **Hangul** is the principal inspiration for Seli's featural construction; Seli differs in enforcing a right-side-only rule for distinguishing marks, motivated by the mirror-letter literature in developmental dyslexia (b/d, p/q reversal errors), and in being audited for confusability by rendering-based tests. Controlled natural languages (e.g., ASD-STE100 Simplified Technical English, aviation phraseology) motivate the Strict register's fixed deontic vocabulary and controlled sub-profiles.

## 3. Language design

### 3.1 Phonology
Sema has 5 vowels /a e i o u/ and 21 consonants: 17 **core** (p b t d k g m n f s h tʃ ʃ l ɾ w j) selected by presence (or a near neighbor) in ≥6 of 8 reference languages, and 4 **extended** (z dʒ v ŋ) restricted to loanwords and technical vocabulary. Syllables are (C)V(n); the only coda is /n/ (freely assimilating in place); there are no clusters, diphthongs, tones, or length contrasts; stress is fixed penultimate and non-phonemic. Two safety properties follow: (i) every extended phoneme has a designated core substitution (z→s, dʒ→tʃ, v→w, ŋ→n) that is *guaranteed lossless at the word level* because the lexicon auditor bans any word pair distinguished solely by such a contrast; (ii) the p/b, t/d, k/g voicing contrasts, mandatory in all registers as of v0.2, are similarly protected against slips by the same ban.

### 3.2 The Seli script
Seli is featural. Three full-height base shapes encode place of articulation (labial arch, coronal stem-with-foot, dorsal hook); manner marks (voicing crossbar, nasal loop, fricative slash, affricate compound, approximant wave) attach **only at the top/right** — the *Right-Side Rule*. Vowels are half-height and structurally unlike consonants. The design intent is that no letter has a mirror or rotational twin: reflecting or rotating any glyph yields a shape outside the alphabet. Digits sit on a drawn baseline bar (tally-derived forms), so no digit can be confused with a letter; there is a single case. Every letter is writable in 1–3 strokes (mean 1.96).

### 3.3 Grammar
Word order is fixed SVO with prenominal modifiers and prepositions. Verb roots are invariant; a fixed particle stack (tense *pa/va* > aspect *fin/ho* > mood *mu* > negation *no*) precedes the verb. Plural is a single optional suffix *-ni*; possession is a single linker *su*; polar questions take final *ka*; content-question words are morphologically compositional (*ke-lo* "what-place" = where) and remain in situ. There is no grammatical gender, case, article system, or irregular form. Derivation uses ten regular suffixes; compounds are head-final. The **Strict** register (`#strict`) is a validated subset adding: mandatory copula, explicit part-of-speech marking, one referent per pronoun per clause, a fixed deontic map (musa = obligatory, saka = permitted, musa no = forbidden), defined-term locking, digits-only numerals, and a 300-word aviation sub-profile with mandatory readback.

### 3.4 Lexicon methodology
Roots are sourced across families under a hard quota: no donor family may exceed 25% of the content lexicon (measured per release). The v0.2.1 seed comprises 108 roots (100 core + 8 support) with shares Romance 22.2%, Indic 18.5%, Bantu 16.7%, Semitic 13.0%, Germanic 6.5%, Japonic 6.5%, Hellenic 4.6%, Sinitic 3.7%, others ≤3.7%. The **dangerous-minimal-pair ban** prohibits any two words of equal length differing in exactly one position by a contrast from the set {p/b, t/d, k/g, f/v, s/z, tʃ/dʒ, s/ʃ, l/r, m/n, w/v, b/v, e/i, o/u}. Both constraints, plus phonotactic legality and duplicate detection, are enforced by `lexicon_audit.py`, which exits nonzero on violation and gates continuous integration.

## 4. Method: specification as software

Four data files are the source of truth: `phonemes.json`, `encoding.json` (canonical Private-Use-Area map, keyboard, collation), `roots.csv`, and `grammar_rules.json`. A generator renders all specification tables from these files and asserts cross-file invariants (letter count = phoneme count = 26; root count; quota satisfaction). Glyphs are defined as vector stroke lists in `glyphs.py`, which emits the specimen sheet and runs three rendering-based audits: (A) small-size confusability — glyph pairs rasterized to a 12×17 stress grid and compared by normalized pixel correlation, with 0.90 as the review threshold; (B) mirror/rotation twin detection — each letter's horizontal reflection and 180° rotation compared against all other letters; (C) handwriting robustness — Gaussian jitter applied to stroke vertices before comparison. Audits report letters, digits, and punctuation separately.

## 5. Results

**Lexicon.** The v0.2.1 audit reports 153 words checked (108 content + 45 closed-class): 0 dangerous minimal pairs, 0 duplicates, 0 phonotactic violations, all family quotas satisfied. During development the auditor rejected 8 collisions in earlier drafts (e.g., *tu/du* "you/two", *mama/nama* "mother/name", *kara/kala* "work/time"), all resolved by re-rooting one member from a different donor family.

**Script.** Letters: no pair exceeds 0.90 at the stress raster (worst p~f = 0.897); the labial family (p, b, f, w, v) is the least separated cluster and is flagged for typographic refinement. Mirror test: worst accidental match 0.894 (p→m), below threshold — **no Latin-style mirror pair exists**. Rotation test: worst 0.577. Digits: one flagged pair (5~6 = 0.904), an open item. Under handwriting jitter the worst pair is p~f = 0.95, again labial-concentrated, motivating the v0.3 type-design work.

**Process finding.** The v0.2.1 consistency pass — adding executable phonotactic checks and generation-time assertions — caught defects that two rounds of careful human review had missed: five function/content words with illegal codas present since the first draft (*lerna, resta, mas, nur, por*), one letter (*y*) described in prose but never implemented in the glyph set, and a contradictory Private-Use-Area assignment between two sections of the same document. We take this as direct evidence for the specification-as-software methodology.

## 6. Limitations

1. **All accessibility results are automated proxies.** Pixel correlation is a screening instrument, not a psychophysical measure; claimed benefits for children, dyslexic readers, and low-vision users require controlled human studies (the declared gate before any v1.0 freeze).
2. **The lexicon is a 108-root seed.** Homophone pressure and quota tension will grow with scale; the declared launch gate is a 2,000-root audited dictionary with multi-family review.
3. **Neutrality is asymptotic.** SVO order, decimal numeration, and any root choice privilege someone; the quota minimizes and discloses bias rather than eliminating it.
4. **Adoption is a social problem.** No IAL has achieved mass adoption; Sema's bridge/accessibility/archival positioning is a hypothesis about where auxiliary value is realizable, not a prediction of success.
5. **Encoding is provisional.** PUA codepoints may be renumbered before v1.0; the ASCII round-trip form is canonical for interchange.

## 7. Ethical considerations

Language projects can do harm. Sema's charter therefore contains unamendable provisions: the **Mother Tongue Protection Clause** (Sema may be taught only additively, never as a replacement medium for early literacy; certification is denied to violating programs; converted works must ship with parallel mother-tongue editions), CC0 public-domain status (no rent extraction from a would-be commons), and open governance with published amendment rules. Religious and culture-bound texts are converted only with community review boards and untranslated sacred names. We explicitly disclaim any policy advocacy for making Sema an official or mandatory language anywhere.

## 8. Availability

The full specification (25 sections), the four source-of-truth data files, the audit and generation tooling, and the glyph specimen are released under CC0 1.0 in the accompanying repository. All results in §5 are reproducible with `python tools/lexicon_audit.py` and `python tools/glyphs.py` on Python ≥3.10 with pinned `pillow` and `numpy`.

## References (indicative)

- Blanke, D. *Interlinguistics and Esperanto studies* — surveys of planned-language outcomes.
- Sampson, G. *Writing Systems* — featural classification; Hangul.
- Seymour, P. H. K., Aro, M., & Erskine, J. M. (2003). Foundation literacy acquisition in European orthographies. *British Journal of Psychology* — orthographic depth and decoding speed.
- Dehaene, S. *Reading in the Brain* — mirror generalization and letter-reversal errors.
- Kuhn, T., (2014). A survey and classification of controlled natural languages. *Computational Linguistics* — precedent for the Strict register.
- ICAO Doc 9432 / ASD-STE100 — controlled phraseology in aviation and technical writing.
- Unicode Consortium. *Submitting Character Proposals* — pathway assumed by the encoding roadmap.

*This is a research draft describing a v0.2.1 specification; it has not undergone external peer review.*
