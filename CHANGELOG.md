# Changelog

## v0.2.1 — consistency patch
- Fixed all 3-vs-4 extended-letter inconsistencies; letter v now present in glyph table, keyboard, braille, fingerspelling, PUA map.
- Canonical PUA map (collation order, U+E101–U+E11A) moved to `data/encoding.json`; Table 6 generated.
- Introduced four source-of-truth files (`phonemes.json`, `encoding.json`, `roots.csv`, `grammar_rules.json`) + `generate_tables.py`.
- Lexicon auditor now also checks phonotactic legality and duplicates; caught and fixed 5 illegal v0.1-era words (lerna→matea, resta→bakia, mas→masa, nur→peke, por→pora) and the missing letter *y* in the glyph generator.
- Example fixes: dua-deka-lima; kela; Strict legal example uses digits; spec version strings.
- Lexicon reframed as 108-root seed (100 core + 8 support); tier plan re-summed to 2,000.
- Glyph audits separated into letters / digits / punctuation; letters: 0 pairs >0.90 at the stress raster.

## v0.2
- Mother Tongue Protection Clause (binding); bridge-language positioning throughout.
- Sema Strict profile (law/medicine/science/aviation/governance/contracts).
- /v/ added as optional extended sound; p→b latitude removed.
- Dangerous minimal-pair ban with software enforcement; first-100 roots rebalanced (Romance ~70%→23%).
- Glyph descriptions turned into vector prototypes; automated child/dyslexia/low-vision/handwriting proxy tests.
- 2,000-root dictionary made a launch gate.

## v0.1
- Initial full specification: phonology, Seli script, grammar, seed lexicon, conversion system, encoding, roadmap, governance.
