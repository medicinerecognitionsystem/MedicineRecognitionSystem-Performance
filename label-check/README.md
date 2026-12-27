# Check of the correct answers in labels.csv

**This is a second reading by Claude, not a human check.** The saved answers also came from Claude, so both readings could share the same mistake.

**Update, 2026-12-26:** Manish Majhi has now compared the medicine names on all 143 photos with the saved answers, by eye, and found no
mistake. Strengths and brands were not part of that check.

I opened all 143 comparison photos (118 `english`, 25 `test`) and wrote down what I saw before looking at the saved answers. None was skipped. The other photo groups were not checked. Nothing in the project was changed.

**Update, 2026-12-23:** two brand spellings were corrected in v2's `dataset/labels.csv`: `test_15` is `mefkal` (was `meftal`) and `english_085` is `ofloglee` (was `oflaglee`). Nothing else in that file was changed. With the same saved OCR text, RapidOCR's brand names read letter for letter go from 117 to 118 of 124 (94% to 95%). EasyOCR's brand figures and every "every medicine right" figure stay the same. The rest of this page describes the check as it was before the correction.

## Result

| | Agree | Different | Unclear |
|---|---:|---:|---:|
| **Active ingredients** | **143** | **0** | **0** |

I found no mistake that would change the "every medicine right" score.

| | Agree | Saved answer differs or can't be confirmed | Saved blank, but I read something | Blank in both |
|---|---:|---:|---:|---:|
| Strength | 89 | 2 | 48 | 4 |
| Brand | 121 | 3 | 13 | 6 |

Brand counts as agreed when the saved short name is part of the brand I read.

Six photos have a strength or brand that was hard to read, although the ingredient is clear: `english_039`, `english_063`, `english_073`, `english_083`, `english_110`, `english_119`.

## Ingredient differences (these would affect accuracy)

None.

Only the spelling or name differs in these photos. They are the same medicine and count as agreed:

| Photo | Saved | Printed on the packet |
|---|---|---|
| `test_23` | amoxicillin, clavulanic acid | Amoxycillin, Potassium Clavulanate |
| `english_047`, `english_048` | furosemide | Frusemide |
| `english_071`, `english_072` | magnesium sulfate | Magnesium Sulphate |

In another 57 photos I also wrote down the salt, for example "metformin hydrochloride" where the saved answer says "metformin". Same medicine.

## Strength and brand differences (these do not affect the "every medicine right" score)

| Photo | Saved | My reading | What the packet shows | Which I think is right |
|---|---|---|---|---|
| `test_15` | brand `meftal` | Mefkal-Spas | MEFKAL-SPAS, with a K | **Mine.** Likely mistake |
| `english_085` | brand `oflaglee` | Ofloglee OZ | Ofloglee, with an o after the l | **Mine.** Likely mistake |
| `english_119` | brand `terbihelp` | Terbikelp-250 | The letter is blurred: h or k | **Not sure.** The saved answer may well be right |
| `english_063` | strength 2 mg | Too blurred | One blurred digit and "mg" in small print | **Not sure.** 2 mg can't be confirmed from this photo |
| `english_089` | strength 4 mg | 4, in the brand name | The box says only "Ondup-4". "4mg" is in the seller's caption below the box | **The amount is right,** but I can't see "mg" on the packet |

### Strength saved as blank

Most of these look like a choice, not a mistake. `dataset/README.md` does not explain the rule, so a sentence there would help.

**12 photos where a strength is printed with its unit.** These are the most likely omissions. For the two injections (`english_015`, `english_016`) and the photo of two boxes (`english_117`), leaving it blank may be deliberate.

| Photo | Medicine | Strength I read |
|---|---|---|
| `test_24` | amlodipine (besilate) | 5 mg |
| `english_015` | carboplatin | 450 mg/45 ml |
| `english_016` | carboplatin | 450 mg/45 ml |
| `english_019` | betamethasone (sodium phosphate) | 1.0 mg |
| `english_039` | fexofenadine hydrochloride | 180 mg |
| `english_074` | meloxicam | 100 mg |
| `english_093` | pantoprazole (sodium) | 40 mg |
| `english_094` | pantoprazole (sodium) | 40 mg |
| `english_097` | potassium chloride | 600 mg |
| `english_098` | potassium chloride | 600 mg |
| `english_117` | tacrolimus | 0.5 mg and 1 mg (two boxes) |
| `english_131` | zolpidem (tartrate) | 10 mg |

**19 photos where I could read the number but not a clear unit,** mostly because it is only part of the brand name. Blank is reasonable here.

