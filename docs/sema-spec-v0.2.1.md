# SEMA — A Global Constructed Language
## Complete Design Specification, Draft v0.2.1
**Language name:** Sema (from the Greek *sēma*, "sign/meaning" — pronounceable in every major language)
**Script name:** Seli ("sign-line")
**Status:** Draft v0.2.1 (consistency patch) — incorporates the ten v0.1→v0.2 review directives (see §0 Changelog). Sema is a **bridge language**: an auxiliary layer for cross-cultural communication, archiving, accessibility, and machine processing. It is explicitly NOT a replacement for any mother tongue (§2.0, §23.1).

---

## 1. Executive Summary

Sema is a constructed **bridge language** — a second language for everyone, a first language for no one — with 26 letters (22 core + 4 extended), a strict one-sound-one-symbol writing system (Seli script), a fully regular grammar with zero irregular verbs, and a vocabulary built from cross-family international roots (Romance, Indic, Arabic, Sinitic, Bantu, Germanic, Japanese) adapted to a simple syllable shape — (C)V(n) — that speakers of Hindi, English, Mandarin, Arabic, Spanish, Swahili, and Japanese can all pronounce.

Key numbers:
- 5 vowels, 17 core consonants, 4 extended consonants (z, j, v, ŋ) = 26 letters.
- 10 digit glyphs, 8 punctuation marks.
- Syllable shape: (C)V(n). No consonant clusters. No tones. No vowel length. Stress is automatic (penultimate syllable) and never changes meaning.
- Grammar: SVO word order, isolating particles for tense/aspect/mood, one plural marker, one possessive linker, one question particle, one negator. Zero exceptions by design.
- Script: featural (Hangul-inspired construction, original shapes). Letters are built from 3 place-of-articulation base shapes + manner marks attached **only on the right side**, which structurally eliminates mirror-image pairs (the b/d, p/q problem cannot occur).
- Digital plan: Unicode Private Use Area (U+E100–U+E17F) now, formal Unicode proposal later, with a lossless 1:1 ASCII transliteration that is the canonical storage format until Unicode acceptance.

This document contains the full sound inventory, glyph construction rules, grammar, the first 100 roots, 25 example sentences, 5 translated paragraphs, keyboard layouts, encoding tables, an accessibility audit, a literature-conversion system, an adoption roadmap, a governance model, and machine-readable tables.


---

## 0. Changelog v0.1 → v0.2

This draft applies ten review directives. Each is traceable to a section:

1. **Mother Tongue Protection Clause** added — §2.0 (binding charter rule, §23.1).
2. **Sema Strict** profile added for law, medicine, science, aviation, governance, and contracts — §11.16.
3. **/v/ added as an optional extended sound** (4th extended letter) — §4.2, Table 1, Table 3.
4. **p→b latitude removed** — the p/b contrast is now mandatory in every register and examinable in Sema Strict — §4.2.
5. **Dangerous minimal-pair ban** enforced by software on the first 5,000 roots — §13.5 (audit run: 0 violations remaining).
6. **Glyph descriptions → actual font prototypes** — §6.0, rendered specimen sheet (`seli-specimen.svg/.png`).
7. **Child / dyslexia / low-vision / handwriting tests run** — §17.1 (measured results, not assertions).
8. **First-100 roots audited and rebalanced** — Romance share cut from ~70% to 23% — §13.2.
9. **2,000-root core dictionary** required before public launch — §13.6 (build plan + schema).
10. **Bridge-language positioning** made explicit throughout — title, §2.0, §23.1.

---

## 2.0 Mother Tongue Protection Clause (Binding)

Sema is designed as a **bridge**, not a bulldozer. The following is a charter rule that cannot be amended (see §23.1):

> **No institution may use Sema to displace, downgrade, or forbid a learner's mother tongue.** Sema is to be taught only as an *additional* language. Sema curricula, certifications, and adoption agreements must (a) be paired with mother-tongue instruction, (b) never make Sema the sole medium of a child's early literacy, and (c) commit funding to documenting and digitizing endangered languages they touch. The Sema Open Council will refuse certification to any program that violates this clause, and the public corpus must include parallel mother-tongue editions wherever a work is converted into Sema.

Rationale: history shows auxiliary and colonial languages eroding local ones. A bridge language earns trust only if it provably protects what it connects. Sema's value proposition is *interoperability*, which is undermined, not helped, by monolingualism. This clause makes the protective intent legally and operationally concrete rather than rhetorical.

## 2. Design Philosophy

1. **Phonemic honesty.** Writing is a recording of speech. If you can say it, you can spell it; if you can read it, you can say it. There is exactly one way to write any word and one way to pronounce any spelling.
2. **The intersection, not the union.** Sema's core sounds are the rough intersection of the phoneme inventories of the world's largest languages, not the union. We exclude sounds that any major speaker community systematically struggles with (English "th", French "r", Arabic pharyngeals, click consonants, tones).
3. **Regularity over brevity.** A slightly longer regular word beats a short irregular one. Memorization load is the enemy; pattern is the friend.
4. **Right-side rule.** All distinguishing strokes in the script attach to the right of the base shape. Mirror confusion becomes geometrically impossible.
5. **Digital-first.** Every design decision is checked against typing, sorting, searching, tokenizing, speech synthesis, and OCR before it is checked against aesthetics.
6. **Cultural neutrality by distribution.** No single language family contributes more than ~25% of core roots. Donor families: Romance, Indo-Aryan, Arabic/Semitic, Bantu, Sinitic/Japonic, Germanic.
7. **Stable core, open edge.** Phonology and core grammar are frozen at v1.0. Vocabulary grows forever through a public, versioned process.

---

## 3. Core Principles (Normative Rules)

R1. One phoneme = one grapheme; one grapheme = one phoneme. No exceptions, ever.
R2. No silent letters. No digraphs in the native script (the ASCII fallback uses only single letters too).
R3. Syllable = (C)V(n): optional consonant onset, one vowel, optional final /n/. No clusters, no diphthongs (adjacent vowels are separate syllables: *dunia* = dua-ni-a).
R4. Stress always falls on the penultimate syllable of a word (the only syllable of a one-syllable word). Stress never distinguishes meaning.
R5. No tone, no phonemic vowel length, no grammatical gender, no noun cases, no articles, no irregular forms.
R6. Words end only in a vowel or /n/.
R7. Modifiers always precede the word they modify. Particles always precede the verb (except the question particle *ka* and politeness particle *po*, which end the sentence).
R8. Borrowed words must be re-spelled into the (C)V(n) shape using the adaptation table in §13.4. Original names may be quoted unadapted in Latin script inside « » marks.

---

## 4. Phonology

### 4.1 Vowels (5)

The classic five-vowel system /a e i o u/ is the most common vowel system on Earth (Spanish, Swahili, Japanese, Modern Greek, Hawaiian, and the careful-speech systems of Hindi and Arabic map onto it cleanly). Mandarin and English speakers can approximate all five trivially. Each vowel is always pure (no gliding), always short-to-medium length.

### 4.2 Consonants (17 core + 4 extended)

Selection rule: a consonant enters the core set only if it exists, or has a near-identical neighbor, in at least 6 of the 8 reference languages (Hindi, English, Mandarin, Arabic, Spanish, Swahili, Japanese, French).

Core: p, b, t, d, k, g, m, n, f, s, h, c /tʃ/, x /ʃ/, l, r (tap), w, y /j/.
Extended (used in borrowed words and technical vocabulary only): z /z/, j /dʒ/, **v /v/ (NEW in v0.2, optional)**, q /ŋ/. Speakers who lack /v/ may always substitute /w/ — the lexicon-collision auditor guarantees no core word ever hinges on the v/w contrast, so the substitution is safe by construction.

Notes on hard cases:
- /r/ is defined as a single tap [ɾ] (as in Spanish *pero*, Hindi र, Japanese ら). English approximant [ɹ] and French [ʁ] are accepted regional accents — they never collide with another phoneme because Sema has no second rhotic.
- /v/ is **excluded** (Hindi merges v/w; Spanish merges b/v; Japanese lacks it). Loanword /v/ → **w** or **b** (see Table 3).
- /θ, ð/ ("th") excluded → **t / d**.
- /ʒ/ excluded → **j** (extended) or **x**.
- /ŋ/ (q) is extended because word-initial [ŋ] is hard for most non-Bantu/non-Sinitic speakers; in core words, final nasal is always written **n** and may be pronounced [n], [m], or [ŋ] by assimilation — this variation is allophonic and never changes spelling or meaning.

### Table 1: Sound Inventory (generated from `data/phonemes.json` — do not hand-edit)

