"""Compare readings.csv (second blind reading by Claude) with dataset/labels.csv. Changes nothing."""
import csv, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
from folders import project
LABELS = project("v2") / "dataset" / "labels.csv"
SAME = {"acetaminophen": "paracetamol", "frusemide": "furosemide", "amoxycillin": "amoxicillin",
        "potassium clavulanate": "clavulanic acid", "magnesium sulphate": "magnesium sulfate"}
SALTS = r" (sodium|potassium|hydrochloride|hcl|besylate|besilate|maleate|calcium|succinate|etexilate|furoate)$"
def names(text, sep):
    found = set()
    for n in text.lower().split(sep):
        n = re.sub(r"\s*\(.*?\)", "", n).strip()
        n = SAME.get(n, n)
        found.add(SAME.get(n, re.sub(SALTS, "", n)))
    return found
letters = lambda t: re.sub("[^a-z0-9]", "", t.lower())
read = {r["photo"]: r for r in csv.DictReader(open(HERE / "readings.csv", encoding="utf-8"))}
labels = [l for l in csv.DictReader(open(LABELS, encoding="utf-8-sig")) if l["group"] in ("english", "test")]
out = {}
for l in labels:
    r, p = read[l["photo"]], l["photo"]
    same = names(l["ingredients"], "+") == names(r["ingredients_read"], " + ")
    out.setdefault("ingredients " + ("agree" if same else "DIFFER"), []).append(p)
    spelled = {n.strip() for n in l["ingredients"].split("+")} == {n.strip() for n in r["ingredients_read"].split(" + ")}
    if same and not spelled: out.setdefault("ingredient spelling or salt variant only", []).append(p)
    s, m = l["strength"], r["strength_read"]
    if s: k = "agree" if m.startswith(s) else "DIFFER"
    elif not m: k = "blank in both"
    elif "+" in l["ingredients"]: k = "saved blank, combination"
    elif re.match(r"[\d.]+ (mg|mcg)", m): k = "saved blank, printed with unit"
    else: k = "saved blank, number only or part hidden"
    out.setdefault("strength " + k, []).append(p)
    s, m = letters(l["brand"]), letters(r["brand_read"])
    k = ("agree" if s in m else "DIFFER") if s else ("saved blank, I read one" if m else "blank in both")
    out.setdefault("brand " + k, []).append(p)
for k in sorted(out): print(k, len(out[k]), "" if len(out[k]) > 70 else " ".join(x[:-4] for x in out[k]))
