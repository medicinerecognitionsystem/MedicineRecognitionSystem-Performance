"""Counts the published results again from the answers for each photo.

    python verify.py

Needs only Python: no photos, no OCR and no other repository. It checks that the totals
follow from the per-photo files. To score the OCR text itself again, see README.md.
"""

import csv
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTCOMES = ("right", "partial", "wrong", "nothing")

# (what, files, right, partial, wrong, nothing) as published, for the 143 held-out photos
PUBLISHED = [
    ("v0", "v0/per-photo/held-out-{}-photos.csv", (51, 0, 4, 88)),
    ("v1", "v1/per-photo/held-out-{}-photos.csv", (51, 0, 3, 89)),
    ("v2", "v2/per-photo/held-out-{}-photos-rapidocr.csv", (136, 1, 0, 6)),
    ("v3, web page", "v3/per-photo/held-out-{}-photos-web-page.csv", (136, 1, 0, 6)),
    ("v3, Android app", "v3/per-photo/held-out-{}-photos-android-app.csv", (135, 2, 0, 6)),
    ("v2's matcher with EasyOCR", "v2/per-photo/held-out-{}-photos-easyocr.csv", (101, 1, 0, 41)),
]


def main() -> int:
    all_match, photo_sets = True, []
    print(f"{'':27}{'photos':>7}" + "".join(f"{o:>9}" for o in OUTCOMES))
    for name, files, published in PUBLISHED:
        rows = []
        for kind in ("web", "phone"):
            with open(HERE / files.format(kind), encoding="utf-8-sig", newline="") as file:
                rows += csv.DictReader(file)
        photo_sets.append({(row["photo"], row["label_ingredients"]) for row in rows})
        verdicts = Counter(row["verdict"] for row in rows)
        counted = tuple(verdicts[o] for o in OUTCOMES)
        matches = counted == published and sum(counted) == len(rows) == 143
        all_match &= matches
        print(f"{name:27}{len(rows):>7}" + "".join(f"{n:>9}" for n in counted)
              + ("   matches" if matches else f"   DIFFERS from {published}"))
    if any(photos != photo_sets[0] for photos in photo_sets):
        all_match = False
        print("The versions were not scored on the same photos and answers.")
    print("Everything matches the published results." if all_match else "Something does not match.")
    return 0 if all_match else 1


if __name__ == "__main__":
    sys.exit(main())
