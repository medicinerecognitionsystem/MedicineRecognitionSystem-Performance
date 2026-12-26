# v1 performance record

v1 reads packets with EasyOCR and matches the text to about 22,000 US product names.
Written on 2026-12-23 from results that already existed. No new benchmark was run.

**The correct answers were read from the photos by Claude, an AI model, and no person has checked
them yet.** Treat every accuracy figure here as provisional until then.

## Results

| Dataset | Photos | Every medicine right | Wrong medicine named | Some right, none wrong | Nothing found |
|---|---:|---:|---:|---:|---:|
| Held-out web photos | 118 | 48 (41%) | 3 | 0 | 67 |
| Held-out phone photos | 25 | 3 (12%) | 0 | 0 | 22 |
| **All held-out photos** | **143** | **51 (36%)** | **3** | **0** | **89** |
| Used while writing v2's matcher: `foil` | 38 | 4 (11%) | 1 | 2 | 31 |
| Used while writing v2's matcher: `pack` | 30 | 9 (30%) | 4 | 0 | 17 |
| Used while writing v2's matcher: `foreign` | 38 | not measured | | | |
| No readable name (`blank`) | 38 | 38 (100%) * | 0 | | 38 |
| v1's own `dataset/` photos | 3 | 3 (100%) | 0 | 0 | 0 |

\* These photos show no medicine name, so finding nothing is the right answer.

**Use the held-out rows to compare versions.** Those photos were not used to write either
matcher, though v2's notes say one alias and two scoring details were settled after seeing
the results. The `foil`, `pack` and `foreign` photos were used to write v2's matcher, so they favour v2.
Three photos are far too few to say how accurate v1 is.

## Speed and memory

| | Small web photos (about 500 pixels) | Large phone photos (up to 2000 pixels) |
|---|---:|---:|
| Seconds per photo | 1.7 | 11.5 |
| Most memory used | 1.1 GB | 4.5 GB |

These are medians for reading the text only, on eight photos of each size. Matching, the
openFDA lookup and loading the model are not included.

## The datasets

- **Held-out web photos** (`english`): web pictures of packets, mostly clean and upright.
- **Held-out phone photos** (`test`): strips and boxes photographed by hand, many sideways.
- **`foil`, `pack`, `foreign`**: strips and boxes, web pictures, and Tunisian boxes in French.
- **`blank`**: mostly the pill side of a strip, with no readable name.
- **v1's own photos**: paracetamol, ibuprofen and acetaminophen packets, in v1's `dataset/`.

The first five kinds are described in v2's `dataset/README.md`.

## How it was measured

- **Date and computer:** 2026-12-22, on a laptop with an Intel Core i5-10210U, 4 cores,
  20 GB of memory, and no graphics card used.
- **Code:** v1 as it was before its new web layout. The benchmark ran from the v2
  folder, using copies of v1's matcher and name list that were identical to it,
  and EasyOCR with v1's settings.
- **Before the later changes:** the results predate the openFDA fix and the change to v0's
  web page and Android app (2026-12-25). Neither changed the reading or matching code.
- **What was tested:** reading and matching only, not the server, openFDA or the apps.
  The original v1 also dropped a medicine when its openFDA lookup failed or found no
  label, so it could show fewer medicines in real use than this table suggests.
- **Scoring is generous to v1:** only ingredients are compared. A match to "ibuprofen
  200mg" on a 400 mg packet counts as right.
- **v1's own photos are the exception:** they went through the whole v1 server
  on 2026-12-23, after the openFDA fix, while screenshots were taken. Other programs were running, so
  no times were kept.

`per-photo/` lists each photo's answer. The benchmark had saved the text it read, but not
its verdicts, so on 2026-12-23 that saved text was scored again with the same code. The
totals match the published ones exactly. The `blank` row comes from this scoring.

Results for v1's matcher with RapidOCR, or with EasyOCR trying rotated text, are in v2's
`benchmark/results.md`. They are left out here because v1 never worked that way.

## Not measured for v1

- `foreign`: 38 photos.
- Speed and memory for v1's own photos, and for `foil`, `pack` and `blank` separately.
- Speed of a whole scan, from sending the photo to seeing the result.
