"""Scores v3's saved answers photo by photo, with v2's own benchmark/score.py.
Run from the v2 folder:  .venv\\Scripts\\python -B "<this file>" <results.json> "<v3 performance folder>"
<results.json> comes from v3:  python core/tools/compare/first_lines.py --v2 <v2> --save results.json
Reads no photo and runs no OCR."""
import csv, json, logging, sys
from collections import Counter
from pathlib import Path
sys.path[:0] = [str(Path.cwd()), str(Path.cwd() / "benchmark")]
import score as s
logging.disable(logging.CRITICAL)
saved, out = json.loads(Path(sys.argv[1]).read_text("utf-8")), Path(sys.argv[2])
(out / "per-photo").mkdir(parents=True, exist_ok=True)
MACHINE = "Laptop, Intel Core i5-10210U, 4 cores, 20 GB memory, no graphics card used"
FILES = {"english": "held-out-web-photos", "test": "held-out-phone-photos", "foil": "tuning-foil", "pack": "tuning-pack"}
NAMES = {"english": "held-out web photos (english)", "test": "held-out phone photos (test)",
         "both": "all held-out photos (english + test)",
         **{g: f"photos used while writing v2's matcher: {g}" for g in ("foil", "pack", "foreign")},
         "blank": "photos with no readable name (blank)"}
OCR, MATCHER = "v3's C++ core (RapidOCR's PP-OCRv6 small models)", "v2's rules in C++, 85%, ingredient names"
SOURCE = "v3 folder: core/tools/compare/first_lines.py; scored with scripts/v3/score_per_photo.py"
# right, partial, wrong, unsure, nothing for all 143, as published in v3's core/README.md
PUBLISHED = {"web-page": (136, 1, 0, 0, 6), "android-app": (135, 2, 0, 0, 6)}
WAYS = {"web-page": "the web page: photos in full size, read in one step",
        "android-app": "the Android app: photos shrunk to 1000 pixels, largest lines first"}
labels, rows, ok = s.load_labels(), [], True


def answer(way, photo):
    if way == "web-page":
        return saved["full"][photo]["one"]
    small = saved["1000"].get(photo)  # only photos over 1000 pixels are there
    if small and small["full"]["status"] != "nothing":
        return small["full"]
    return saved["full"][photo]["full"]  # small already, or read again in full size


for way in WAYS:
    counts = {}
    for group, name in FILES.items():
        photos = sorted(p for p in saved["full"] if labels[p]["group"] == group)
        with open(out / "per-photo" / f"{name}-{way}.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f); w.writerow(["group", "photo", "label_ingredients", "v3_matched_names", "could_be", "verdict"])
            c = counts[group] = Counter()
            for p in photos:
                a = answer(way, p)
                found = [m["name"].lower() for m in a["medicines"]]
                v = s.outcome(labels[p], set(found), bool(a["uncertain"]))
                c[v] += 1
                w.writerow([group, p, "+".join(sorted(labels[p]["ingredients"])), "+".join(found),
                            " | ".join(" or ".join(u["candidates"]) if isinstance(u, dict) else " or ".join(u) for u in a["uncertain"]), v])
    counts["both"] = counts["english"] + counts["test"]
    got = tuple(counts["both"][o] for o in s.OUTCOMES)
    ok &= got == PUBLISHED[way]
    print(way, {g: tuple(c[o] for o in s.OUTCOMES) for g, c in counts.items()}, "matches" if got == PUBLISHED[way] else "DIFFERS")
    for g in ("english", "test", "both", "foil", "pack", "foreign", "blank"):
        if g not in counts:
            rows.append(["v3", "", NAMES[g], 38, OCR, f"{MATCHER} ({WAYS[way]})"] + [""] * 7 + ["not measured: v3 was not run on these"]); continue
        c, n = counts[g], sum(counts[g].values())
        rows.append(["v3", "2026-12-25", NAMES[g], n, OCR, f"{MATCHER} ({WAYS[way]})", c["right"], f"{100*c['right']/n:.1f}",
                     c["wrong"], "", "", "", MACHINE, SOURCE])
with open(out / "results.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("version,date,dataset,photos,ocr_engine,matcher,every_medicine_right,percent_right,wrong_medicine_named,seconds_small_photo,seconds_large_photo,peak_memory_gb,machine,source".split(","))
    w.writerows(rows)
print("ALL MATCH" if ok else "MISMATCH")
