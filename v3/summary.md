# v3 performance record

v3 is v2 rewritten in C++, with the same name list and rules. The web page uses the same reading models; the phone app adds a smaller one. The web
page's server and the phone app share that code, and the phone app reads the photo on the phone itself. Written on 2026-12-26 from saved results of 2026-12-25 and 26.

The correct answers were read from the photos by Claude, an AI model. Manish Majhi then checked the medicine names on all 143
comparison photos and found no mistake.

## Results: the web page

It reads photos in full size, as v2 does. **On the 143 held-out photos it named the same medicines as v2.**

| Dataset | Photos | Every medicine right | Wrong medicine named | Some right, none wrong | Nothing found |
|---|---:|---:|---:|---:|---:|
| Held-out web photos (`english`) | 118 | 112 (95%) | 0 | 1 | 5 |
| Held-out phone photos (`test`) | 25 | 24 (96%) | 0 | 0 | 1 |
| **All held-out photos** | **143** | **136 (95%)** | **0** | **1** | **6** |
| Used while writing v2's matcher: `foil` | 38 | 36 (95%) | 0 | 1 | 1 |
| Used while writing v2's matcher: `pack` | 30 | 29 (97%) | 0 | 1 | 0 |

## Results: the Android app

To save time, it shrinks a photo until its longest side is 1000 pixels. It reads the photo again in full
size only if it found nothing. It also reads the 12 largest lines first, to show a name early.

**It mixes two reading models.** PP-OCRv6 small, the model of v2 and the web page, finds all the lines and reads
the 12 largest. If they give a name, the lighter PP-OCRv6 tiny reads the rest. Otherwise small does.

| Dataset | Photos | Every medicine right | Wrong medicine named | Some right, none wrong | Nothing found |
|---|---:|---:|---:|---:|---:|
| Held-out web photos (`english`) | 118 | 112 (95%) | 0 | 1 | 5 |
| Held-out phone photos (`test`) | 25 | 23 (92%) | 0 | 1 | 1 |
| **All held-out photos** | **143** | **135 (94%)** | **0** | **2** | **6** |
| Used while writing v2's matcher: `foil` | 38 | 37 (97%) | 0 | 1 | 0 |
| Used while writing v2's matcher: `pack` | 30 | 29 (97%) | 0 | 1 | 0 |

- The photo lost by shrinking is `test_21`: ofloxacin is named, ornidazole is not. Only 32 of the 143
  photos are larger than 1000 pixels, so this says little about large camera photos.
- We read these rows on the laptop, with the app's steps. In full size, the same code gave
  136 right, 1 partly right, 0 wrong and 6 with nothing found on a phone and in an emulator too.
- **These rows were read with small only.** That the mix gives the same names on all 211 photos follows from
  the saved text of both models, and a sample of 72 scans of 68 photos on the laptop agreed. There was no full new
  run. The rule was found on these same photos, so it still needs a test on new ones.
- No name shown early was wrong or taken back. On 4 of the 143 photos a second medicine was added later.

**Use the held-out rows to compare versions.** The rules were adjusted while looking at `foil` and
`pack` when v2 was written.

## Speed and memory against v2, on the laptop

Whole uploads to both servers, taking turns: two sessions of five rounds on 2026-12-25. Each cell has
the median of each session and, in brackets, the lowest and highest of both. The labels were already there.

| | v2 | v3 |
|---|---:|---:|
| Small photo (`english_008`) | 0.80, 0.75 s (0.73 to 1.14) | 0.79, 0.73 s (0.72 to 0.88) |
| Small photo (`english_060`) | 1.36, 1.38 s (1.31 to 1.54) | 1.29, 1.23 s (1.15 to 1.40) |
| Large photo (`test_02`) | 5.54, 5.16 s (4.93 to 6.85) | 5.67, 5.00 s (4.72 to 7.38) |
| Large photo (`test_12`) | 4.00, 3.51 s (3.19 to 4.09) | 3.76, 3.36 s (3.18 to 5.72) |
| Most memory used | 526 MB | 411 MB |

**v3 is not measurably faster than v2:** the ranges overlap. It used about 115 MB less memory at most.
Do not compare these seconds with the 1.0 and 2.8 in v2's record: those are other photos, and only the
reading was timed. For that reason the time and memory columns in `results.csv` are empty.

### Mixes that were rejected

- **Tiny also finds the lines:** Betamethasone became Methadone, a different medicine, on two photos: one of the
  143 and one of the 68 others. This was the fastest mix: 1.32 seconds against 2.74 with small only, the median of
  32 large photos on the laptop.
