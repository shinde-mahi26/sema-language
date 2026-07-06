# generate_tables.py — Sema v0.2.1
# Renders the spec's data tables FROM data/{phonemes.json, encoding.json, roots.csv, grammar_rules.json}.
# The Markdown spec embeds these outputs; regenerate after any data change. Never hand-edit the tables.
import json, csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
D = lambda f: os.path.join(REPO, "data", f)
PH = json.load(open(D("phonemes.json")))
EN = json.load(open(D("encoding.json")))
GR = json.load(open(D("grammar_rules.json")))
ROOTS = list(csv.DictReader(open(D("roots.csv"))))

out = {}

# ---- Table 1: Sound Inventory ----
t = ["| Sound ID | ASCII | IPA | Simple Sound | Example | Difficulty | Status | Reason |",
     "|---|---|---|---|---|---|---|---|"]
for p in PH["vowels"] + PH["consonants"]:
    t.append(f"| {p['id']} | {p['ascii']} | {p['ipa']} | {p['simple']} | {p['example']} | {p['difficulty']} | {p['status']} | {p['reason']} |")
out["table1_sounds"] = "\n".join(t)

# ---- Table 6: Digital Encoding ----
t = ["| Character | Name | IPA | Status | PUA Codepoint | ASCII | Keyboard |",
     "|---|---|---|---|---|---|---|"]
for L in EN["letters"]:
    t.append(f"| {L['name']} | {L['name']} | {L['ipa']} | {L['status']} | {L['pua']} | {L['ascii']} | {L['keyboard']} |")
for d in EN["digits"]:
    t.append(f"| digit {d['ascii']} | — | — | digit | {d['pua']} | {d['ascii']} | {d['keyboard']} |")
for p in EN["punctuation"]:
    t.append(f"| {p['name']} | {p['name']} | — | punct | {p['pua']} | {p['ascii']} | {p['keyboard']} |")
out["table6_encoding"] = "\n".join(t)

# ---- Seed lexicon table (108 roots: 100 core + 8 support) ----
core = [r for r in ROOTS if r["tier"] == "core100"]
supp = [r for r in ROOTS if r["tier"] == "support"]
assert len(core) == 100 and len(supp) == 8, (len(core), len(supp))
t = ["| # | Sema | Meaning | Family | # | Sema | Meaning | Family |", "|---|---|---|---|---|---|---|---|"]
half = 50
for i in range(half):
    a, b = core[i], core[i + half]
    t.append(f"| {i+1} | {a['root']} | {a['gloss_en']} | {a['family']} | {i+51} | {b['root']} | {b['gloss_en']} | {b['family']} |")
out["core100"] = "\n".join(t)
t = ["| # | Sema | Meaning | Family | Role |", "|---|---|---|---|---|"]
for i, r in enumerate(supp, 101):
    t.append(f"| {i} | {r['root']} | {r['gloss_en']} | {r['family']} | support ({r['pos']}) |")
out["support8"] = "\n".join(t)

from collections import Counter
fam = Counter(r["family"] for r in ROOTS); n = len(ROOTS)
out["family_shares"] = ", ".join(f"{f} {100*c/n:.1f}%" for f, c in fam.most_common())

# ---- Grammar particle table ----
P = GR["particles"]
t = ["| Slot | Particle | Meaning |", "|---|---|---|",
     f"| Tense | (none) | present/general |",
     f"| | **{P['tense']['past']}** | past |",
     f"| | **{P['tense']['future']}** | future |",
     f"| Aspect | **{P['aspect']['perfect']}** | completed/perfect |",
     f"| | **{P['aspect']['progressive']}** | ongoing/progressive |",
     f"| Mood | **{P['mood']['conditional']}** | would (conditional) |",
     f"| Negation | **{P['negation']}** | not |"]
out["particles"] = "\n".join(t)

# ---- Machine-readable JSON for §24 (assembled from sources, never duplicated by hand) ----
mr = {
 "spec": "sema-0.2.1",
 "phonemes": {
   "vowels": {p["ascii"]: p["ipa"] for p in PH["vowels"]},
   "consonants_core": {p["ascii"]: p["ipa"] for p in PH["consonants"] if p["status"] == "core"},
   "consonants_extended": {p["ascii"]: p["ipa"] for p in PH["consonants"] if p["status"] == "extended"},
 },
 "syllable": PH["phonotactics"]["syllable"], "stress": PH["phonotactics"]["stress"],
 "collation": EN["collation"],
 "pua": {"letters": f'{EN["letters"][0]["pua"]}-{EN["letters"][-1]["pua"]}',
         "digits": "U+E120-U+E129", "punct": "U+E130-U+E137"},
 "particles": GR["particles"], "suffixes": GR["suffixes"], "numerals": GR["numerals"],
 "dangerous_contrasts": PH["dangerous_contrasts"],
 "sources": ["data/phonemes.json", "data/encoding.json", "data/roots.csv", "data/grammar_rules.json"],
}
out["machine_json"] = json.dumps(mr, indent=1, ensure_ascii=False)

json.dump(out, open(os.path.join(REPO, "assets", "generated_tables.json"), "w"), indent=1, ensure_ascii=False)
print("generated:", ", ".join(out.keys()))
print("consistency checks: letters =", len(EN["letters"]), "| phonemes =", len(PH["vowels"]) + len(PH["consonants"]),
      "| roots =", n)
assert len(EN["letters"]) == len(PH["vowels"]) + len(PH["consonants"]) == 26, "letter/phoneme count mismatch"
print("ALL CONSISTENCY ASSERTIONS PASS")