| Sound ID | ASCII | IPA | Simple Sound | Example | Difficulty | Status | Reason |
|---|---|---|---|---|---|---|---|
| V01 | a | a | ah | Spanish casa, Hindi kal | easy | core | universal |
| V02 | e | e | eh | Spanish mesa, French ete | easy | core | universal |
| V03 | i | i | ee | English see, Hindi ii | easy | core | universal |
| V04 | o | o | oh | Spanish no, Swahili moto | easy | core | universal |
| V05 | u | u | oo | English food, Japanese u | easy | core | universal |
| C01 | p | p | p | spin; Hindi pa | easy | core | universal stop; p/b contrast mandatory in all registers (v0.2) |
| C02 | b | b | b | ball; Arabic ba | easy | core | universal |
| C03 | t | t | t | stop; Spanish tres | easy | core | universal |
| C04 | d | d | d | day; Hindi da | easy | core | universal |
| C05 | k | k | k | sky; Arabic kaf | easy | core | universal |
| C06 | g | g | g | go; Swahili gani | easy | core | near-universal |
| C07 | m | m | m | mother | easy | core | universal |
| C08 | n | n | n | no | easy | core | universal; only legal coda |
| C09 | f | f | f | fan; Arabic fa | easy | core | near-universal |
| C10 | s | s | s | sun | easy | core | universal |
| C11 | h | h | h | house; Hindi ha | easy-med | core | widespread; never contrastive finally |
| C12 | c | tʃ | ch | church; Hindi cha; Spanish chico | easy | core | present in 7/8 reference languages |
| C13 | x | ʃ | sh | ship; Hindi sha; Mandarin sh/x | easy-med | core | present in 7/8 |
| C14 | l | l | l | love | easy | core | universal; l/r minimal pairs banned in lexicon |
| C15 | r | ɾ | tapped r | Spanish pero; Hindi ra | medium | core | single rhotic slot; any r-quality accepted |
| C16 | w | w | w | water; Hindi va/wa | easy | core | universal glide |
| C17 | y | j | y | yes; Hindi ya | easy | core | universal glide |
| X01 | z | z | z | zoo; Hindi za | medium | extended | science/loans; [s] substitution safe (s/z pairs banned) |
| X02 | j | dʒ | j | jam; Hindi ja; Swahili jambo | medium | extended | very common in loans/names |
| X03 | v | v | v | voice; French vie | medium | extended | added v0.2 for name/loan fidelity; [w] substitution always safe (v/w, b/v, f/v pairs banned) |
| X04 | q | ŋ | ng | sing; Mandarin final -ng | medium | extended | loans and precise transcription |

### 4.3 Phonotactics summary
- Legal syllables: V, VN, CV, CVN (e.g., *a, an, ka, kan*).
- Maximum word length recommendation: 5 syllables for roots, unlimited for transparent compounds.
- Hiatus (vowel sequences) is legal and syllabified vowel-by-vowel: *dunia* → dua-ní-a... correction: stress rule applies to the whole word → dua-NI-a.
- Minimal pairs are permitted (e.g., *kala* "time" vs *kalama* "pen") — this is normal in all languages; what is banned is two spellings for one sound or two sounds for one spelling.

---

## 5. Character Inventory

**Essential core (27):** 5 vowels + 17 consonants + 5 core punctuation (word space, sentence bar ⟍ "danda-line", comma-tick, question mark, quote brackets « »).
**Extended (4):** z, j, v, q letters.
**Digits (10):** 0–9 in Seli digit forms (Arabic numerals 0–9 are the permanent fallback and always legal).
**Technical (4):** decimal point, minus, math is otherwise inherited unchanged from international notation (×, ÷, =, %, units, SI symbols) — reinventing mathematics notation was rejected as harmful to science compatibility.
**Optional borrowed-word device (1):** the quote brackets « » mark unadapted foreign text (Latin or any script) embedded in Sema text.
**Deprecated/rejected:** no uppercase/lowercase distinction (one case only — halves the learning load and removes I/l ambiguity class); no ligatures; no diacritics.

---

## 6. Glyph Design (Seli Script)

### 6.0 Font prototypes (v0.2)

The v0.1 glyphs were prose descriptions; v0.2 turns them into **actual vector prototypes**. Each letter is defined as a list of strokes on a 100×140 unit em (baseline y=120; consonants full-height from y≈20; vowels confined to the x-height band y=60–120). A generator script (`glyphs.py`, shipped with the spec; writes next to itself, path-portable) emits a specimen sheet (`seli-specimen.svg` / `.png`) and feeds the automated legibility audit in §17.1 (v0.2.1: audits are reported separately for letters, digits, and punctuation, and the previously missing *y* glyph was implemented — high right wave on the coronal stem). These are engineering prototypes on a fixed grid — a type designer will refine curves and spacing within the same topology and constraints (the Right-Side Rule, stroke budget, vowel/consonant size split must be preserved).

Seli is **featural**: a letter's shape tells you how to pronounce it, like Hangul, but with original shapes engineered against the confusion rules in the brief.

### 6.1 Construction system

**Three full-height base shapes encode place of articulation:**
- **Labial base (lips):** an arch — two strokes meeting in a rounded top, legs slightly splayed (like a wide ∩ with flat feet). Used by p, b, m, f, w.
- **Coronal base (tongue tip):** a vertical stem with a short horizontal **foot extending right** at the baseline (an L whose corner is softened). Used by t, d, n, s, c, x, l, r, z, j.
- **Dorsal/glottal base (back of mouth/throat):** a tall stroke that curves **rightward at the top** into a hook (a cane facing right). Used by k, g, h, q.

**Manner marks attach ONLY at the top-right of the base** (the Right-Side Rule). They are full strokes, never dots:
- plain base = voiceless stop (p, t, k)
- horizontal crossbar through the upper third = voiced stop (b, d, g)
- small closed loop at top-right = nasal (m, n, q)
- diagonal slash falling right = fricative (f, s, h; on coronal also x with a doubled slash; z = s-form + crossbar)
- crossbar + slash = affricate (c; j = c-form + crossbar... j = affricate + voice loop variant — see table)
- wave/tilde at top-right = approximant (w on labial, y = coronal stem + high right wave (see Table 2), l = coronal + low right wave, r = coronal + single right tick at mid-height)

**Vowels are half-height (x-height) and structurally unlike consonants** (no full-height stems), so a vowel can never be mistaken for a consonant even in bad handwriting:
- **a** — single horizontal bar. 1 stroke.
- **e** — horizontal bar with a short downward tick at its right end. 2 strokes.
- **i** — short vertical bar with a rightward top-hook (the hook prevents any l/1/| confusion; no other character is a plain short vertical). 1 stroke.
- **o** — closed circle. 1 stroke. (Digit zero is a different shape; see §10.)
- **u** — upward-open cup **with a center vertical tick inside** (the tick prevents rotational confusion with the labial arch). 2 strokes.

### 6.2 Why confusion is structurally impossible
1. **No mirror pairs:** every distinguishing mark is on the right. A left-marked letter does not exist, so reversing a letter produces a non-letter, not a different letter (unlike b↔d).
2. **No rotation pairs:** the three bases are asymmetric under 180° rotation (arch has flat feet, stem has a right foot, hook curls right); the u-tick and i-hook break the remaining vowel symmetries.
3. **No dot-only distinctions:** the smallest distinguishing element is a loop or slash spanning ≥⅓ of letter height.
4. **Vowel/consonant size dichotomy** gives words a distinctive rhythm (tall-short-tall…) that aids dyslexic readers and low-res rendering.
5. Stroke budget: every letter is 1–3 strokes; median 2.

### Table 2: Character Inventory

| Char (fallback) | Name | Sound | IPA | Strokes | Construction | Confusion Risk & Why Safe |
|---|---|---|---|---|---|---|
| a | a | ah | a | 1 | low horizontal bar | only plain low bar in system |
| e | e | eh | e | 2 | low bar + right down-tick | tick is ⅓-height, right-side |
| i | i | ee | i | 1 | short vertical + top right-hook | hook distinguishes from any stem |
| o | o | oh | o | 1 | small circle | digit 0 has a crossbar; letters have none |
| u | u | oo | u | 2 | up-cup + inner tick | tick kills rotation vs labial arch |
| p | pa | p | p | 2 | labial arch, plain | unique: only plain arch |
| b | ba | b | b | 3 | arch + upper crossbar | crossbar large; no left-variant exists |
| m | ma | m | m | 3 | arch + top-right loop | loop ≠ crossbar ≠ slash at a glance |
| f | fa | f | f | 3 | arch + right falling slash | slash crosses arch shoulder |
| w | wa | w | w | 3 | arch + top-right wave | wave is the only curved mark |
| t | ta | t | t | 2 | stem with right foot, plain | only plain footed stem |
| d | da | d | d | 3 | footed stem + crossbar | right-side crossbar; no mirror partner |
| n | na | n | n | 3 | footed stem + loop | loop closed, ≥⅓ height |
| s | sa | s | s | 3 | footed stem + slash | — |
| c | ca | ch | tʃ | 3 | footed stem + crossbar+slash fused (Z-mark) | composite mark visibly larger |
| x | xa | sh | ʃ | 3 | footed stem + double slash | double slash reads as "long s-mark" |
| l | la | l | l | 3 | footed stem + low right wave | wave at *bottom* right (only letter marked low) |
| r | ra | r (tap) | ɾ | 2 | footed stem + mid right tick | tick at mid-height, unique position |
| k | ka | k | k | 1 | right-hook cane, plain | only plain cane |
| g | ga | g | g | 2 | cane + crossbar | — |
| h | ha | h | h | 2 | cane + slash | — |
| y | ya | y | j | 2 | footed stem + HIGH right wave | wave position (high) vs la (low); base differs from wa (arch) |
| z (ext) | za | z | z | 4 | s-form + crossbar | extended; rare |
| j (ext) | ja | j | dʒ | 4 | c-form + loop | extended; rare |
| v (ext) | va | v | v | 3 | arch + slash + low crossbar | extended; f-form + voicing bar; w-substitution always safe |
| q (ext) | qa | ng | ŋ | 3 | cane + loop | extended; rare |

*(Print form: as above with uniform stroke weight. Handwriting form: same topology, ticks may lengthen. Monospace/code form: all letters fit one em-square; vowels centered at x-height. Final shapes to be drawn by the font team within these constraints.)*

---

## 7. Character Count Justification

