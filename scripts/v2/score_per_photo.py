"""Scores v2's saved OCR text photo by photo, with v2's own benchmark/score.py.
Run from the v2 folder:  .venv\\Scripts\\python -B "<this file>" "<v2 performance folder>"
Reads no photo and runs no OCR."""
import csv, json, logging, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / "benchmark"))
import score as s
logging.disable(logging.CRITICAL)
out = Path(sys.argv[1]); (out / "per-photo").mkdir(parents=True, exist_ok=True)
MACHINE = "Laptop, Intel Core i5-10210U, 4 cores, 20 GB memory, no graphics card used"
FILES = {"english": "held-out-web-photos", "test": "held-out-phone-photos", "foil": "tuning-foil",
         "pack": "tuning-pack", "foreign": "tuning-foreign", "blank": "no-readable-name"}
NAMES = {"english": "held-out web photos (english)", "test": "held-out phone photos (test)",
         "both": "all held-out photos (english + test)",
         **{g: f"photos used while writing v2's matcher: {g}" for g in ("foil", "pack", "foreign")},
         "blank": "photos with no readable name (blank)"}
ENGINES = {"rapidocr": "RapidOCR 3.10 (PP-OCRv6 small)", "easyocr": "EasyOCR 1.7.2"}
# seconds small, seconds large, peak memory: benchmark/results.md
SPEED = {"rapidocr": {"english": ("1.0", "", "0.3"), "test": ("", "2.8", "0.5"), "both": ("1.0", "2.8", "0.5")},
         "easyocr": {"english": ("1.7", "", "1.1"), "test": ("", "11.5", "4.5"), "both": ("1.7", "11.5", "4.5")}}
# right, partial, wrong, unsure, nothing as published in benchmark/results.md
PUBLISHED = {"rapidocr": {"english": (112,1,0,0,5), "test": (24,0,0,0,1), "foil": (36,1,0,0,1),
                          "pack": (29,1,0,0,0), "foreign": (32,0,0,0,6)},
             "easyocr": {"english": (94,1,0,0,23), "test": (7,0,0,0,18), "foil": (9,2,0,0,27), "pack": (22,0,0,0,8)}}
labels, reader, rows, ok = s.load_labels(), s.MedicineMatcher(), [], True
for engine, label_name in ENGINES.items():
    results = json.loads(Path(f"benchmark/ocr/{engine}.json").read_text("utf-8"))
    counts = {}
    for group, name in FILES.items():
        photos = sorted(p for p in results if labels.get(p, {}).get("group") == group)
        if not photos: continue
        with open(out / "per-photo" / f"{name}-{engine}.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f); w.writerow(["group", "photo", "label_ingredients", "v2_matched_names", "could_be", "verdict"])
            c = counts[group] = Counter()
            for p in photos:
                r = reader.read(s.lines_of(results[p]))
                v = s.outcome(labels[p], {m.name for m in r.matches}, bool(r.uncertain))
                if group == "blank" and v == "nothing": v = "right"
                c[v] += 1
                w.writerow([group, p, "+".join(sorted(labels[p]["ingredients"])), "+".join(m.name for m in r.matches),
                            " | ".join(" or ".join(u.candidates) for u in r.uncertain), v])
        got = tuple(c[o] for o in s.OUTCOMES)
        want = PUBLISHED[engine].get(group, (38, 0, 0, 0, 0))
        ok &= got == want
        print(engine, group, len(photos), got, "matches" if got == want else f"PUBLISHED {want}")
    counts["both"] = counts["english"] + counts["test"]
    print(engine, "both", sum(counts["both"].values()), tuple(counts["both"][o] for o in s.OUTCOMES))
    matcher = "v2 matcher, 85%, ingredient names" + (" (this is v2)" if engine == "rapidocr" else " (engine comparison only, not v2 as used)")
    for g in ("english", "test", "both", "foil", "pack", "foreign", "blank"):
        if g not in counts:
            rows.append(["v2", "", NAMES[g], 38, label_name, matcher] + [""] * 7 + ["not measured: EasyOCR was not run on these (v2 folder: benchmark/results.md)"]); continue
        c, n = counts[g], sum(counts[g].values())
        src = "v2 folder: benchmark/results.md; checked against benchmark/ocr/%s.json with scripts/v2/score_per_photo.py" % engine
        rows.append(["v2", "2026-12-22", NAMES[g], n, label_name, matcher, c["right"], f"{100*c['right']/n:.1f}",
                     c["wrong"], *SPEED[engine].get(g, ("", "", "")), MACHINE, src])
with open(out / "results.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("version,date,dataset,photos,ocr_engine,matcher,every_medicine_right,percent_right,wrong_medicine_named,seconds_small_photo,seconds_large_photo,peak_memory_gb,machine,source".split(","))
    w.writerows(rows)
print("ALL MATCH" if ok else "MISMATCH")
