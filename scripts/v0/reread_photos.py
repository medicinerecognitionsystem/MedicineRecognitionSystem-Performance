"""Read a few photos with v0's own EasyOCR and compare with the saved text. v0's environment.
    python reread_photos.py english_022.jpg english_025.jpg english_117.jpg
"""
import ctypes, json, os, sys
from pathlib import Path
from types import SimpleNamespace
k = ctypes.WinDLL("kernel32"); k.GetCurrentProcess.restype = ctypes.c_void_p
k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_ulong]; k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from folders import project
V0, V2 = project("v0"), project("v2")
sys.path.insert(0, str(V0)); os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
import cv2, numpy as np, torch
torch.set_num_threads(2)
from django.conf import settings
from utils.image_processor import ImageProcessor
from utils.helper.drug_matcher import DrugMatcher
p, m = ImageProcessor(), DrugMatcher()
saved = json.loads((V2 / "benchmark/ocr/easyocr.json").read_text("utf-8"))
print("cv2", cv2.__version__, "numpy", np.__version__)
for name in sys.argv[1:]:
    image = cv2.imdecode(np.frombuffer((V2 / "dataset/photos" / name).read_bytes(), np.uint8), cv2.IMREAD_COLOR)
    new = p.ocr_reader.readtext(image)          # straight to the reader: no scan or cache is saved
    old = saved[name]["lines"]
    a, b = [t for _, t, _ in new], [t for t, _ in old]
    drift = max((abs(float(n[2]) - o[1]) for n, o in zip(new, old)), default=0) if a == b else None
    names = [m.identify_drugs(p._clean_ocr_result(x)) for x in (new, [(None, t, s) for t, s in old])]
    print(name, image.shape[:2], len(a), "lines; same text:", a == b, "; largest confidence change:", drift, "; names", names[0], "saved:", names[1])
    if a != b: print("   only new:", [t for t in a if t not in b], "only saved:", [t for t in b if t not in a])