Why exactly 26 letters?
- **5 vowels:** the global statistical optimum; adding /ə/ or length doubles learner error rates for marginal expressive gain (rejected).
- **17 core consonants:** every consonant present in ≥6 of 8 reference languages and contributing high functional load. Dropping any one (say /x/ "sh") collapses thousands of natural loanwords; adding any one (say /v/) creates systematic confusion for >1.5 billion speakers.
- **4 extended:** z, j, v, q rescue international scientific and proper-noun fidelity (*zinka, jirafa, oqstrom* etc.) without burdening the core curriculum — children learn 22 letters first, the 4 extras in week three.
- **Digits 10, punctuation 8:** see §9–10.
- Result: a child's complete first alphabet is **22 symbols** — smaller than English (26 letters × 2 cases = 52 forms) by a factor of ~2.4, and with zero spelling rules to memorize afterward.

### Table 3: Rejected Sounds

| Sound | Reason Rejected | Borrowed-Word Handling |
|---|---|---|
| v (core status) | Hindi v/w merger; Spanish b/v merger; Japanese lacks it — too risky for CORE words | promoted to EXTENDED letter in v0.2: loans may keep v (*vidio*); /w/ substitution always permitted and never ambiguous |
| θ / ð (th) | Rare globally; hard for 7/8 references | → t / d: *theory* → *teori-a* |
| ʒ | Rare initial; merges easily | → j or x: *vision* → *wijon* |
| ɻ/ʁ/r-variants | One rhotic slot only | all map to r |
| x/χ (kh), ʕ, ħ, q (uvular) | Pharyngeals/uvulars very hard outside Semitic | → k or h: *Khalid* → *Halid* or quoted «Khalid» |
| Retroflex series (ʈ ɖ ɳ) | Hard outside South Asia | → t d n |
| Aspiration contrast (pʰ vs p) | Doubles stop inventory; hard for Romance/Bantu | ignored: pʰ → p |
| Tones | Catastrophic for most learners; breaks singing/whisper/text-to-speech simplicity | tonal-language names transcribed segmentally; tone noted in footnote if critical |
| Clicks | Extremely localized | → k + footnote, or quoted original |
| Vowel length / nasal vowels | Ambiguity source | long → same vowel; nasal V → V + n |

---

## 8. Writing Direction

