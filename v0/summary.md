# v0 performance record

v0 reads packets with EasyOCR and matches the text to about 22,000 US product names, using
`thefuzz` with a threshold of 85. Measured on 2026-12-23.

**The correct answers were read from the photos by Claude, an AI model, and no person has checked
them yet.** Treat every accuracy figure here as provisional until then.

## Results

| Dataset | Photos | Every medicine right | Wrong medicine named | Some right, none wrong | Nothing found |
|---|---:|---:|---:|---:|---:|
| Held-out web photos (`english`) | 118 | 48 (41%) | 4 | 0 | 66 |
| Held-out phone photos (`test`) | 25 | 3 (12%) | 0 | 0 | 22 |
| **All held-out photos** | **143** | **51 (36%)** | **4** | **0** | **88** |
| Used while writing v2's matcher: `foil` | 38 | 2 (5%) | 2 | 3 | 31 |
| Used while writing v2's matcher: `pack` | 30 | 8 (27%) | 3 | 0 | 19 |
| No readable name (`blank`) | 38 | 38 (100%) * | 0 | | 38 |

\* These photos show no medicine name, so finding nothing is the right answer.

**Use the held-out rows to compare versions.** The `foil` and `pack` photos were used to write
v2's matcher, so they favour v2.

## The four held-out photos counted as wrong

"Wrong" means that at least one extra name was given. In three of the four, the right
medicine was named too.

| Photo | On the packet | v0 named | Why |
|---|---|---|---|
| `english_019` | betamethasone | betamethasone, sodium phosphate | Part of the full name was taken as a second medicine |
| `english_025` | cyclosporine | cyclosporine, cyclosporin | **Two spellings of the same medicine**: not a real mistake |
| `english_098` | potassium chloride | titanium, diazoxide, potassium chloride, potassium iodide | Other words on the packet were matched |
| `english_117` | tacrolimus | tin | "Ting" was read; the medicine was missed |

The shared scoring rule does not know that cyclosporin is cyclosporine. The rule was left as
it is, so that all versions are scored alike. Counting that photo as right would give v0 52
right and 3 wrong.

## Speed and memory

| | Small web photos (about 500 pixels) | Large phone photos (1280 to 1600 pixels) |
|---|---:|---:|
| Seconds per photo | about 2.5 (runs: 2.2, 2.3, 2.6, 4.7) | 14.5 (one run) |
| Most memory used | 1.1 GB | 4.5 GB |
| Matching, kept separate | about 0.1 s | about 0.2 s, at most 0.9 s |

Seconds are medians for reading the text only, on the same eight photos of each size as v1
and v2. Loading the model, matching and the openFDA lookup are not included.

**Do not conclude from this that v0 reads more slowly than v1** (published: 1.7 and 11.5
seconds). Repeated runs of the same work varied a lot that day:

| Small photos, 2026-12-23, seconds | Runs |
|---|---|
| v0's own code, in v0's environment | 2.3, 2.6, 2.2, 4.7 |
| v2's `speed.py` with EasyOCR, in v2's environment (published: 1.7) | 1.7, 2.2, 1.9 |
| The same `speed.py`, in v0's environment | 1.9, 3.3 |

- The same program gave from 1.7 to 2.2 seconds, and in v0's environment from 1.9 to 3.3. The
  difference between v0 and v1 is not clearly larger than that spread.
- In v0's 4.7-second run, one photo took 31.8 seconds instead of about 3. Something interrupted
  it; what it was is not known. The run is kept here, not dropped.
- The large photos were timed once, with no check run beside them.
- Memory was steady in every run, and matches v1's published figures.

**Conditions:** 2026-12-23, 10:55 to 11:05. On mains power, high-performance plan, processor load
1 to 5% and 10.8 GB of memory free at the start. No emulator, server or build was running. The
Claude app, WhatsApp and a download manager were open but idle. v0's environment loads OpenCV
4.10.0 and numpy 2.1.2; v2's loads 5.1.0 and 2.5.5. Both use EasyOCR 1.7.2 and Torch 2.8.0.
Every figure is in `scripts/v0/speed-raw.txt`.

## How the accuracy was measured

- **Code:** v0 as published: its own text filter, name list, matcher and threshold.
- **The text was not read again.** It is EasyOCR's text saved by v2's benchmark on 2026-12-22,
  in v2's `benchmark/ocr/easyocr.json`. v0 uses the same EasyOCR version, models and settings.
- **Check of the saved text:** three `english` photos (022, 025 and 117) were read again with
  v0's own EasyOCR. The text was identical, and the names were the same.
- **Lines saved as exactly 25% confidence:** none of the seven matches a medicine, so rounding
  changed no result.
- **Scoring:** v2's `benchmark/score.py`, with the rules it uses for v1. Only ingredients are
  compared, so "ibuprofen 200mg" on a 400 mg packet counts as right.
- **Check of the method:** the same scripts gave v1's published result, 51 of 143 right and 3 wrong.
- **What was tested:** reading and matching only, not the server, openFDA or the app. v0 drops
  a medicine when its openFDA lookup fails or finds no label, so real use may show fewer.
- **Computer:** laptop with an Intel Core i5-10210U, 20 GB of memory, no graphics card used.

`per-photo/` lists each photo's answer. The scripts are in `scripts/v0`:
`step_a_match.py`, `step_b_score.py`, `reread_photos.py` and `speed_v0.py`.

## Not measured for v0

- Speed for `foil`, `pack` and `blank` separately, and of a whole scan from photo to result.
- **`foreign`** (38 photos): no EasyOCR text is saved for them.
