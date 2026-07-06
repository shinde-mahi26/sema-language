# Sema Language Rules — One-Page Quick Reference (v0.2.1)

Authoritative data: `data/*.json|csv`. Full spec: `docs/sema-spec-v0.2.1.md`.

## Sounds & spelling
- 5 vowels: a e i o u (always pure). 17 core consonants: p b t d k g m n f s h c(ch) x(sh) l r w y. 4 extended: z j v q(ng).
- One letter = one sound, always. No silent letters, no digraphs, no tones, no long vowels.
- Syllable = (C)V(n). Words end in a vowel or n. No consonant clusters ever.
- Stress: always the second-to-last syllable. It never changes meaning.
- Extended letters appear only in loanwords/names; substitutions z→s, j→c, v→w, q→n are always safe (no word depends on those contrasts — enforced by the lexicon auditor).

## Sentence skeleton
SUBJECT + [pa/va] + [fin/ho] + [mu] + [no] + VERB + OBJECT
- pa = past, va = future, (nothing) = present
- fin = completed, ho = ongoing
- mu = would (conditional), no = not
- ka at the end = question; ye before the verb = command; po at the end = polite
- bi = to be. ve VERB = passive. su = 's (mi su baita = my house).

## Nouns & modifiers
- No gender, no cases, no "a/the". Plural: add -ni (optional after a numeral).
- Modifiers come BEFORE the noun: miki toto = small child. esa/osa = this/that.
- Comparison: masa X den Y (more X than Y), mena = less, tana...kon = as...as, masa-de = most.

## Questions
ke = what, ke-huma = who, ke-lo = where, ke-kala = when, ke-mo = how, ke-pora = why. They stay in place: tu mira ke-huma ka = whom do you see?

## Numbers
nula un dua san fo lima sita seti oto nina (0-9), deka 10, sento 100, kilo 1000. Positional: dua-deka-lima = 25. Ordinals: -ena.

## Word building (regular, always)
-an person | -lo place | -ila tool | -ia abstract | -eta small | -ega big | -ada product | -ema tending-to
matea learn → matean student, matealo school. Compounds are head-final: mara-wata = seawater.

## Sema Strict (#strict) — for law, medicine, aviation, contracts
Copula mandatory; one referent per pronoun; no idioms; numbers in digits; deontic lock: musa = shall, saka = may, musa no = must not.

## The two unbreakable social rules
1. Sema is a bridge language — never a replacement for anyone's mother tongue.
2. One sound, one symbol — forever.