Left-to-right, horizontal, with spaces between words. Rationale: matches the dominant direction of digital infrastructure, programming, mathematics, and the majority of current global text; vertical and RTL renderings are *permitted* typographic variants (the script's letters are direction-neutral in encoding), but LTR is normative for v1.0.

---

## 9. Punctuation

| Mark | Form | Function | ASCII fallback |
|---|---|---|---|
| word space | space | word boundary (mandatory, the primary tokenizer) | space |
| sentence bar | full-height vertical bar with foot (danda-like, distinct from letter i by height & foot) | end of statement | . |
| comma-tick | low left-falling tick | pause/clause | , |
| question mark | standard ? (redundant with particle *ka*; kept for scanning) | question | ? |
| exclaim | standard ! | emphasis/command | ! |
| quote brackets | « » | unadapted foreign text & verbatim quotes | " " |
| hyphen-joiner | short mid bar | optional compound clarity (see §12) | - |
| ellipsis | three low ticks | trailing speech | ... |

No capital letters exist; sentence start is marked by the preceding sentence bar + space, and proper names carry the name-prefix particle *na'*... **rejected** — instead, proper nouns are simply preceded by zero marking; context and the closed grammar make them recoverable, and OCR/NLP use the dictionary. (Decision logged as amendable, see Table 8.)

---

## 10. Numbers

Decimal, positional, exactly like international usage. Seli digit glyphs are built on a shared baseline bar so **no digit can be confused with any letter** (letters never sit on a drawn bar). Digit zero = bar + small circle **with crossbar** (so ≠ letter o). Arabic numerals 0–9 remain forever-legal fallbacks.

Number words (fully regular):
nula 0, un 1, dua 2, san 3, fo 4, lima 5, sita 6, seti 7, oto 8, nina 9, deka 10, sento 100, kilo 1000, miliona 10⁶.
Composition is strictly positional and transparent: 11 = *deka-un*, 25 = *dua-deka-lima*, 347 = *san-sento-fo-deka-seti*. Ordinals: suffix **-ena** (*un-ena* = first). Fractions: *X sur Y* (3 sur 4 = ¾).

---

## 11. Grammar

### 11.1 Overview
Sema grammar is **isolating with transparent agglutination**: meaning is carried by invariant roots, a small closed set of particles, and a small set of always-regular suffixes. Nothing inflects irregularly because nothing inflects at all — markers are added, never fused or changed.

### 11.2 Word order
Fixed **SVO**. Modifiers (adjectives, numerals, demonstratives, possessors) **precede** their noun. Adverbs precede the verb (or sentence-initially for scope over the whole sentence). Prepositions precede nouns.

> *esa miki toto kula aca roti* — this small child eats good bread.

### 11.3 Pronouns (gender-neutral)
mi (I), tu (you), li (he/she/it — one third person), and plurals by the regular plural suffix: mini (we), tuni (you-pl), lini (they). Reflexive: *sela*. Indefinite "one/people": *huma* used generically.

### 11.4 Nouns
No gender, no case, no articles. Plural: suffix **-ni** (*baita* house → *baitani* houses). Plural is **optional when a numeral or quantifier already shows number** (*dua baita* = two houses). Definiteness, when truly needed: demonstratives *esa* (this) / *osa* (that).

### 11.5 Verbs — tense, aspect, mood (the particle stack)
Verb roots never change. Pre-verbal particles, always in the fixed order **TENSE > ASPECT > MOOD-modal > (no) > VERB**:

| Slot | Particle | Meaning |
|---|---|---|
| Tense | (none) | present/general |
| | **pa** | past |
| | **va** | future |
| Aspect | **fin** | completed/perfect |
| | **ho** | ongoing/progressive |
| Mood/modal | **mu** | would (conditional) |
| | **su-mu** — rejected; modal verbs are full verbs: *saka* can, *musa* must, *taka* want | |
| Negation | **no** | not (always immediately before the verb complex it negates) |

Examples: *mi kula* I eat; *mi pa kula* I ate; *mi va kula* I will eat; *mi pa fin kula* I had eaten; *mi va ho kula* I will be eating; *mi mu kula* I would eat; *mi no kula* I don't eat; *mi pa no kula* I didn't eat.

### 11.6 Copula
**bi**: *mi bi matean* (I am a learner). Omittable in headlines/poetry; mandatory in legal register.

### 11.7 Questions
Yes/no: sentence-final particle **ka**. *tu kula ka* — do you eat?
Content questions: compositional ke-words **in place** (no movement): **ke** what, **ke-huma** who, **ke-lo** where (ke+place), **ke-kala** when (ke+time), **ke-mo** how, **ke-pora** why. *tu mira ke-huma ka* — whom do you see?

### 11.8 Negation
Only **no**, only before what it negates. *no huma kuru* (nobody comes) vs *huma no kuru* (the person doesn't come). One negation per clause; double negatives are ungrammatical.

### 11.9 Possession
Linker **su**: POSSESSOR **su** POSSESSED. *mi su baita* my house; *toto su mama su kita* the child's mother's book (left-to-right nesting, unambiguous).

### 11.10 Comparison
**masa X den Y** (more X than Y), **mena X den Y** (less), **tana X kon Y** (as X as Y), superlative **masa-de**: *li bi masa-de haraka* (he is the fastest).

### 11.11 Conditionals
**si** clause first, then result; counterfactual adds *mu*: *si pluva kuru, mi bakia en baita* (if rain comes, I stay home); *si pluva pa kuru, mi mu pa bakia* (if rain had come, I would have stayed).

### 11.12 Passive
Particle **ve** before the verb; agent (optional) with *de*: *baita ve fana de huma-ni* — the house is built by people. (Active voice is preferred in plain style; legal register may require *ve* for obligation-neutral phrasing.)

### 11.13 Commands & requests
Particle **ye** before the verb, subject optional: *ye kuru!* come!; softened with politeness particle **po** at sentence end: *ye kuru po* — please come.

### 11.14 Politeness & register
One optional final particle **po** marks polite/formal register. There is no T-V pronoun distinction (no tu/vous problem). Formality is otherwise lexical (choice of words), never grammatical.

### 11.15 Precision devices (law & science)
- Scope brackets in speech: *de... a...* ranges; *peke* = only (placed immediately before what it limits).
- Defined-term marker: in legal texts, a defined term is introduced as *X, kon nomo «X»* and thereafter always identical — no synonyms rule.
- Obligation scale (fixed legal meanings): *musa* = shall/must, *saka* = may, *no saka* = must not, *debe-rejected* → use *musa no* = is required not to. Each maps 1:1 to deontic logic operators.


### 11.16 Sema Strict (high-stakes profile)

**Sema Strict** is a restricted, validator-enforced profile of the same language for domains where ambiguity is dangerous: **law, medicine, science, aviation, governance, and contracts.** It adds no new grammar — it *removes options* so that a sentence has exactly one parse. A document declares itself Strict with a header token `#strict` and is then checked by the Strict validator (a deliverable of the roadmap).

Strict rules (all machine-checkable):
1. **Copula mandatory** — *bi* may never be omitted.
2. **No zero-derivation** — every word's part of speech must be marked by its derivational suffix (a noun used as a verb must take an explicit verbal form); the validator rejects bare ambiguous roots.
3. **One referent per pronoun per clause** — *li/lini* must resolve to exactly one antecedent or be replaced by the noun; otherwise rejected.
4. **No idioms, no metaphor, no ellipsis.** Plain compositional meaning only.
5. **Fixed deontic vocabulary** mapping 1:1 to logic operators: *musa* = shall/obligatory (□), *saka* = may/permitted (◇), *musa no* = must-not/forbidden (□¬), *no musa* = not-required (¬□). Each term may carry its «source» on first use.
6. **Defined-term lock** — a term introduced as *X, kon isima «X»* must thereafter appear identically; synonyms are rejected.
7. **Quantifier scope is left-to-right and explicit** — *omni* (all), *un-some* → *kela*… (*kela* = some, *nula-de* = none); scope follows surface order, and *peke* (only) binds the immediately following constituent.
8. **Numbers are written in digits with units**, never spelled, in Strict (avoids spelled-number ambiguity).
9. **No politeness particle, no imperative softening** — Strict is register-flat.
10. **Aviation sub-profile (Sema-Air):** a fixed 300-word controlled vocabulary, mandatory readback particle *ridi* (read-back), and the spelling alphabet uses the 26 Seli letter-names (pa, ba, ma…) as its phonetic alphabet — each is already maximally distinct by the §17.1 audit.

Strict documents are a strict subset: any Strict text is valid ordinary Sema, but not vice-versa. This lets a contract, a dosage instruction, or a clearance be read by an ordinary speaker yet parsed unambiguously by a machine.

| Strict domain | Key added constraint | Failure it prevents |
|---|---|---|
| Law / contracts | defined-term lock, deontic map, one-referent pronouns | "shall/may" slippage, dangling "it/they" |
| Medicine | digits+units only, no zero-derivation, no abbreviation | dose/route ambiguity |
| Science | unit freeze, explicit POS, no metaphor | term drift |
| Aviation (Sema-Air) | 300-word controlled vocab, *ridi* readback, letter-name spelling | mishearing, callsign confusion |
| Governance | copula mandatory, scope explicit, no ellipsis | unparseable statute clauses |

### Table 4: Grammar Rules (summary)

| Feature | Rule | Example | Reason |
|---|---|---|---|
| Word order | SVO, modifiers precede heads | *miki toto kula roti* | Most common global order; fixed = parseable |
| Plural | suffix -ni, optional after numerals | *dua kita / kitani* | One regular rule |
| Tense | pa/∅/va before verb | *mi pa enda* | No conjugation tables |
| Aspect | fin (done), ho (ongoing) | *mi ho matea* | Orthogonal to tense |
| Mood | mu = would | *mi mu madada* | One conditional form |
| Negation | no before verb/word | *mi no sapa* | Single negator, fixed scope |
| Question | final ka; ke-words in place | *tu kuru ka* | Audible, typeable, no inversion |
| Possession | A su B | *tu su isima* | One linker, nests cleanly |
| Comparison | masa/mena...den | *masa maga den* | Regular, no -er/-est |
| Passive | ve + verb | *kita ve lika* | Optional, unambiguous |
| Command | ye + verb | *ye lala* | Marked, never confused with statement |
| Politeness | final po | *ye madada po* | One switch, no honorific grammar |
| Gender | none | *li* = he/she/it | Neutral by design |
| Strict profile | `#strict` removes optional/ambiguous forms | *X bi musa fana Y* | One parse for law/medicine/aviation |
| Articles | none | — | Function covered by esa/osa when needed |

---

## 12. Word Formation

**Roots** are 1–3 syllables. **Derivation** uses a closed, regular suffix set (always attached directly, stress shifts automatically to the new penultimate):

| Suffix | Makes | Example |
|---|---|---|
| -an | person/agent | *matea* learn → *matean* learner |
| -lo | place | *matea* → *matealo* school |
| -ila | tool/instrument | *lika* write → *likila* pen/writing tool |
| -ia | abstract quality/field | *sata* true → *sataia*... contracted to *satia* truth-ness; rule: -ia replaces a final a |
| -eta | diminutive | *baita* → *baiteta* hut |
| -ega | augmentative | *baita* → *baitega* mansion |
| -ada | result/product | *kula* → *kulada* food, a meal |
| -ema | tending-to (adj) | *madada* → *madadema* helpful |

**Compounds**: head-final, written as one word, optional hyphen-joiner for readability: *wata-falo* (waterfall: water-fall), *dina-meso* (noon: day-middle). Rule: the last element determines what the thing IS.
**Zero-derivation** between noun/verb/adjective is allowed and disambiguated by syntax position (like Chinese/English "water"): *ama* = love (n.) / to love / loving.

### Table 5: Word Formation Examples

| Root | Meaning | Derived Word | Derived Meaning | Rule Used |
|---|---|---|---|---|
| matea | learn | matean | student | -an agent |
| matea | learn | matealo | school | -lo place |
| lika | write | likila | pen | -ila tool |
| lika | write | likada | document | -ada product |
| sano | healthy | sanolo | hospital | -lo place |
| sano | healthy | sania | health | -ia abstract |
| kula | eat | kulada | food | -ada product |
| sunda | beautiful | sundia | beauty | -ia abstract |
| wata + mara | water + sea | mara-wata | seawater | compound, head-final |
| dina + nice... noce | day + night | dina-e-noce | 24-hour day | conjunctive compound |

---

## 13. Vocabulary Strategy

### 13.1 Sourcing rules
1. Prefer roots already shared across ≥3 language families (e.g., *mama, kita/kitab, soli/sol, nila/nīla, basa/bhāṣā*).
2. Adapt to (C)V(n) phonotactics with the loan table (§13.4).
3. Avoid near-minimal pairs among the first 2,000 roots (reviewed by collision-check software: any two roots must differ by ≥2 phonemes OR belong to different syntactic classes).
4. Family quota: no donor family >25% of core vocabulary (audited per release).
5. Scientific vocabulary: adapt the international Greco-Latin/SI stock mechanically (*atomo, jeno → jino?* logged; *bakteria → bakteri-a*), because global science already standardized on it.

### 13.2 The Seed Lexicon: 108 Roots (100 core + 8 support) — generated from `data/roots.csv`

**Audit result (v0.2.1 run):** 0 dangerous minimal pairs, 0 duplicates, 0 phonotactic violations; family shares: Romance 22.2%, Indic 18.5%, Bantu 16.7%, Semitic 13.0%, Germanic 6.5%, Japonic 6.5%, Hellenic 4.6%, Neutral 3.7%, Sinitic 3.7%, Universal 1.9%, Slavic 1.9%, SI 0.9% (all ≤25%).

**The 100 core roots:**

| # | Sema | Meaning | Family | # | Sema | Meaning | Family |
|---|---|---|---|---|---|---|---|
| 1 | mi | I | Neutral | 51 | enda | go | Bantu |
| 2 | tu | you | Neutral | 52 | kuru | come | Japonic |
| 3 | li | he/she/it | Neutral | 53 | toa | give | Bantu |
| 4 | sela | self | Neutral | 54 | tena | have/hold | Romance |
| 5 | huma | person | Romance | 55 | fana | make/do | Bantu |
| 6 | toto | child | Bantu | 56 | sapa | know | Romance |
| 7 | mama | mother | Universal | 57 | soca | think | Indic |
| 8 | papa | father | Universal | 58 | taka | want | Bantu |
| 9 | rafiki | friend | Bantu | 59 | saka | can | Indic |
| 10 | isima | name | Semitic | 60 | musa | must | Germanic |
| 11 | oko | eye | Slavic | 61 | matea | learn | Hellenic |
| 12 | mano | hand | Romance | 62 | lala | sleep | Bantu |
| 13 | kapa | head | Romance | 63 | kibia | run | Bantu |
| 14 | kora | heart | Romance | 64 | madada | help | Semitic |
| 15 | boka | mouth | Romance | 65 | lika | write | Indic |
| 16 | peda | foot | Romance | 66 | yomu | read | Japonic |
| 17 | sano | health(y) | Romance | 67 | fata | open | Semitic |
| 18 | soli | sun | Romance | 68 | banda | close | Indic |
| 19 | luna | moon | Romance | 69 | baya | buy | Germanic |
| 20 | tara | star | Indic | 70 | beca | sell | Indic |
| 21 | tera | earth/land | Romance | 71 | xinu | die | Japonic |
| 22 | wata | water | Germanic | 72 | haya | live/life | Semitic |
| 23 | fogo | fire | Romance | 73 | aca | good | Indic |
| 24 | wenta | wind | Romance | 74 | bura | bad | Indic |
| 25 | xana | mountain | Sinitic | 75 | maga | big | Hellenic |
| 26 | mara | sea | Romance | 76 | miki | small | Hellenic |
| 27 | taru | tree | Indic | 77 | nowa | new | Slavic |
| 28 | hana | flower | Japonic | 78 | yuna | young | Germanic |
| 29 | matara | rain | Semitic | 79 | refu | long | Bantu |
| 30 | kuta | dog | Indic | 80 | fupi | short | Bantu |
| 31 | mau | cat | Sinitic | 81 | haraka | fast | Bantu |
| 32 | tori | bird | Japonic | 82 | osoi | slow | Japonic |
| 33 | pesi | fish | Romance | 83 | sunda | beautiful | Indic |
| 34 | baita | house | Semitic | 84 | kawi | strong | Semitic |
| 35 | kita | book | Semitic | 85 | moto | hot | Bantu |
| 36 | mesa | table | Bantu | 86 | barida | cold | Semitic |
| 37 | dora | door | Hellenic | 87 | sata | true | Indic |
| 38 | kalama | pen | Semitic | 88 | kala | time | Indic |
| 39 | dao | road/way | Sinitic | 89 | dina | day | Indic |
| 40 | pesa | money | Bantu | 90 | noce | night | Romance |
| 41 | amala | work | Semitic | 91 | yara | year | Germanic |
| 42 | roti | bread | Indic | 92 | santi | peace | Indic |
| 43 | basa | language | Indic | 93 | gera | war | Romance |
| 44 | loga | word | Hellenic | 94 | kanun | law | Semitic |
| 45 | dexa | country | Indic | 95 | madina | city | Semitic |
| 46 | dunia | world | Semitic | 96 | roso | red | Romance |
| 47 | ca | tea | Sinitic | 97 | nila | blue | Indic |
| 48 | ama | love | Romance | 98 | midori | green | Japonic |
| 49 | kula | eat | Bantu | 99 | weta | white | Germanic |
| 50 | pina | drink | Indic | 100 | nera | black | Romance |

**The 8 support roots** (grammar-critical or needed by the example texts; same audit rules apply):

| # | Sema | Meaning | Family | Role |
|---|---|---|---|---|
| 101 | bi | be (copula) | Germanic | support (v) |
| 102 | mira | see | Romance | support (v) |
| 103 | bakia | stay | Bantu | support (v) |
| 104 | paga | pay | Romance | support (v) |
| 105 | guza | pass | Bantu | support (v) |
| 106 | asante | thanks | Bantu | support (interj) |
| 107 | felisa | happy | Romance | support (adj) |
| 108 | kilo | thousand | SI | support (num) |


Function/closed-class words (in addition): e (and), o (or), ma (but), si (if), ka (Q), no (not), ya (yes), en (in), a (to), de (from/of/by), kon (with), pora (for), sura (on), suba (under), esa (this), osa (that), ke (what) + ke-compounds, su (poss.), pa/va/fin/ho/mu/ve/ye/po (verb particles), masa/mena/tana/den/peke, numerals nula…kilo.

### 13.3 Names of people and places
Default: phonetic adaptation into Seli (*Maria → Maria; Zhang → Jaq or Jan; Khalid → Halid; Smith → Simita*). The bearer's preferred adaptation wins. Where fidelity matters (legal, bibliographic), the original is appended in quote brackets: *Halid «Khalid»*. Country names: endonym-based adaptation (*Bharat → Barata; Deutschland → Doiculanda… simplified Doculan — final list fixed by the Council, see §23*).

### 13.4 Loanword adaptation table
clusters → insert *a/e/i* echo vowel (*sport → siporo*… normative: insert the vowel of the following syllable: *suporo*); final consonant ≠ n → add echo vowel (*internet → interineta*); v→v (extended) or w (core-only contexts); th→t/d; z,j,v,ŋ allowed via extended letters; tones dropped; length dropped; stress re-assigned to penultimate.
### 13.5 Dangerous Minimal-Pair Ban (enforced on the first 5,000 roots)

A *dangerous contrast* is a phoneme pair that a large share of global speakers merge or confuse: **p/b, t/d, k/g, f/v, s/z, c/j, s/x, l/r, m/n, w/v, b/v, e/i, o/u.** Rule: **no two roots of equal length may differ in exactly one position by a dangerous contrast.** (Differences of two-or-more phonemes, or differences across a non-dangerous contrast, are fine.) This is defense-in-depth on top of the phonology — even if a learner mispronounces, a slip is unlikely to land on a real word.

The ban is enforced by software (`lexicon_audit.py`, included with the spec). Running it on the v0.2 seed lexicon initially surfaced 7 collisions (*tu/du, li/le, se/si, mama/nama, matara*←rena/lena, *amala*←kara/kala, *nila/mila*) plus 1 secondary (*basa/pasa*); all were resolved by re-rooting one member, and the final list reports **0 violations**. The v0.2.1 auditor also gained a phonotactic-legality check, which caught five function/content words that had carried illegal codas since v0.1 (*lerna, resta, mas, nur, por*) — now legalized as *matea* (learn), *bakia* (stay), *masa* (more), *peke* (only), *pora* (for). This is why the lexicon lives in `data/roots.csv`, not in prose. The same script is a required gate in the dictionary pipeline (§13.6): no root merges to `main` until the audit is clean.

### 13.6 The 2,000-Root Core Dictionary (required before public launch)

Public launch (Phase 2 of the roadmap) is **blocked** until a curated 2,000-root core dictionary ships. Composition target:

| Band | Roots | Content |
|---|---|---|
| Tier 0 | 108 | the audited seed above (100 core + 8 support) |
| Tier 1 | +400 | high-frequency daily life, family, body, food, time, place, basic verbs/adjectives |
| Tier 2 | +700 | civic, commerce, travel, education, emotion, nature, materials |
| Tier 3 | +500 | science/medicine/law/governance Strict-domain base terms (international stock) |
| Tier 4 | +292 | function-word completion, derivation exemplars, numerals/units |

Per-entry schema (machine-readable, one JSON object per root):
```json
{"root":"baita","ipa":"ˈbai.ta","gloss_en":"house","family":"Semitic",
 "pos":["n"],"derivations":["baitani","baiteta","baitega"],
 "domain":["everyday"],"strict_ok":true,"collision_checked":true,
 "added":"0.2","status":"core"}
```
Gates before launch: (1) every entry passes `lexicon_audit.py`; (2) family quota ≤25% audited per 500-root release; (3) each Tier-3 term has a verified international source; (4) ≥6 reviewing linguists from distinct families sign off; (5) full parallel glosses in ≥8 reference languages. Until all five gates pass, the project stays in "preview," and the Mother Tongue Protection Clause (§2.0) governs any pilot use.



---

## 14. Literature Conversion System

### 14.1 The three levels
**Level 1 — Transliteration (lossless naming layer):** names, places, titles, and untranslatable terms are converted by the deterministic phonetic adaptation table (§13.4), with the original preserved in « » on first occurrence. Fully automatable.
**Level 2 — Literal translation (meaning layer):** source sentences are mapped clause-by-clause into Sema grammar. Tense/aspect mapping tables per source language (e.g., English past perfect → *pa fin*; Hindi habitual past → *pa* + adverb *kutuma* "habitually"). Ambiguities in the source must be **resolved and footnoted**, never silently copied. Machine-assisted, human-verified.
**Level 3 — Literary rewriting (art layer):** a bilingual writer recreates rhythm, metaphor, and register. Rules: preserve image before preserving syntax; preserve line count in poetry where possible; document every consciously altered metaphor in a translator's note.

### 14.2 Genre rules
1. **Poetry:** Sema meter counts syllables (all syllables near-equal weight); rhyme is easy (all words end in V or n) but optional; translators must state chosen form (syllabic count or free). Never sacrifice image for rhyme.
2. **Legal:** Level 2 only — no literary license. Defined terms use the «original» on first use. Modal mapping is fixed: shall→musa, may→saka, must not→musa no. Every pronoun must have a unique antecedent or be replaced by the noun.
3. **Religious texts:** translate with a faith-community review board; sacred names are transliterated, never translated, original retained in « »; interpretive choices footnoted; parallel-text (facing page) editions recommended.
4. **Scientific:** terminology from the international stock (§13.1.5); SI units and formulas unchanged; passive allowed via *ve*; every quantity keeps original precision.
5. **Children's books:** core-22-letter vocabulary only for ages ≤7; sentence length ≤8 words; pictures keyed to roots.
6. **Idioms:** three options in priority order — (a) existing Sema idiom of equal meaning, (b) transparent literal rendering if the image survives, (c) plain-meaning translation + footnote with the literal original.
7. **Metaphors:** keep if the image is globally legible (light/dark, path, water); localize with a note if culture-bound (cricket metaphors, chess metaphors).
8. **Names:** see §13.3 — bearer preference, deterministic fallback.
9. **Footnotes/cultural notes:** standardized marker ° after the word; notes collected at chapter end; every Level-3 work ships with a "conversion log."
10. **Version control:** every translation is tagged (source-hash, Sema-spec version, level, translator, date); corrections create new minor versions; the original Sema text of record is the ASCII canonical form (§15).

### Table 7: Literature Conversion

| Source Type | Method | Risk | Solution |
|---|---|---|---|
| Names/places | L1 deterministic table | identity distortion | bearer preference + «original» |
| Contracts/statutes | L2 strict | ambiguity import | fixed modal map, defined-term rule, no synonyms |
| Poetry | L3 | losing music | syllabic meter, image-first rule, translator note |
| Scripture | L3 + review board | offense/doctrinal error | community sign-off, parallel text, untranslated sacred names |
| Science | L2 + term bank | term drift | international root adaptation, unit freeze |
| Children's lit | L3 simplified | over-complex output | core-letter lexicon, length caps |
| Idiom-heavy prose | L3 | nonsense literalism | 3-step idiom rule + footnote |

---

## 15. Digital Encoding and Coding System

1. **Unicode strategy:** target a future "Seli" block via the standard Unicode proposal pipeline (see roadmap). Until then:
2. **Private Use Area:** letters at U+E101–U+E11A **in collation order** (a=E101 … y=E116, z=E117, j=E118, v=E119, q=E11A), digits U+E120–E129, punctuation U+E130–E137. The canonical map is `data/encoding.json` (Table 6 is generated from it). v0.2.1 renumbered the extended letters into collation order — codepoint reassignment is permitted only before the v1.0 freeze; afterwards Table 8's 'codepoints never reassigned' rule binds. One codepoint per character; no combining marks; NFC=NFD (normalization is a no-op by design).
3. **ASCII fallback (canonical until Unicode acceptance):** all 26 Latin letters a–z map 1:1 to Seli letters. Any Sema text is losslessly round-trippable PUA↔ASCII. Note: **c = ch, x = sh, q = ng, v = extended /v/** — three facts, zero exceptions.
4. **Keyboard:** physical QWERTY needs no remapping — type the fallback letters and a font/IME renders Seli; every key now has a letter (v = extended va).
5. **Mobile:** 5×5 grid keyboard (22 core + 4 extended + space/return/punct layer); vowels on the home row center (highest frequency); swipe-typing dictionary ships with the core lexicon.
6. **Font principles:** uniform stroke weight; vowels at x-height, consonants full height; mena legible size 8px; mandatory anti-confusion QA: render all pairs at 9px and verify machine-distinguishability >99.9%.
7. **Collation:** a e i o u p b m f w t d n s c x l r k g h z j v q, then digits — i.e., featural order (vowels, then by place/manner), which children also learn as the alphabet song. Single-level sort; no tailoring needed.
8. **Tokenization:** words are space-delimited, full stop = sentence bar. Suffixes are word-internal; particles are separate tokens. A complete tokenizer is `text.split(/[\s|]+/)`. Compounds split deterministically at hyphen or by greedy dictionary match.
9. **Search normalization:** none needed (one case, no diacritics, no equivalences). Search = byte match on ASCII canonical form.
10. **File-safe / URL-safe transliteration:** the ASCII form is already file- and URL-safe (lowercase a-z minus v, plus hyphen).
11. **Regex:** `[a-z]+` matches any Sema word; `(pa|va)?\s*(fin|ho)?\s*(mu)?\s*(no)?\s*VERB` parses the verb complex.
12. **JSON:** plain UTF-8 strings; recommended envelope `{"sema_ascii": "...", "spec": "0.1"}`.
13. **Database:** store ASCII canonical; render PUA/Seli at the view layer; index normally (no collation extensions required).
14. **NLP pipeline:** tokenizer (trivial) → particle tagger (closed list) → suffix stripper (8 suffixes) → dictionary lookup. POS ambiguity exists only at zero-derivation and is resolved by position — a 200-line parser achieves full morphological analysis.
15. **Speech-to-text:** 26 phonemes, no tone, fixed stress, open syllables → among the easiest possible ASR targets; grapheme=phoneme means the acoustic model output IS the spelling.
16. **Text-to-speech:** rule-based TTS is sufficient (one pronunciation per letter, penultimate stress); no exception dictionary exists because there are no exceptions.
17. **OCR:** 36 visually engineered glyph classes (26+10) with enforced inter-class distance; expected accuracy above Latin-script OCR.
18. **Spell-check:** a word is correctly spelled iff it is in the lexicon or derivable by the 8 suffix rules + compounding — i.e., spell-check is dictionary membership, not heuristics.
19. **Grammar-check:** finite-state checkable (fixed particle order, fixed word order).
20. **No hidden state:** nothing in pronunciation, parsing, or sorting depends on context. Every property above is testable by the conformance suite (deliverable D-7 in the roadmap).

### Table 6: Digital Encoding (generated from `data/encoding.json` — do not hand-edit)

| Character | Name | IPA | Status | PUA Codepoint | ASCII | Keyboard |
|---|---|---|---|---|---|---|
| a | a | a | core | U+E101 | a | a |
| e | e | e | core | U+E102 | e | e |
| i | i | i | core | U+E103 | i | i |
| o | o | o | core | U+E104 | o | o |
| u | u | u | core | U+E105 | u | u |
| pa | pa | p | core | U+E106 | p | p |
| ba | ba | b | core | U+E107 | b | b |
| ma | ma | m | core | U+E108 | m | m |
| fa | fa | f | core | U+E109 | f | f |
| wa | wa | w | core | U+E10A | w | w |
| ta | ta | t | core | U+E10B | t | t |
| da | da | d | core | U+E10C | d | d |
| na | na | n | core | U+E10D | n | n |
| sa | sa | s | core | U+E10E | s | s |
| ca | ca | tʃ | core | U+E10F | c | c |
| xa | xa | ʃ | core | U+E110 | x | x |
| la | la | l | core | U+E111 | l | l |
| ra | ra | ɾ | core | U+E112 | r | r |
| ka | ka | k | core | U+E113 | k | k |
| ga | ga | g | core | U+E114 | g | g |
| ha | ha | h | core | U+E115 | h | h |
| ya | ya | j | core | U+E116 | y | y |
| za | za | z | extended | U+E117 | z | z |
| ja | ja | dʒ | extended | U+E118 | j | j |
| va | va | v | extended | U+E119 | v | v |
| qa | qa | ŋ | extended | U+E11A | q | q |
| digit 0 | — | — | digit | U+E120 | 0 | 0 |
| digit 1 | — | — | digit | U+E121 | 1 | 1 |
| digit 2 | — | — | digit | U+E122 | 2 | 2 |
| digit 3 | — | — | digit | U+E123 | 3 | 3 |
| digit 4 | — | — | digit | U+E124 | 4 | 4 |
| digit 5 | — | — | digit | U+E125 | 5 | 5 |
| digit 6 | — | — | digit | U+E126 | 6 | 6 |
| digit 7 | — | — | digit | U+E127 | 7 | 7 |
| digit 8 | — | — | digit | U+E128 | 8 | 8 |
| digit 9 | — | — | digit | U+E129 | 9 | 9 |
| sentence bar | sentence bar | — | punct | U+E130 | . | . |
| comma tick | comma tick | — | punct | U+E131 | , | , |
| question | question | — | punct | U+E132 | ? | ? |
| exclaim | exclaim | — | punct | U+E133 | ! | ! |
| quote open | quote open | — | punct | U+E134 | « | " (open) |
| quote close | quote close | — | punct | U+E135 | » | " (close) |
| hyphen joiner | hyphen joiner | — | punct | U+E136 | - | - |
| ellipsis | ellipsis | — | punct | U+E137 | … | ... |

---

## 16. Keyboard and Typing System

**Desktop:** zero-retraining QWERTY (the fallback IS the input method). Optional "Seli-optimal" layout for v2: vowels under right-hand home keys, top-frequency consonants (n t k m s l) under left home keys — projected 15% speed gain, but QWERTY compatibility is the adoption priority.
**Mobile (proposed v1 layout, 4 rows):**
Row1: p b m f w | Row2: t d n s c | Row3: x l r k g | Row4: h y [aeiou arc above space] z j v q — with the five vowels on a thumb arc over the spacebar, since vowels are ~45% of keystrokes.
**Voice typing:** because spelling = sound, dictation needs no language model disambiguation ("write what you hear" is literally correct).
**Accessibility input:** full single-switch scanning order = collation order; T9-style 9-key mapping defined for feature phones.

---

## 17. Accessibility Audit

| Need | Design response | Residual risk |
|---|---|---|
| Dyslexia | no mirror letters (right-side rule), no letter has a rotational twin, tall/short vowel-consonant rhythm, 1 case, phonemic spelling (the #1 dyslexia pain in English is irregular spelling — eliminated) | new-script novelty; mitigated by featural logic |
| Color-blindness | meaning never encoded in color | none |
| Screen readers | trivial rule-based TTS; ASCII canonical text works in today's screen readers immediately | PUA glyphs need font+TTS update; ASCII bridge covers gap |
| Braille | 26 letters < 64 braille cells: direct one-cell mapping proposed (vowels = dots 1/12/24/135/136 …; the four extended letters z, j, v, q take cells adjacent to their voiceless partners), digits use standard number sign; spec appendix B to be authored with braille authorities | needs user testing |
| Sign language | Sema is a written/spoken standard; it does NOT replace sign languages. A mouthing/fingerspelling chart (26 handshapes from international fingerspelling stock) is provided for interfacing | — |
| Low vision | mena 8px legibility target, no dot-sized distinctions, open counters | font QA required |
| Motor/handwriting | 1–3 strokes per letter, no precision dots, generous tolerance topology | — |
| Children | 22 symbols, featural logic ("loop = nose sound"), zero spelling rules; target: reading in 30 days (see §Testing) | — |
| Adult L2 | no conjugation/declension tables; 500-root basic fluency target in 8–12 weeks | vocabulary is still real work |
| Speech impairment | no tone, no length, no clusters: maximal articulation tolerance; any r-quality accepted | — |
| Voice input | see §15.15 | — |

### 17.1 Measured Accessibility Tests (v0.2)

These replace v0.1's assertions with results from the prototype font run through automated tests. "Similarity" is normalized pixel correlation (1.00 = identical); a letter pair is considered **safe** below 0.90 at the target size. v0.2.1 separates categories: **letters** (0 pairs > 0.90 at the 12×17 stress raster; worst p~f = 0.897), **digits** (one flagged pair 5~6 = 0.904, an open item for the numeral design), **punctuation** (sentence bar cross-checked against all letters: no collision). The size-sweep table below is the letters category.

**Test A — Low-vision / small-size legibility** (downscale to size class, measure worst pair):

| Size class | Worst pair | Similarity | Pairs > 0.90 |
|---|---|---|---|
| 24 px | p~m | 0.893 | 0 |
| 17 px | p~f | 0.897 | 0 |
| 12 px | f~v | 0.903 | 1 (f/v) |
| 9 px | b~w | 0.926 | 3 (b/w, f/w, p/w) |

Reading: down to ~17px every letter pair is safe; the only cluster that degrades below 12px is the **labials (p, b, f, w, v)**. Flagged action item for the type designer (§17.3).

**Test B — Dyslexia: mirror & rotation twins** (the central design claim). For every letter, compare its horizontal mirror and 180° rotation against every other letter:

| Transform | Highest accidental match | Verdict |
|---|---|---|
| mirror (left-right flip) | p→m, 0.894 | **PASS** — no mirror twin reaches 0.90 |
| 180° rotation | p→m, 0.577 | **PASS** — strongly distinct |

This confirms the Right-Side Rule works as designed: flipping or rotating any Seli letter produces a non-letter, so the b/d, p/q, n/u, m/w confusions of Latin **cannot occur**. This is Sema's strongest accessibility result.

**Test C — Handwriting robustness** (Gaussian jitter on every stroke vertex, averaged over 6 samples): worst pair p~f = 0.95, with 5 pairs above 0.90 — again concentrated in the labial family and the k/g, p/b voiced-pairs. Coronals and vowels stay distinct under jitter.

**Test D — Child learning load:** 22 core letters to begin reading (26 total); mean ≈1.96 strokes/letter (6 one-stroke, 14 two-stroke, 5 three-stroke); zero spelling rules to memorize after the alphabet. This supports — but does not prove — the 30-day decoding target; a human study is the Phase-0 gate.

### 17.2 Honest weaknesses surfaced by testing
- **Labial cluster is the weak point** at <12px and in fast handwriting (p/b/f/w/v share the arch base). It is safe at normal reading sizes but needs font-level differentiation for signage and low-res screens.
- These are automated pixel proxies, **not human trials.** They are a screening gate, not a substitute for the Phase-0 studies with children, dyslexic readers, and low-vision users.

### 17.3 Action items for the type team
1. Differentiate the labials beyond the shared arch: e.g., give *w* a fully separated double-wave that breaks the arch silhouette, make *f*'s slash steeper and longer than *v*'s, and consider a distinct counter shape for *p* vs *b* at display weights.
2. Re-run Tests A–C after each revision; target **0 pairs > 0.90 at 12px** and **< 4 at 9px**.
3. Then run human legibility panels (children, dyslexic readers, low-vision) before the v1.0 glyph freeze.

---

## 18. Examples — 25 Sentences

1. *mi ama tu.* — I love you.
2. *esa toto yomu kita.* — This child reads a book.
3. *mini pa enda a madina.* — We went to the city.
4. *tu taka wata ka.* — Do you want water?
5. *li no kula pesi.* — She doesn't eat fish.
6. *ye kuru a mi su baita po.* — Please come to my house.
7. *soli bi moto, luna bi barida.* — The sun is hot, the moon is cold.
8. *mi va matea basa Sema.* — I will learn the Sema language.
9. *ke-huma pa lika esa loga ka.* — Who wrote these words?
10. *lini ho amala en matealo.* — They are working at the school.
11. *si matara kuru, mini bakia en baita.* — If rain comes, we stay home.
12. *osa xana bi masa maga den esa xana.* — That mountain is bigger than this mountain.
13. *mi pa fin kula, ma mi taka pina.* — I have eaten, but I want to drink.
14. *kita ve lika de dua humani.* — The book was written by two people.
15. *ke-lo bi masa-de sunda hana ka.* — Where is the most beautiful flower?
16. *toto su mama toa roti a kuta.* — The child's mother gives bread to the dog.
17. *mi saka madada tu, ma tu musa kuru haraka.* — I can help you, but you must come quickly.
18. *humani de fo dexa pa kuru a un mesa.* — People from four countries came to one table.
19. *no huma sapa dunia su fino-kala.* — Nobody knows the world's end-time.
20. *ye no banda dora!* — Don't close the door!
21. *mi mu baya osa baita, si mi tena pesa.* — I would buy that house if I had money.
22. *dua-deka-lima matean ho yomu en matealo.* — Twenty-five students are reading in the school.
23. *tu su isima bi ke ka.* — What is your name?
24. *santi bi masa aca den gera.* — Peace is better than war.
25. *mi soca, pora-esa mi bi.* — I think, therefore I am.

## 19. Translation Examples — 5 Paragraphs

**P1 — Simple narrative (Level 2):**
EN: "Yesterday a small child walked to the sea. The water was cold, but the sun was warm. The child was happy."
SEMA: *ante-dina, miki toto pa enda a mara. wata pa bi barida, ma soli pa bi moto. toto pa bi felisa.*

**P2 — Universal Declaration of Human Rights, Art. 1 (Level 2, Sema Strict):**
"All human beings are born free and equal in dignity and rights..."
SEMA: *#strict omni humani ve nasa libera e egala en digna e raita. lini tena rasona e konsia, e lini musa fana a un-e-otra kon kora de famia.*
(Conversion log: international roots *libera, egala, digna, raita, rasona, konsia*; "brotherhood" → *famia-kora* "family-heart," gender-neutral; Strict header forces *bi/musa* explicitness and one-referent pronouns.)

**P3 — Scientific (Level 2):**
"Water evaporates from the sea, forms clouds, and returns as rain."
SEMA: *wata enda-supra de mara kon moto, fana nubani, e kuru-retro a tera kon formo de matara.*
(New adapted roots logged: *nuba* cloud, *formo* form, *retro* back, *supra* up.)

**P4 — Legal clause (Level 2, Sema Strict):**
"The Seller shall deliver the goods within thirty days; the Buyer may inspect them before payment."
SEMA: *#strict becan, kon isima «Seller», musa toa produktoni a bayan, kon isima «Buyer», en 30 dina. bayan saka testa produktoni ante de paga.*
(Deontic map: shall→musa, may→saka. Defined terms locked with «originals»; the quantity is written in digits per Strict rule 8; pronoun "them" replaced by the noun *produktoni* per Strict rule 3.)

**P5 — Poetic rewrite (Level 3, original two-line poem, syllabic 7–7):**
*luna lika sur mara — / nila loga de noce po.*
"The moon writes upon the sea — blue words of the night."
(Rhymeless syllabic meter; image-first; *po* as a soft poetic cadence. Note: poetry uses ordinary Sema, never Strict.)

**Mini-conversation:**
— *tu pa lala aca ka.* (Did you sleep well?)
— *ya, mi pa lala refu. e tu ka.* (Yes, I slept long. And you?)
— *no. mi su toto pa bi no-sano, mi pa bakia kon li.* (No. My child was unwell; I stayed with them.)
— *o! li bi sano nun ka.* (Oh! Are they healthy now?)
— *ya, asante po.* (Yes, thank you.)

---

## 20. Comparison with English and Other Languages

| Property | English | Mandarin | Hindi | Arabic | Esperanto | **Sema** |
|---|---|---|---|---|---|---|
| Letters/forms to learn | 52 + spelling rules | 3000+ chars | 46 + conjuncts | 28 ×4 forms | 28 | **22 (+4)** |
| Spelling regularity | very low | n/a | high | high (vowels omitted) | high | **absolute** |
| Irregular verbs | ~200 | none | many | many | none | **none** |
| Gender | residual | none | 2 | 2 | none (but -in suffix asymmetry) | **none** |
| Tones | no | yes | no | no | no | **no** |
| Clusters | heavy | light | medium | medium | heavy (kv-, sc-) | **none** |
| Mirror letters | b/d/p/q | n/a | some | some | b/d/p/q | **impossible by construction** |
| One sound–one letter | no | no | mostly | mostly | yes (digraph-free) | **yes, enforced** |
| Culturally neutral roots | no | no | no | no | Euro-centric | **6-family quota** |

Note: Sema is positioned as a **bridge/auxiliary** language (a second language for all, first for none) and is constitutionally bound to protect mother tongues (§2.0) — a stance most prior auxlangs left implicit. Sema's main advantages over Esperanto (the most successful predecessor): no clusters, no mandatory part-of-speech vowels, no accusative -n case, gender-symmetric, non-European root quota, native digital/Unicode plan, and a script engineered for dyslexia and OCR rather than inherited Latin flaws.

---

## 21. Risks and Limitations (honest assessment)

1. **The hardest problem is social, not linguistic.** No constructed language has achieved mass adoption; network effects favor English. Mitigation (now structural, not just strategic): Sema is *defined* as a bridge layer (§2.0, §23.1), with mother-tongue protection as an unamendable rule. The goal is interoperability and accessibility value, not displacement — which is also the only honest path to trust and adoption.
2. **New script slows adoption.** Mitigation: the ASCII form is a full citizen — people can use Sema for years in Latin letters; the Seli script is a parallel track.
3. **Homophone pressure.** A small phoneme set + short roots will create collisions as vocabulary grows. Mitigation: collision-check tooling, longer technical roots, compounding.
4. **Word length inflation.** No clusters means loans get longer (*sport → suporo*). Accepted trade-off for pronounceability.
5. **Expressive maturity takes decades.** Literature register develops only through use. Mitigation: paid translation commissions in the roadmap.
6. **"Neutrality" is asymptotic, not absolute.** SVO order, decimal habits, and any root choice favor someone. We minimize and disclose rather than claim perfection.
7. **Glyphs unproven.** The featural design must pass real legibility studies (children, dyslexic readers, low-vision users) before v1.0 freeze.
8. **Governance capture risk.** Mitigated by the open charter in §23.


---

## 22. Adoption Roadmap

**Phase 0 (months 0–6) — Foundation:** publish this spec openly (CC0); recruit advisory linguists from ≥6 language families; run the root-collision audit; legibility studies of glyph prototypes; release reference font v0 (PUA) + QWERTY IME + mobile keyboard beta.
**Phase 1 (months 6–18) — Tooling:** open-source converter pipeline: (a) grapheme-to-phoneme transliterators from English/Hindi/Spanish/Arabic/Mandarin/Swahili for Level-1 name conversion; (b) rule+ML hybrid Level-2 translator seeded by translating 10,000 sentences (Tatoeba-style parallel corpus, human-verified); spell/grammar checker; TTS and ASR models (trivially trainable, see §15); public-domain dictionary site with API.
**Phase 2 (years 1–3) — Corpus & education:** translate 100 public-domain classics (Level 2) + 20 Level-3 literary commissions; children's primer + 30-day reading course + adult 12-week course; certification exams (S1 basic, S2 fluent, S3 translator); pilot programs in volunteer schools and conlang/accessibility communities.
**Phase 3 (years 3–7) — Standardization:** ISO 639-3 language code application; Unicode proposal (requires demonstrated user community + stable character repertoire — our PUA discipline and corpus are the evidence); OS keyboard inclusion requests; partnerships with accessibility organizations (dyslexia, literacy NGOs) where Sema's value is immediate; UN/NGO observer pilots for multilingual summaries.
**Phase 4 (ongoing) — Institutionalization:** national curriculum offers as elective; AI translation models in major MT platforms; the literature conversion program scales via the council's commissioning fund.

**Converter build plan (deliverable 11 of the brief):** D-1 transliteration tables per source language → D-2 finite-state Level-1 converter → D-3 morphological mapper (tense/aspect tables per language) → D-4 dictionary-aligned Level-2 MT (start rule-based, then fine-tune an open MT model on the human-verified corpus) → D-5 human-in-the-loop editor UI with conversion-log generation → D-6 quality benchmark suite (legal-ambiguity tests, poetry round-trip review panels) → D-7 conformance test suite for fonts/keyboards/parsers.

## 23. Amendment and Governance Model

**Body:** the Sema Open Council — elected technical committee (phonology/script/grammar/lexicon/digital/accessibility chairs), regional community chapters, all decisions and corpora public-domain or CC0; specification on a public repository; semantic versioning (spec 1.x = compatible additions; 2.0 reserved for never-expected breaking change).

### Table 8: Amendment Policy

| Area | Can Change? | Approval Requirement | Backward Compatibility Rule |
|---|---|---|---|
| Phoneme inventory (core 22) | NO (frozen at v1.0) | — | permanent |
| Extended phonemes | additions only | ⅔ council + 12-month comment | old texts unaffected |
| Letter shapes (topology) | NO | — | font styling may vary within constraints |
| New glyphs | only with new phoneme (i.e., practically never) | unanimity + accessibility study | — |
| Core grammar (Table 4) | NO | — | permanent |
| Peripheral grammar (register conventions) | yes | majority | additive only |
| Root lexicon | additions monthly; meaning changes NO | lexicon committee + collision audit | a published word's form+meaning is permanent; deprecation allowed, deletion never |
| Technical terms | fast-track additions | domain panel | same |
| Orthography/punctuation | clarifications only | ⅔ | renderers must accept all prior valid text |
| Encoding map | additions only | digital chair + council | codepoints never reassigned |
| Mother Tongue Protection Clause | NO | — | permanent; certification denied to violators |
| Bridge-language status | NO | — | permanent |
| Sema Strict rule set | clarifications + new sub-profiles only | ⅔ council + domain panel | existing Strict docs must keep validating |

### 23.1 Unchangeable charter rules
R1–R6 of §3; one-case script; the Right-Side Rule; no tones; CC0 status; ASCII round-trip losslessness; **the Mother Tongue Protection Clause (§2.0)**; and **Sema's status as a bridge/auxiliary language — it may never be chartered as a replacement for any community's first language.** The Council is constitutionally barred from amending these.

## 24. Machine-Readable Tables

The four files below are the **source of truth**; every data table in this document is generated from them by `generate_tables.py` (assertion-checked: letters = phonemes = 26, roots = 108). Hand-editing a Markdown table is a spec violation.

- `data/phonemes.json` — sounds, status, difficulty, dangerous contrasts
- `data/encoding.json` — PUA map, keyboard, collation, punctuation
- `data/roots.csv` — the audited lexicon (input to `lexicon_audit.py`)
- `data/grammar_rules.json` — particles, suffixes, numerals, Strict profile

Assembled summary (generated):

```json
{
 "spec": "sema-0.2.1",
 "phonemes": {
  "vowels": {
   "a": "a",
   "e": "e",
   "i": "i",
   "o": "o",
   "u": "u"
  },
  "consonants_core": {
   "p": "p",
   "b": "b",
   "t": "t",
   "d": "d",
   "k": "k",
   "g": "g",
   "m": "m",
   "n": "n",
   "f": "f",
   "s": "s",
   "h": "h",
   "c": "tʃ",
   "x": "ʃ",
   "l": "l",
   "r": "ɾ",
   "w": "w",
   "y": "j"
  },
  "consonants_extended": {
   "z": "z",
   "j": "dʒ",
   "v": "v",
   "q": "ŋ"
  }
 },
 "syllable": "(C)V(n)",
 "stress": "penultimate",
 "collation": "a e i o u p b m f w t d n s c x l r k g h y z j v q",
 "pua": {
  "letters": "U+E101-U+E11A",
  "digits": "U+E120-U+E129",
  "punct": "U+E130-U+E137"
 },
 "particles": {
  "tense": {
   "past": "pa",
   "present": "",
   "future": "va"
  },
  "aspect": {
   "perfect": "fin",
   "progressive": "ho"
  },
  "mood": {
   "conditional": "mu"
  },
  "negation": "no",
  "question_final": "ka",
  "imperative": "ye",
  "polite_final": "po",
  "passive": "ve",
  "possessive_linker": "su",
  "copula": "bi",
  "order": [
   "tense",
   "aspect",
   "mood",
   "negation",
   "VERB"
  ]
 },
 "suffixes": {
  "-ni": "plural",
  "-an": "agent/person",
  "-lo": "place",
  "-ila": "tool",
  "-ia": "abstract (replaces final vowel)",
  "-eta": "diminutive (replaces final vowel)",
  "-ega": "augmentative (replaces final vowel)",
  "-ada": "result/product",
  "-ema": "tending-to",
  "-ena": "ordinal"
 },
 "numerals": {
  "0": "nula",
  "1": "un",
  "2": "dua",
  "3": "san",
  "4": "fo",
  "5": "lima",
  "6": "sita",
  "7": "seti",
  "8": "oto",
  "9": "nina",
  "10": "deka",
  "100": "sento",
  "1000": "kilo",
  "1000000": "miliona",
  "ordinal_suffix": "-ena",
  "fraction": "X sur Y"
 },
 "dangerous_contrasts": [
  [
   "p",
   "b"
  ],
  [
   "t",
   "d"
  ],
  [
   "k",
   "g"
  ],
  [
   "f",
   "v"
  ],
  [
   "s",
   "z"
  ],
  [
   "c",
   "j"
  ],
  [
   "s",
   "x"
  ],
  [
   "l",
   "r"
  ],
  [
   "m",
   "n"
  ],
  [
   "w",
   "v"
  ],
  [
   "b",
   "v"
  ],
  [
   "e",
   "i"
  ],
  [
   "o",
   "u"
  ]
 ],
 "sources": [
  "data/phonemes.json",
  "data/encoding.json",
  "data/roots.csv",
  "data/grammar_rules.json"
 ]
}
```

## 25. Final Recommendations & Test Results

**Testing against the brief's checklist (projected, with honest caveats):**
1. *Child reads in 30 days?* Plausible: 22 featural symbols + perfectly phonemic spelling; comparable shallow orthographies (Finnish, Korean) reach decoding in weeks. **Must be verified empirically in Phase 0.**
2. *Pronounceable by Hindi/English/Mandarin/Arabic/Spanish/Swahili speakers?* Yes — every core phoneme and the (C)V(n) syllable exist (or have accepted neighbors) in all six; accent variation in r-quality never creates ambiguity; the p/b contrast must be learned (it is examinable in Sema Strict certification), and the minimal-pair ban means an occasional slip still rarely produces a real word.
3. *Cross-cultural names?* Yes via §13.3, with «original» preservation; lossy for tones/pharyngeals — disclosed, footnotable.
4. *Legal contracts without ambiguity?* The fixed modal map, single negator, fixed scope rules, and no-synonym rule remove the classic ambiguity classes; residual semantic vagueness (all languages have it) handled by defined terms.
5. *Poetry without losing force?* Demonstrated in miniature (P5); real proof requires Phase-2 commissions.
6. *Mobile typing?* Yes — ASCII-identical input, 25-key layout, dictation-friendly.
7. *Machine processing?* Exceptionally: trivial tokenizer, finite-state grammar, exception-free TTS/ASR/spell-check.
8. *Mirror confusion?* Structurally impossible (right-side rule).
9. *Science/math/law/literature/daily talk?* Covered by international term adaptation, unchanged math notation, legal register, derivation system — maturity grows with corpus.
10. *Evolve without breaking old texts?* Yes: additive-only amendment policy; codepoints and word meanings are permanent.

**Top 5 next actions for the build teams:**
1. Font team: refine the 36 prototyped glyphs (especially the labial cluster, §17.3) so 0 pairs exceed 0.90 at 12px; then run human dyslexia/low-vision/child panels before the glyph freeze.
2. Linguistics team: grow the audited 100-root seed to the gated 2,000-root core dictionary (§13.6) — launch is blocked until all five gates pass.
3. Software team: ship transliterator + tokenizer + spell-checker + PUA font/IME (all specified above as finite-state systems).
4. Education team: produce the 30-day primer using only core letters and the seed lexicon — paired with mother-tongue materials per §2.0.
5. Governance: publish the charter, open the repository, and recruit the founding council across ≥6 language families.

*— End of Sema Specification, Draft v0.2. Sema is a bridge language that protects mother tongues (§2.0). Everything in this document, plus `glyphs.py`, `lexicon_audit.py`, and the specimen sheet, is released to the public domain (CC0).*
