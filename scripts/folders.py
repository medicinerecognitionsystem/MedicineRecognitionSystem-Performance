"""Finds the v0, v1 and v2 projects next to this one, whether cloned from GitHub
("MedicineRecognitionSystem-v2") or kept under the original name ("MedicineRecognitionSystem v2")."""
from pathlib import Path

BESIDE = Path(__file__).resolve().parents[2]


def project(version: str) -> Path:
    for name in (f"MedicineRecognitionSystem-{version}", f"MedicineRecognitionSystem {version}"):
        if (BESIDE / name).is_dir():
            return BESIDE / name
    raise SystemExit(f"Clone MedicineRecognitionSystem-{version} into {BESIDE} first.")
