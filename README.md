# Performance of v0, v1 and v2

The measured results of three versions of a program that reads a photo of a medicine packet and
names the medicine. The findings are at https://medicinerecognitionsystem.github.io.

**The correct answers were read from the photos by Claude, an AI model, and no person has checked
them yet** (`dataset/labels.csv` in v2). A second, blind reading by Claude agreed on the medicines in
all 143 photos (`label-check/`), but both readings could share a mistake. Treat every accuracy figure
as provisional.

## The comparison

These 143 photos were not used to write any version's name matching.

| | v0 | v1 | v2 |
|---|---:|---:|---:|
| Reads photos with | EasyOCR | EasyOCR | RapidOCR |
| **Every medicine right, of 143** | **51 (36%)** | **51 (36%)** | **136 (95%)** |
| 118 web photos (`english`) | 48 (41%) | 48 (41%) | 112 (95%) |
| 25 phone photos (`test`) | 3 (12%) | 3 (12%) | 24 (96%) |
| Photos with a wrong medicine named | 4 * | 3 | 0 |
| Seconds to read a small photo | about 2.5 † | 1.7 | 1.0 |
| Seconds to read a large photo | 14.5 † | 11.5 | 2.8 |
| Most memory used | 4.5 GB | 4.5 GB | 0.5 GB |

\* One of the four is only two spellings of one medicine (cyclosporine and cyclosporin).

† Measured on a different day from v1 and v2, and the runs varied a lot (2.2 to 4.7 seconds for small
photos). **These figures do not show that v0 is slower than v1.** Both use the same reading program
and settings, so similar speed is expected.

- **v0 to v1: no gain in accuracy.** They read photos the same way, and their different name
  matching came out level.
- **v1 to v2: the big gain.** With EasyOCR's text unchanged, v2's name matching raises the score
  from 51 to 101. RapidOCR then raises it to 136.

## The other photos

| Every medicine right | Photos | v0 | v1 | v2 |
|---|---:|---:|---:|---:|
| `foil`: strips | 38 | 2 (5%) | 4 (11%) | 36 (95%) |
| `pack`: web pictures | 30 | 8 (27%) | 9 (30%) | 29 (97%) |
| `foreign`: Tunisian boxes in French | 38 | not measured | not measured | 32 (84%) |
| `blank`: no readable name, so finding nothing is right | 38 | 38 | 38 | 38 |

**`foil`, `pack` and `foreign` were used while writing v2's name matching, so they favour v2.** Do not
use them as the main comparison.

## What is in each folder

- `summary.md`: the results in plain language, and how they were measured.
- `results.csv`: one row per dataset, with the same columns for every version. An empty cell means
  "not measured".
- `per-photo/`: the answer for each photo.

In `v2`, the EasyOCR rows and files compare the two engines. They are not v2 as it is used.

- `label-check/`: the second reading of the correct answers, and what it found.
- `scripts/`: the scripts behind v0's results and the per-photo files.

These figures cover reading the photo and matching the name. They do not cover openFDA, the
server or the phone apps. All were measured on one laptop.

## Check the results yourself

**1. Count the totals again.** This needs only Python:

```bash
python verify.py
```

**2. Score the saved OCR text again.** Clone
[v2](https://github.com/medicinerecognitionsystem/MedicineRecognitionSystem-v2), install its
`requirements.txt`, then in its folder:

```bash
python benchmark/score.py
```

This scores v1's and v2's matchers. For v0, also clone
[v0](https://github.com/medicinerecognitionsystem/MedicineRecognitionSystem-v0) beside this folder.
Run `scripts/v0/step_a_match.py names.json` in v0's Python environment, then
`scripts/v0/step_b_score.py names.json out` in v2's, giving both files by their full path.

**3. Read the photos again.** They are not included, because they belong to their authors.
v2's `docs/ocr-engines.md` explains how to download them and run both engines. First delete the
engine's file in `benchmark/ocr/`, because photos already in it are skipped. The times depend on the
computer.

If you find a wrong answer in `labels.csv`, please open an issue in the v2 repository.
