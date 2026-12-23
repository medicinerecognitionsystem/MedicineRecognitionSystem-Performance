# v2 performance record

v2 reads packets with RapidOCR and matches the text to about 1,900 ingredient names, with a
threshold of 85%. Written on 2026-12-23 from results that already existed. No photo was read
again and nothing was timed again.

**The correct answers were read from the photos by Claude, an AI model, and no person has checked
them yet.** Treat every accuracy figure here as provisional until then.

## Results: v2 (RapidOCR with v2's matcher)

| Dataset | Photos | Every medicine right | Wrong medicine named | Some right, none wrong | Nothing found |
|---|---:|---:|---:|---:|---:|
| Held-out web photos (`english`) | 118 | 112 (95%) | 0 | 1 | 5 |
| Held-out phone photos (`test`) | 25 | 24 (96%) | 0 | 0 | 1 |
| **All held-out photos** | **143** | **136 (95%)** | **0** | **1** | **6** |
| Used while writing v2's matcher: `foil` | 38 | 36 (95%) | 0 | 1 | 1 |
| Used while writing v2's matcher: `pack` | 30 | 29 (97%) | 0 | 1 | 0 |
| Used while writing v2's matcher: `foreign` | 38 | 32 (84%) | 0 | 0 | 6 |
| No readable name (`blank`) | 38 | 38 (100%) * | 0 | | 38 |

## For comparing the OCR engines: EasyOCR with v2's matcher

This is not how v2 normally runs. Only the OCR engine differs from the table above.

| Dataset | Photos | Every medicine right | Wrong medicine named | Some right, none wrong | Nothing found |
|---|---:|---:|---:|---:|---:|
| Held-out web photos (`english`) | 118 | 94 (80%) | 0 | 1 | 23 |
| Held-out phone photos (`test`) | 25 | 7 (28%) | 0 | 0 | 18 |
| **All held-out photos** | **143** | **101 (71%)** | **0** | **1** | **41** |
| Used while writing v2's matcher: `foil` | 38 | 9 (24%) | 0 | 2 | 27 |
| Used while writing v2's matcher: `pack` | 30 | 22 (73%) | 0 | 0 | 8 |
| Used while writing v2's matcher: `foreign` | 38 | not measured | | | |
| No readable name (`blank`) | 38 | 38 (100%) * | 0 | | 38 |

\* These photos show no medicine name, so finding nothing is the right answer.

No photo in either table gave the answer "Could be X or Y".

**Use the held-out rows to compare versions.** v2's matcher was adjusted while looking at the
`foil`, `pack` and `foreign` photos, so those rows favour v2. It was adjusted on RapidOCR's
text, which may favour RapidOCR a little.

## Speed and memory

| | Small web photos (about 500 pixels) | Large phone photos (up to 2000 pixels) |
|---|---:|---:|
| RapidOCR: seconds per photo | 1.0 | 2.8 |
| EasyOCR: seconds per photo | 1.7 | 11.5 |
| RapidOCR: most memory used | 0.3 GB | 0.5 GB |
| EasyOCR: most memory used | 1.1 GB | 4.5 GB |

These are medians for reading the text only, on eight photos, with one engine running at a
time. Matching and the openFDA lookup are not included. They were not measured on all the
photos in each row of `results.csv`.

## The held-out photos v2 did not get fully right

| Photo | On the packet | v2 named |
|---|---|---|
| `english_013` | bupropion | nothing |
| `english_068` | lorazepam | nothing |
| `english_073` | meloxicam, paracetamol | meloxicam only |
| `english_090` | ondansetron | nothing |
| `english_097` | potassium chloride | nothing |
| `english_123` | venlafaxine | nothing |
| `test_04` | cilnidipine, telmisartan, chlorthalidone | nothing |

**A photo counted as right can still show a wrong strength.** On `english_128`, RapidOCR read
"Warfarin 2 mg" as "2 g". Only the medicine names are scored.

## The datasets

- **Held-out web photos** (`english`): web pictures of packets, mostly clean and upright.
- **Held-out phone photos** (`test`): strips and boxes photographed by hand, many sideways.
- **`foil`, `pack`, `foreign`**: strips and boxes, web pictures, and Tunisian boxes in French.
- **`blank`**: mostly the pill side of a strip, with no readable name.

They are described in v2's `dataset/README.md`. Two details were settled after seeing the
held-out results: different names for the same salt or spelling count as right, for both
engines, and one alias (dapagliflozin) was added to the matcher.

## How it was measured

- **Date and computer:** 2026-12-22, on a laptop with an Intel Core i5-10210U, 4 cores,
  20 GB of memory, and no graphics card used.
- **Code:** the benchmark ran before v2's first commit. The matcher, name lists and
  benchmark have not changed since. In the labels, two brand names were corrected on
  2026-12-23, which changed none of the results here.
- **What was tested:** reading and matching only, not the server, openFDA or the apps.
- **Source:** the totals, times and memory are from v2's `benchmark/results.md`.
- **Per photo:** the benchmark had saved the text it read, but not each verdict. On 2026-12-23
  that text was scored again with v2's own `benchmark/score.py`. **All totals match the
  published ones exactly.** The script is `scripts/v2/score_per_photo.py`.

`per-photo/` lists each photo's answer. Files ending in `-rapidocr` are v2; files ending in
`-easyocr` are for the engine comparison only.

EasyOCR trying rotated text, and RapidOCR with v1's matcher, are in v2's
`benchmark/results.md`. They are left out here because no version works that way.

## Not measured for v2

- EasyOCR on `foreign`: 38 photos.
- Speed and memory for `foil`, `pack`, `foreign` and `blank` separately.
- Speed of a whole scan, from sending the photo to seeing the result.
- v1's own three `dataset/` photos, as a scored set.
