"""Step B: score the names from step A with v2's own benchmark/score.py, exactly as
it scores v1. Run with v2's .venv:

    python step_b_score.py <names.json> <per-photo folder>

v1 is scored first and must give 51 of 143 right and 3 wrong; otherwise nothing is written.
"""
import csv, ctypes, json, logging, os, sys, time
from collections import Counter
from pathlib import Path

if sys.platform == "win32":
    k = ctypes.WinDLL("kernel32"); k.GetCurrentProcess.restype = ctypes.c_void_p
    k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
    k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from folders import project
V2 = project("v2")
sys.path[:0] = [str(V2), str(V2 / "benchmark")]
os.chdir(V2)
import score
logging.disable(logging.CRITICAL)

GROUPS = {"english": "held-out-web-photos", "test": "held-out-phone-photos", "foil": "tuning-foil",
          "pack": "tuning-pack", "blank": "no-readable-name"}
started = time.time()
labels = score.load_labels()
saved = json.loads((V2 / "benchmark/ocr/easyocr.json").read_text("utf-8"))
v0 = json.loads(Path(sys.argv[1]).read_text("utf-8"))["photos"]
reader = score.MedicineMatcher()
v1 = score.V1(reader)


class Fixed:
    """Gives names found earlier; everything else is score.V1's own code."""
    def identify_drugs(self, names): return names


given = score.V1.__new__(score.V1)
given.matcher, given.reader = Fixed(), reader


def verdict(matcher, photo, text):
    found, unsure, _ = matcher.names(text)
    v = score.outcome(labels[photo], found, unsure)
    return found, "right" if labels[photo]["group"] == "blank" and v == "nothing" else v


res = {}
for p, l in labels.items():
    if l["group"] not in GROUPS: continue
    lines = score.lines_of(saved[p])
    raw1 = v1.matcher.identify_drugs(lines)
    direct, again = verdict(v1, p, lines), verdict(given, p, raw1)
    assert direct == again, p          # v0's route must score v1 the same as score.py does
    res[p] = (l["group"], raw1, direct, v0[p]["names"], verdict(given, p, v0[p]["names"]))

def count(groups, i): return Counter(r[i][1] for r in res.values() if r[0] in groups)
c = count(["english", "test"], 2)
print("METHOD CHECK v1:", c["right"], "of", sum(c.values()), "right,", c["wrong"], "wrong")
if (c["right"], c["wrong"], sum(c.values())) != (51, 3, 143): sys.exit("method check FAILED; nothing written")
for name, g in [("english", ["english"]), ("test", ["test"]), ("english+test", ["english", "test"]),
                ("foil", ["foil"]), ("pack", ["pack"]), ("blank", ["blank"])]:
    for v, i in (("v0", 4), ("v1", 2)):
        c = count(g, i); print(f"{name:13}{v}", sum(c.values()), {o: c[o] for o in score.OUTCOMES})
print("\nDIFFERENT")
for p, (g, r1, a, r0, b) in res.items():
    if a[1] != b[1] or a[0] != b[0]: print(p, "| label", sorted(labels[p]["ingredients"]), "| v0", r0, b[1], "| v1", r1, a[1])
print("\nV0 WRONG OR PARTIAL")
for p, (g, r1, a, r0, b) in res.items():
    if b[1] in ("wrong", "partial"): print(p, b[1], "label", sorted(labels[p]["ingredients"]), "also", sorted(labels[p]["also"]), "v0", v0[p]["from"], "| v1", a[1])
out = Path(sys.argv[2]); out.mkdir(exist_ok=True)
for g, name in GROUPS.items():
    with open(out / f"{name}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow("group,photo,label_ingredients,v0_matched_names,ingredients_scored,verdict".split(","))
        for p, r in sorted(res.items()):
            if r[0] == g: w.writerow([g, p, "+".join(sorted(labels[p]["ingredients"])), " + ".join(r[3]), "+".join(sorted(r[4][0])), r[4][1]])
print(f"\nscoring took {time.time() - started:.1f}s")
