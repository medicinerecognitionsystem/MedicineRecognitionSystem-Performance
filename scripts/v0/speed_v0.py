"""Time v0's own EasyOCR on the same eight photos, and in the same way, as v2's
benchmark/speed.py; then time v0's matching on the text, separately. v0's environment:

    python speed_v0.py english    # small
    python speed_v0.py test       # large

Calls the reader directly, so v0's OCR cache is neither read nor written.
"""
import csv, ctypes, os, statistics, sys, time
from ctypes import wintypes
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from folders import project
V0, V2 = project("v0"), project("v2")
sys.path.insert(0, str(V0))
os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
import cv2


def peak_memory_mb():  # as in speed.py
    class Counters(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + [
            (n, ctypes.c_size_t) for n in ("PeakWorkingSetSize", "WorkingSetSize", "a", "b", "c", "d", "e", "f")]
    c = Counters(cb=ctypes.sizeof(Counters))
    k = ctypes.WinDLL("kernel32")
    k.GetCurrentProcess.restype = wintypes.HANDLE
    k.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(Counters), wintypes.DWORD]
    k.K32GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb)
    return c.PeakWorkingSetSize / 1024 / 1024


group = sys.argv[1]
with open(V2 / "dataset/labels.csv", encoding="utf-8", newline="") as f:
    photos = [r["photo"] for r in csv.DictReader(f) if r["group"] == group]
photos = photos[:: len(photos) // 8][:8]
images = [cv2.imread(str(V2 / "dataset/photos" / p)) for p in photos]

started = time.perf_counter()
from utils.image_processor import ImageProcessor
processor = ImageProcessor()
processor.ocr_reader.readtext(cv2.resize(images[0], (320, 320)))
ready = time.perf_counter() - started

seconds, results = [], []
for image in images:
    started = time.perf_counter()
    results.append(processor.ocr_reader.readtext(image))
    seconds.append(time.perf_counter() - started)
peak = peak_memory_mb()

from utils.helper.drug_matcher import DrugMatcher
matcher = DrugMatcher()
started = time.perf_counter(); matcher.drug_names; names = time.perf_counter() - started
matching = []
for result in results:
    text = processor._clean_ocr_result(result)
    started = time.perf_counter()
    matcher.identify_drugs(text)
    matching.append((time.perf_counter() - started, len(text)))

print(f"v0 {group} | cv2 {cv2.__version__} | ready {ready:.1f} | median {statistics.median(seconds):.2f} | slowest {max(seconds):.2f} | peak {peak:.0f} MB")
for p, i, s, (m, n) in zip(photos, images, seconds, matching):
    print(f"  {p} {i.shape[1]}x{i.shape[0]} OCR {s:.2f}s | matching {m:.3f}s for {n} lines")
print(f"  matching median {statistics.median(m for m, _ in matching):.3f}s; loading the name list once {names:.3f}s")
