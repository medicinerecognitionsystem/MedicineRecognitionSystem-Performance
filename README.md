# Performance of v0, v1, v2 and v3

Test results for the four versions of the Medicine Recognition System, which reads a photo of a medicine packet and
names the medicine. The [website](https://medicinerecognitionsystem.github.io) shows the main findings.

Claude, an AI model, read the correct answers from the photos
(`dataset/labels.csv` in v2). A second blind reading, also by Claude, found the same medicines in all 143 photos
(`label-check/`). Manish Majhi then compared all 143 photos with the saved answers and found no wrong medicine name.

## The comparison

These 143 photos were not used to write any version's name matching.

| | v0 | v1 | v2 | v3, web page |
|---|---:|---:|---:|---:|
| Reads photos with | EasyOCR | EasyOCR | RapidOCR | RapidOCR, in C++ |
| **Every medicine right, of 143** | **51 (36%)** | **51 (36%)** | **136 (95%)** | **136 (95%)** |
| 118 web photos (`english`) | 48 (41%) | 48 (41%) | 112 (95%) | 112 (95%) |
| 25 phone photos (`test`) | 3 (12%) | 3 (12%) | 24 (96%) | 24 (96%) |
| Photos with a wrong medicine named | 4 * | 3 | 0 | 0 |
| Seconds to read a small photo | about 2.5 † | 1.7 | 1.0 | as v2 ‡ |
| Seconds to read a large photo | 14.5 † | 11.5 | 2.8 | as v2 ‡ |
| Most memory used | 4.5 GB | 4.5 GB | 0.5 GB | 0.4 GB ‡ |

\* One of the four is only another spelling of the same medicine (cyclosporine and cyclosporin).

† Measured on a different day, and the runs varied a lot (2.2 to 4.7 seconds for small photos). v0 and v1 read photos
with the same program and settings, so **this does not show that v0 is slower.**

‡ Measured with whole uploads to the v2 and v3 servers, taking turns. v3 was not measurably faster, and used 411 MB
at most against v2's 526 MB. See `v3/summary.md`.

- **v0 to v1:** the same accuracy. Both read photos the same way, and the new name matching did no better.
- **v1 to v2:** the new name matching alone raises the score from 51 to 101. RapidOCR raises it to 136.
- **v2 to v3:** the same answers. v3 is v2 rewritten in C++, so that a phone can run it without a server.
- **v3's Android app:** 135 right, 2 partly right, 0 wrong and 6 with nothing found. It shrinks photos to 1000 pixels to
  save time. These figures are from before it got a second, smaller reading model. The saved text gives the same names with
  both, but there was no full new run. On a budget phone the name appears about 6 seconds after the tap. The app has been
  tried on six real packets.

## The other photos

| Every medicine right | Photos | v0 | v1 | v2 | v3, web page |
|---|---:|---:|---:|---:|---:|
| `foil`: strips | 38 | 2 (5%) | 4 (11%) | 36 (95%) | 36 (95%) |
| `pack`: web pictures | 30 | 8 (27%) | 9 (30%) | 29 (97%) | 29 (97%) |
| `foreign`: Tunisian boxes in French | 38 | not measured | not measured | 32 (84%) | not measured |
| `blank`: no readable name, so finding nothing is right | 38 | 38 | 38 | 38 | not measured |

We used `foil`, `pack` and `foreign` while writing the name matching of v2 and v3, so these results favour both. **Compare the
versions with the 143 photos above.**

## What is in each folder

- `summary.md`: the results, and how we measured them.
- `results.csv`: one row per dataset, with the same columns for every version. An empty cell means
  "not measured".
- `per-photo/`: the answer for each photo.

In `v2`, the EasyOCR rows and files compare the two engines. They are not v2 as it is used.
In `v3`, the files ending in `-web-page` and `-android-app` are its two ways of reading.

- `label-check/`: the second reading of the correct answers, and what it found.
- `scripts/`: the scripts behind v0's results and the per-photo files of v2 and v3.

These figures cover reading the photo and matching the name. They do not cover openFDA. The
summaries of v2 and v3 also have times on a phone, and v3's has times for a server. All other times come from one laptop.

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
v3 has no saved text here: its `core/README.md` explains how to read the photos and score them.

**3. Read the photos again.** They are not included, because they belong to their authors.
v2's `docs/ocr-engines.md` explains how to download them and run both engines. First delete the
engine's file in `benchmark/ocr/`, because photos already in it are skipped. The times depend on the
computer.

If you find a wrong answer in `labels.csv`, please open an issue in the v2 repository.