| Photo | Medicine | What I read |
|---|---|---|
| `english_008` | amlodipine besylate | 5 (from the brand Amlode-5; no mg printed) |
| `english_010` | azithromycin | 500 (Azirio-500; 500 mg faint in small print) |
| `english_032` | methotrexate | 10 (from the brand Folitrax-10; no mg printed) |
| `english_041` | fluoxetine | 20 (from the brand Fluxitime-20; no mg legible) |
| `english_065` | loratadine | 10 (from the brand Lor-10; no mg printed) |
| `english_084` | linagliptin | 2.5 (from the brand Modulin 2.5; mg blurred) |
| `english_086` | ofloxacin | 400 (from the brand Oflomac 400; no mg printed) |
| `english_090` | ondansetron | 4 (from the brand Ondem-4; no mg legible) |
| `english_091` | oxazepam | 10 (from the brand Anxozap 10; no mg printed) |
| `english_092` | oxazepam | 30 (from the brand Anxozap 30; no mg printed) |
| `english_100` | prednisolone | 10 (from the brand Pe-Solon-10; no mg printed) |
| `english_103` | propranolol hydrochloride | 40 (from the brand Procop 40; no mg printed) |
| `english_108` | rofecoxib | 25 (unit hidden behind the strip) |
| `english_110` | rosuvastatin calcium | 10 (from the brand; no mg legible) |
| `english_115` | spironolactone | 25 (from the brand Aldactone 25; no mg legible) |
| `english_116` | spironolactone | 25 (from the brand Vrilactone 25; no mg legible) |
| `english_119` | terbinafine hydrochloride | 250 (from the brand; no mg printed) |
| `english_120` | terbinafine | 250 (from the brand Terkey-250; no mg legible) |
| `english_130` | zolpidem | 10 (from the brand Zoltrate-10; no mg printed) |

**17 photos with two or three medicines.** Every combination is saved without a strength, so this looks deliberate.

| Photo | Medicines | Strengths I read |
|---|---|---|
| `test_01` | dapagliflozin + sitagliptin + metformin (hydrochloride) | 10 mg + 100 mg + 1000 mg |
| `test_04` | cilnidipine + telmisartan + chlorthalidone | 10 mg + 40 mg + 12.5 mg |
| `test_05` | sitagliptin (phosphate) + metformin (hydrochloride) | 50 mg + 500 mg |
| `test_07` | ofloxacin + ornidazole | 200 mg + 500 mg |
| `test_15` | mefenamic acid + dicyclomine (hydrochloride) | 250 mg + 10 mg |
| `test_16` | rabeprazole (sodium) + domperidone | 20 mg + 30 mg |
| `test_19` | cefixime + ofloxacin | 200 mg + 200 mg |
| `test_20` | pantoprazole (sodium) + domperidone | 40 mg + 30 mg |
| `test_21` | ofloxacin + ornidazole | 200 mg + 500 mg |
| `test_22` | amlodipine (besilate) + atenolol | amlodipine strength hidden by sticker + 50 mg |
| `test_23` | amoxycillin + potassium clavulanate (clavulanic acid) | 500 mg + 125 mg |
| `english_043` | vilanterol + fluticasone furoate + glycopyrronium | 25 mcg + 100 mcg + 50 mcg |
| `english_053` | mifepristone + misoprostol | 200 mg + 200 mcg |
| `english_070` | losartan potassium + amlodipine besilate | 50 mg + 5 mg |
| `english_073` | meloxicam + paracetamol | too blurred to read surely (looks like 100 mg + 1500 mg) |
| `english_083` | linagliptin + metformin (HCl) | metformin 500 (M-500 on the box); linagliptin strength too blurred to read |
| `english_087` | omeprazole + domperidone | 20 mg + 10 mg |

### Brand saved as blank

13 photos. Some may be deliberate, because the brand is very short or is the medicine's own name (`test_14`, `english_038`). Stugico, Fluoxine, Metfor and Healthy Para look like omissions.

| Photo | Medicine | Brand I read |
|---|---|---|
| `test_10` | cinnarizine | Stugico-25 |
| `test_14` | naproxen | Naproxen-250 |
| `test_17` | pantoprazole (sodium) | Pan 20 |
| `test_26` | paracetamol | P-500 |
| `english_038` | fentanyl (citrate) | Fentanyl |
| `english_039` | fexofenadine hydrochloride | Fexy 180 |
| `english_042` | fluoxetine | Fluoxine |
| `english_065` | loratadine | Lor-10 |
| `english_075` | metformin hydrochloride | Metfor |
| `english_093` | pantoprazole (sodium) | Pan 40 |
| `english_094` | pantoprazole (sodium) | Pan 40 |
| `english_096` | paracetamol | Healthy Para-500 |
| `english_110` | rosuvastatin calcium | Okrostin-10 |

## Which figures could change

- **Every medicine right:** none of the differences above affects it.
- **Brand names read letter for letter (73%, 73%, 94% of 124):** the two brand spelling mistakes could each change a result by one photo per OCR engine, and `english_119` could too. Filling in blank brands would also change the total of 124.
- **Strength results in `benchmark/results.md`:** `english_063` and `english_089` are used there if the medicine was found. The text describes the figure as covering photos where "one strength is printed", but it covers only photos with a saved strength, so up to 12 more could belong in it.

I did not recalculate anything.

## Files

- `readings.csv`: my blind readings, unchanged since before the comparison. `confidence` is about the ingredient names; doubts about strength or brand are in `strength_read` and `note`.
- `compare.py`: the comparison script. It only reads files.
