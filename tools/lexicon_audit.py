# Sema v0.2.1 lexicon auditor — reads data/roots.csv + data/grammar_rules.json (source of truth).
# Enforces (a) dangerous-minimal-pair ban, (b) <=25% family quota, (c) phonotactic legality.
import csv, json, os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
D = lambda f: os.path.join(REPO, "data", f)

PH = json.load(open(D("phonemes.json")))
GR = json.load(open(D("grammar_rules.json")))
DANGEROUS = {frozenset(p) for p in PH["dangerous_contrasts"]}
LETTERS = set("abcdefghijklmnopqrstuvwxyz") - set()  # ascii fallback alphabet

def legal(word):
    """(C)V(n) syllables; ends in vowel or n; only inventory letters."""
    return re.fullmatch(r"(?:[pbtdkgmnfshcxlrwyzjvq]?[aeiou]n?)+", word) is not None

rows = list(csv.DictReader(open(D("roots.csv"))))
content = [(r["root"], r["gloss_en"], r["family"]) for r in rows]
closed = (["e","o","ma","si","ka","no","ya","peke","masa","mena","tana","den","esa","osa","ke","su","nun","ante"]
          + list(GR["prepositions"].values())[:7]
          + [v for v in GR["particles"]["tense"].values() if v]
          + list(GR["particles"]["aspect"].values()) + list(GR["particles"]["mood"].values())
          + [GR["particles"][k] for k in ("imperative","polite_final","passive")]
          + [v for k,v in GR["numerals"].items() if k not in ("ordinal_suffix","fraction","1000000")])
closed = sorted(set(closed) - {w for w,_,_ in content})

words = [w for w,_,_ in content] + closed
dups = {w for w in words if words.count(w) > 1}
bad_phon = [w for w in words if not legal(w)]

viol = []
for i in range(len(words)):
    for k in range(i+1, len(words)):
        a, b = words[i], words[k]
        if len(a) != len(b): continue
        diff = [(x,y) for x,y in zip(a,b) if x != y]
        if len(diff) == 1 and frozenset(diff[0]) in DANGEROUS:
            viol.append((a,b,diff[0]))

from collections import Counter
fam = Counter(f for _,_,f in content); n = len(content)
over = [f for f,c in fam.items() if c/n > 0.25]

print(f"Roots audited: {len(words)} ({len(content)} content + {len(closed)} closed-class)")
print(f"Duplicates: {sorted(dups) or 'none'}")
print(f"Phonotactic violations: {bad_phon or 'none'}")
print(f"Dangerous minimal-pair violations: {len(viol)}")
for v in viol: print("  BAN:", v)
print("Family shares (quota <= 25%):")
for f,c in fam.most_common(): print(f"  {f:10s} {c:3d}  {100*c/n:5.1f}%" + ("  <-- OVER" if f in over else ""))
sys.exit(1 if (viol or dups or bad_phon or over) else 0)