- **Tiny always reads the rest:** one medicine was lost on each of two photos.

## Speed on a phone

An OPPO A5 Pro, a budget phone. **From the tap, the name takes about 6 seconds.**

### What a user waits: the real app

From the tap to the name on the screen, on 2026-12-26. Two photos of camera size (`test_23` and `test_24`) took the place of
the camera's own photo, after the camera had really taken one. Both versions of the app took turns:

| | Tap to the name, median | Lowest and highest | Whole packet read | Scans |
|---|---:|---:|---:|---:|
| Camera and fast animation running while reading | 12.9 s | 11.0 to 14.2 | 14.9 to 17.0 s | 4 |
| Now | 6.0 s | 5.4 to 7.3 | 8.2 to 9.1 s | 5 |

- **The camera and the animation caused more than half of the wait.** The animation redrew the screen 90 times a second, and the
  live camera picture kept about 3.5 of the phone's 8 cores busy. Now the camera and its light stop while a photo is read, and the
  animation is drawn 25 times a second.
- The tests of reading alone, further down, do not show this, because they leave out the app's screen.

**One real packet,** a worn strip with ibuprofen and paracetamol, scanned four times with the current app:

| | 1 | 2 | 3 | 4 | Median |
|---|---:|---:|---:|---:|---:|
| Tap to the name | 5.6 s | 6.3 s | 5.6 s | 5.5 s | 5.6 s |
| Whole packet read | 7.3 s | 6.4 s | 6.8 s | 5.6 s | 6.6 s |

- About 1.2 seconds of it is taking the photo.
- This is one packet on one phone. It shows how long a scan takes, not how often it is right.

**Six real packets,** ten scans in airplane mode on 27 December 2026, with the app that has its descriptions stored:

| | Median | Eight scans | Two scans |
|---|---:|---:|---:|
| Tap to the name | 5.9 s | 4.9 to 6.6 s | 11.1 and 11.4 s |

- Every name was right. We did not find out why two scans took longer.
- A stored description takes about 1 millisecond. Asking openFDA took 1.1 seconds for one ingredient (median of 16 lookups, 8
  ingredients, over Wi-Fi).

- A real scan with a much earlier version took about 22 seconds.

## Reading only, on a phone

**A user waits longer than these times.** They leave out the camera, taking the photo and the app's screen. They
compare ways of reading, on saved photos shrunk to 1000 pixels. The two tests were separate runs, on other photos and
with the phone at another temperature, so do not combine their times.

### Small only, or small and tiny

Ten large photos on 2026-12-26, read both ways in turn, in two rounds:

| | First name, median of eight | Everything read, median of eight | All ten photos, everything read |
|---|---:|---:|---:|
| Small only | 3.9 s | 10.1 s | 99.8 s |
| Small and tiny (now) | 3.9 s | 5.6 s | 68.1 s |

- The eight are the photos whose largest lines gave a name. The other two, `test_20` and `foil_00`, gained nothing.
- The names were the same both ways on all ten photos.
- The mix used about 10 MB more memory, and makes the app 4.5 MB bigger.

### Largest lines first

Earlier runs on 2026-12-25 and 26, with small only. Six large photos:

| | Time to the name, median | All six photos, every line read |
|---|---:|---:|
| Every line read, then the name | 11.0 s | 64.6 s |
| Largest lines first | 4.8 s | 66.2 s |

- **The name came sooner, but this step did not make reading everything faster.**
- The phone was cooler in the later run (27 to 30 °C, against 33 to 37 °C). That may explain a small part.
- On one of the six, `test_20`, the largest lines had no name, and it came after 16.6 seconds.

### Memory

- At most 742 MB of memory was used while reading the 143 photos in full size, with small only.

## How it was measured

- **Laptop:** Intel Core i5-10210U, 4 cores, 20 GB of memory, no graphics card used.
- **Accuracy:** `per-photo/` lists each photo's answer. Files ending in `-web-page` and `-android-app`
  are the two ways above. `scripts/v3/score_per_photo.py` made them from the saved answers, with v2's
  own `benchmark/score.py`.
- **After the measurements** the medicine's strength was removed from the answer. The names and the
  confidence stayed the same on 1,753 saved readings. Speed and memory were not measured again.
- **openFDA is not part of the times.** Both servers already had the labels.

## Not measured for v3

- `foreign` and `blank`: 38 photos each.
- The accuracy on real packets. One packet was scanned, only to see how long it takes.
- The mix of models in a full run over the 143 photos, or on new photos.
- The iPhone app. It passes its tests in a simulator, but has not been tried on an iPhone.
