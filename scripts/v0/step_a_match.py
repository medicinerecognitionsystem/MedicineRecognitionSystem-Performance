"""Step A: run v0's own text filter, name list and matcher on the EasyOCR text
saved by v2's benchmark. Run with v0's environment:

    python step_a_match.py <output.json> [number of photos]
"""
import csv, ctypes, json, os, sys, time
from pathlib import Path
from types import SimpleNamespace

if sys.platform == "win32":  # below-normal priority, so the laptop stays usable
    k = ctypes.WinDLL("kernel32"); k.GetCurrentProcess.restype = ctypes.c_void_p
    k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
    k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from folders import project
V0, V2 = project("v0"), project("v2")
sys.path.insert(0, str(V0))
os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
from django.conf import settings
from utils.helper.drug_matcher import DrugMatcher
from utils.image_processor import ImageProcessor

GROUPS = ["english", "test", "foil", "pack", "blank"]
rule = SimpleNamespace(min_confidence=settings.OCR_MIN_CONFIDENCE, min_text_length=settings.OCR_MIN_TEXT_LENGTH)
clean = lambda lines: ImageProcessor._clean_ocr_result(rule, [(None, t, s) for t, s in lines])
matcher = DrugMatcher()
saved = json.loads((V2 / "benchmark/ocr/easyocr.json").read_text("utf-8"))
rows = [r for r in csv.DictReader(open(V2 / "dataset/labels.csv", encoding="utf-8", newline="")) if r["group"] in GROUPS]
rows.sort(key=lambda r: GROUPS.index(r["group"]))
total = len(rows)
if len(sys.argv) > 2: rows = rows[: int(sys.argv[2])]
print("names", len(matcher.drug_names), "threshold", matcher.similarity_threshold, "rule", rule)
out, edge, started = {}, [], time.time()
for r in rows:
    lines = saved[r["photo"]]["lines"]
    text = clean(lines)
    out[r["photo"]] = {"names": matcher.identify_drugs(text),
                       "from": {t: m for t in text if (m := matcher.lookup(t))}}
    for t, s in lines:  # saved as exactly 25%: could really have been just above
        if s == 0.25 and len(t) > rule.min_text_length:
            edge.append([r["photo"], t, matcher.lookup(t.lower())])
took = time.time() - started
Path(sys.argv[1]).write_text(json.dumps({"photos": out, "edge": edge}, ensure_ascii=False, indent=1), "utf-8")
print(f"{len(rows)} photos in {took:.1f}s; all {total} would take about {took / len(rows) * total:.0f}s")
print("lines at exactly 25%:", edge)
