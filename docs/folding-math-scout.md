# Folding-math scout: folding, vectors and origami-like transforms for compression and recovery

Date: 2026-11-03; second pass 2026-11-05; FS-2 2026-11-29  
Owner: FoldCrypt project  
Status: research watch, running alongside FoldAudio. **Not a pivot.** FoldAudio and ShockDAQ stay the product and science direction (NOTES #10). FS-1 (2026-11-04) closed QTT-as-predictor for vibration; this watch continues only for ideas that are not QTT-as-predictor.  
Bar: an idea scores **BIG** only if it could plausibly beat ordinary compressors (xz / zstd / gzip at max level, *and* a fair quantized baseline) on structured data we actually hold, with recovery we can measure. Being elegant is not enough.

---

## Plain-language summary

- **The question.** Can "folding" a long signal or an irregular sheet into a small square, then unfolding it, store it in fewer bytes than ordinary zip-type tools?
- **What already exists.** The closest real math was the **quantized tensor train (QTT)**. You reshape a list of 2^d numbers into a d-fold stack of 2×2 "creases", then keep only the few patterns that matter. Mathematicians have used it since 2009–2011 to shrink smooth functions and physics problems. It is **well known in numerical maths**, so it is not ours to claim. Other folding ideas (origami fold-and-cut, folding a 3D mesh flat onto a square image, hashing that "folds" a long vector onto a short one) are real and published, but none gives a compression lever for our data.
- **FS-1 (done 2026-11-04).** The hybrid "fold the tones, zip the noise" test **failed** on seven pinned CWRU records: 0/7 wins against a fair predictor baseline. QTT was acting as a weak predictor; an ordinary order-2 linear predictor does the same job better. That closes QTT-as-predictor for vibration with a receipt.
- **Second pass today (2026-11-05, docs only).** Aimed at the imprint / irregular→square ask that the first table under-covered. Found recent physical origami that packs a shell into a small folded state and unfolds it, plus craft encodings and irregular-*tensor* (not geometric) compressors. None transfer to beating zip on 1D vibration. No new MID, no smoke probe.
- **FS-2 (done 2026-11-29).** Storing a folding front end's samples losslessly costs the same as storing the unfolded signal when the slew condition holds (33 cells, at most 0.01 % more). Where the slew condition fails, the folded stream costs a median 2.3 % more. Naive coding of the folded stream was predicted to cost at least 10 % more than wrap-aware coding; that failed on 97 of 126 cells, because on most records the prediction residual is already large compared with the fold step. Balrogg (Ogg Vorbis/Opus recompression) parked: it works on lossy codec bitstreams, not on raw or folded samples.
- **Verdict.** Still nothing BIG. Watch stays open at low cadence for non-QTT-as-predictor folding math only.
- **No crypto claims.** Nothing here is encryption or security. Folding is compression / geometry math only.

---

## Abstract

We surveyed published mathematics that compresses or recovers data by folding, reshaping, or origami-like transforms. The aim was an idea that could beat general-purpose compressors on the structured, real-valued sensor data FoldCrypt already holds (CWRU 48 kHz, Paderborn 64 kHz vibration). Eleven candidates were scored BIG/MID/NO on 2026-11-03. The strongest was quantized tensor-train (QTT) folding (Khoromskij 2011; Oseledets 2011). An exploratory smoke probe found plain QTT 7.2–12.2× larger than fair quantized + xz/bz2 on two CWRU records. The pre-registered hybrid FS-1 ran on 2026-11-04 and **falsified** H1 (0/7 CWRU wins at ≤ 0.95× vs an LPC2 predictor baseline; median ratio 1.021; F1–F3 all fire). QTT-as-predictor compression is closed for vibration of this kind. A second, light pass on 2026-11-05 targeted the imprint / irregular→square request and non-QTT folding compression for 1D sensor data (2024–2026). Five further candidates were scored; all **NO**. No new MID earned a smoke probe. The watch continues at low cadence for ideas that are not QTT-as-predictor. FS-2 (2026-11-29, §4c) measured the lossless storage cost of a folding front end's integer samples on the same 25 pinned records: with a wrap-aware predictor the folded stream costs the same as the unfolded signal where the slew condition holds (C/A ≤ 1.0001 on 33 cells) and a median 2.3 % more where it fails; the pre-registered fold penalty for naive coding (≥ 10 %) was falsified.

## 1. Problem statement

Request (2026-10-27): scout folding, vector and origami-like math for compression and recovery. Examples: folding an irregular shape into a square, keeping a small imprint of a 2D sheet by folding, unfolding back to a complex shape. Look for under-explored folding math that could beat ordinary compressors on structured data.

Engineering restatement. Given a real-valued record x ∈ ℝ^N (N = 2^d), find a fold map F (reshape / permutation / modulo / sketch) and a compact model of F(x) such that

- bytes(model) < bytes(best general-purpose coder on a fair quantization of x), at
- matched reconstruction error (relative ℓ2, and max-abs where stated), with
- an inverse (unfold) that is deterministic and measurable.

"Fair" baseline means quantizing x to the same error budget first. Comparing a lossy fold to *lossless* xz on float64 bytes would flatter the fold, and that comparison is not allowed here.

## 2. Search method

- WebSearch + WebFetch, 2026-11-02/03. Query families: quantized tensor train / quantics / "multifolding"; tensor-train decomposition; tensor compression of scientific data (Tucker, TTHRESH); MPS image compression; space-filling-curve reordering; fold-and-cut / computational origami; geometry images (mesh → square); count sketch / folded hashing; modulo / unlimited sampling as source coding; compressed sensing with QTT; DNA-origami storage.
- Every citation below was **opened** by me (abstract page, publisher page or author PDF) unless marked **unverified**. Search-result snippets alone do not count as opened.
- Existing in-tree scouts were checked first so nothing is repeated: `docs/bigger-problem-scout.md` and `docs/coldwar-pivot-scout.md` (2026-10-02). They do not cover tensor/folding compression. They already cite Unlimited Sampling (Bhandari et al.) for FoldAudio, and they scored DNA-origami archival NO→watch.
- Scoring: **BIG** = plausible win against the bar above on our data, and not already standard practice. **MID** = real and relevant, but either well known or unproven on data like ours. **NO** = no compression lever for our data, or wrong domain.

## 3. Ideas and scores

| # | Idea (what "folds") | Score | One plain sentence | Already well known? |
|---|---|---|---|---|
| 1 | **QTT / TT-SVD:** reshape a 2^d record into a 2×2×…×2 tensor and keep a low-rank tensor train [3][4] | **MID** | Very small for smooth or few-tone signals, but our smoke probe says real vibration is too noisy for it to beat round-then-xz. | Yes. Standard in numerical tensor methods since 2009–2011; applying it to measured vibration against general coders looks little-tested (not proven absent). |
| 2 | **Hybrid:** QTT for the structured part + baseline-coded residual (our variant of #1) | **MID → closed (FS-1 falsified, §4b)** | Was the only QTT variant that could plausibly win; FS-1 showed it is a weaker predictor than LPC2. | The parts are known; we did not find this exact pairing benchmarked on bearing vibration before FS-1. |
| 3 | **Modulo / unlimited sampling** as a source code (fold the amplitude, unwrap later) [1][2] | **MID** | This is already FoldAudio's core. The Modulo-PCM lineage it cites treats folding as source coding, so it is not new territory for us. | Yes (Ericson–Ramamoorthy Modulo-PCM 1979 is cited in [2]; Bhandari et al. 2017–2020). |
| 4 | **Tucker / HOSVD bit-plane coding (TTHRESH)** [6] | **MID** | Beats zfp/sz on 3D simulation grids at medium-high ratios, but our records are 1D, and folding 1D into 3D gives you #1 again. | Yes (IEEE TVCG). |
| 5 | **MPS image compression** (quantum-inspired) [5] | **NO** | The author's own conclusion is that gzip is vastly better unless the image has a definite block structure. | Yes (2005). |
| 6 | **Hilbert / Z-order reordering before compression** [10][11] | **NO** | Helps 2D/3D grids and AMR meshes by tens of percent, but a 1D time series is already in its best order. | Yes. |
| 7 | **Geometry images:** cut a 3D mesh, fold it flat onto a square, then image-code it [7] | **NO** | The literal "irregular → square" idea, but it is for surface meshes, and we have no meshes. | Yes (SIGGRAPH 2002). |
| 8 | **Fold-and-cut / computational origami** [8][9] | **NO** | Beautiful theorems about which shapes one cut can make; no byte-saving lever. | Yes. |
| 9 | **Count sketch / folded hashing** (fold a long vector onto a short one with random signs) [12] | **NO** | Keeps big items and approximate statistics, but cannot unfold back to the original; lossy summary only. | Yes (ICALP 2002). |
| 10 | **QTT compressed sensing** (Walsh–Hadamard measurements of a QTT signal) [13] | **MID (watch)** | Interesting 2026 theory for measuring few samples of a folded signal, but synthetic-only, noiseless, and it assumes ranks are known. | New (2026); watch only. |
| 11 | **DNA-origami storage (dNAM)** [14] | **NO** | "Origami" here is wet-lab DNA scaffolds with fountain/parity codes; wrong domain, same NO→watch as the 2026-10-02 scout. | Yes. |

Nothing scored BIG. The honest headline is that the folding maths that compresses (QTT/TT) is already known and works for smooth, low-rank signals. Our measured signals are dominated by broadband content, so folding has nothing to exploit. FS-1 (§4b) later closed the hybrid QTT-as-predictor variant for vibration of this kind.

### Exploratory smoke probe (2026-11-03): not the pre-registered test

Script `scripts/probe_qtt_compress.py`, log `artifacts/folding-scout/qtt-probe-2026-11-03.log` (seed 20261103, wall time ~24 s on one CPU, CWRU cache read only after the SHA-256 check, no download).

Setup: first 2^17 = 131 072 samples (mean removed). Baseline: uniform quantizer, step q = √12·ε·rms(x), integers coded with xz -9e / bz2 -9 / zlib -9, raw or first-differenced, smallest kept. QTT: TT-SVD (Oseledets Alg. 1) with truncation set so the target equals the baseline's measured relative error, cores stored as float32 and coded with xz -9e. zstd is **not installed** on the box and was not used in the probe. It is required in the pre-registered test.

| Signal | ε = 1e-2 | ε = 3e-3 | ε = 1e-3 | QTT max rank |
|---|---|---|---|---|
| Control: 3 tones, no noise | **0.27** | **0.16** | **0.11** | 6 |
| Control: 3 tones + 40 dB white noise | 10.51 | 14.79 | 11.19 | 145–255 |
| CWRU 97 (normal, 48 kHz) | 11.56 | 8.96 | 7.18 | 254–256 |
| CWRU 238 (outer race 0.021 in, 48 kHz) | 12.23 | 11.73 | 9.35 | 202–254 |

Cells are QTT bytes ÷ best-baseline bytes (< 1 means QTT wins). Caveats, both of which favour the baseline: (i) the TT-SVD per-unfolding error split is conservative, so QTT landed at 1.6–3.2× *lower* error than the baseline on the CWRU records (not tuned to equal error); (ii) the QTT cores were not quantized. Neither caveat closes the gap. On the CWRU records the TT parameter count (166 k–293 k values) already exceeds the sample count (131 k), so even 1 byte per parameter would be larger than the best baseline (51–153 kB). Reading: plain QTT is effectively closed for raw vibration. Only a structured-part variant remains worth a test.

## 4. Pre-registered next experiment (run 2026-11-04, see §4b)

**ID:** FS-1 (folding scout, hybrid QTT). Thresholds below were fixed on 2026-11-03, before any FS-1 number existed. Result in §4b.

**Hypothesis H1.** Split each record into a structured part s and a residual r = x − s, where s is the QTT approximation of x at a fixed low max-rank R ∈ {4, 8, 16}, chosen per record by smallest total bytes. That choice is part of the coder and is charged in the byte count. Code s as quantized QTT cores and r with the same quantizer + general coder as the baseline. The hybrid is then smaller than the best fair baseline at matched error.

**Measurable prediction.** At a fixed target relative ℓ2 error ε = 3·10⁻³ (with max-abs error also reported), hybrid bytes ≤ 0.95 × best-baseline bytes on **≥ 4 of the 7** pinned CWRU 48 kHz records.

**Baselines (all must run; best one per record is the comparator).**
- Uniform quantizer to the same measured error, then `zstd -19 --ultra -22` (CLI or Python `zstandard`; must be installed and version-logged), `xz -9e`, `gzip -9`, `bz2 -9`, each on raw and first-differenced integers.
- Fair quantized baseline with a predictor: the same quantizer plus an order-2 linear predictor residual, then the same coders. This guards against "folding" only helping because the baseline lacked a predictor.

**Data.** The 7 pinned 48 kHz CWRU drive-end records (97, 109, 122, 135, 213, 226, 238), first 2^17 samples, SHA-256 checked, no download. Secondary (reported, not counted for H1): 4 Paderborn KA04 `_1` records (spike-free) at 64 kHz, 2^17 samples.

**Error matching.** Bisect the quantizer step of the residual coder so the hybrid's measured relative error is within ±2 % of the baseline's. Report both errors. Byte counts include every header the decoder needs (shapes, ranks, quantizer steps, R).

**Controls.**
- Positive: noiseless three-tone signal from the probe. The hybrid must beat the baseline there; if it does not, the run is INVALID (pipeline bug), not a FAIL.
- Negative: white Gaussian noise (seed fixed). The hybrid must *not* beat the baseline by more than 5 %; if it does, the run is INVALID (byte accounting bug).

**FAIL criteria (any one ⇒ H1 falsified and the folding-compression line is closed for vibration with that receipt).**
- F1: hybrid ≤ 0.95 × baseline on fewer than 4 of the 7 CWRU records.
- F2: hybrid wins only because the baseline lacks the order-2 predictor (wins vanish against the predictor baseline).
- F3: the median hybrid/baseline ratio across the 7 records is ≥ 1.00.

**Budget.** Single CPU, < 15 min total, no GPU (not needed at this size). Script in `scripts/`, log in `artifacts/folding-scout/`, prereg file committed before the first run.

**Expected outcome (stated now).** The probe suggests FAIL: the structured part of a bearing record (shaft and bearing-defect harmonics) is a small share of its energy. A FAIL is still a useful receipt. It would close "folding beats zip" for this data class with numbers instead of opinion.

## 4b. FS-1 result (run 2026-11-04): H1 FALSIFIED

Code `foldcrypt/fs1.py` (encoder and decoder; every byte count is the length of a stream that is decoded back, and the error is measured on the decoded samples), run script `scripts/fs1_hybrid_qtt.py`, tests `tests/test_fs1_hybrid_qtt.py`. Implementation details were fixed in `artifacts/folding-scout/prereg-2026-11-04-fs1.md` (commit f5a30b0) before any FS-1 number. zstd: Python `zstandard` 0.25.0, libzstd 1.5.7, level 22. CPU, 80 s wall time.

**First run INVALID** (`artifacts/folding-scout/fs1-2026-11-04-first.log`, code badc77e). The positive control failed (hybrid/baseline 1.597 on noiseless tones). Cause, confirmed: when the QTT part alone was already more accurate than the target (three tones at R = 8), the residual-step search could not raise the error into the ±2 % window and the encoder silently dropped that setting. Amendment A (same prereg file, commit b0b4479, before the re-run) keeps such settings with an all-zero residual and their lower error. The first run's CWRU numbers had been seen; the fix cannot apply to them (their QTT part alone is far above the target error), and the re-run repeated all 7 CWRU rows byte for byte.

**Valid run** (`artifacts/folding-scout/fs1-2026-11-04.log`). Both controls passed: noiseless tones 0.140 (hybrid wins, as it must); white noise 1.007 (no win, as it must).

| CWRU record (48 kHz, drive end) | Best baseline (bytes, choice) | Hybrid (bytes, choice) | Hybrid ÷ baseline | Hybrid ÷ no-predictor baseline |
|---|---|---|---|---|
| 97 normal | 109 539, LPC2 + xz | 104 978, R8 float16 | 0.958 | 0.883 |
| 109 inner race 0.007 in | 90 163, LPC2 + xz | 91 453, R4 float16 | 1.014 | 0.913 |
| 122 ball 0.007 in | 79 179, LPC2 + xz | 80 858, R4 float16 | 1.021 | 0.887 |
| 135 outer race 0.007 in | 58 123, LPC2 + bz2 | 61 668, R4 float16 | 1.061 | 0.852 |
| 213 inner race 0.021 in | 72 773, LPC2 + bz2 | 70 534, R4 float16 | 0.969 | 0.873 |
| 226 ball 0.021 in | 77 747, LPC2 + zstd | 87 685, R4 float16 | 1.128 | 0.931 |
| 238 outer race 0.021 in | 67 619, LPC2 + xz | 75 490, R4 float16 | 1.116 | 0.983 |

Errors matched: baseline relative error 2.97–3.01·10⁻³, hybrid 2.96–2.97·10⁻³ (hybrid slightly *more* accurate, inside the ±2 % window). Wins at ≤ 0.95×: **0/7** against the predictor baseline, 6/7 against the baseline without a predictor. Median ratio **1.021**. F1, F2 and F3 all fire.

Reading: the low-rank QTT part acts as a crude predictor. It beats plain quantize + zip, but an ordinary order-2 linear predictor with 8 bytes of coefficients does the same job better. Records 97 and 213 come in 3–4 % under the baseline, which is short of the 5 % bar and is not claimed. Secondary Paderborn KA04 `_1` (64 kHz, not counted): 1.005–1.038, no win. Per §4, the "folding beats zip" line is **closed for vibration records of this kind** with this receipt. The watch continues only for ideas that are not QTT-as-predictor.

## 4c. FS-2 result (run 2026-11-29): storage cost of the fold domain

**Question.** A modulo-folding front end stores folded integer samples. What does lossless coding of that stream cost compared with coding the original, wider-range quantized signal at the same step size?

**Method** (pre-registered in `artifacts/folding-scout/prereg-2026-11-29-fs2.md`, commit b1500f8, before any measured-data number). Code `foldcrypt/fs2.py`, run script `scripts/fs2_fold_storage.py`, tests `tests/test_fs2.py`, log `artifacts/folding-scout/fs2-2026-11-29.log` (11.7 s CPU).

- Data: the 13 pinned CWRU records (7 at 48 kHz, 6 at 12 kHz) and the 12 Paderborn records of the gate sweep (K001, KA04, KI04 × 4 conditions, 64 kHz); first 120 000 samples of each; fold ratios r = λ / peak ∈ {0.8, 0.6, 0.5, 0.4, 0.33, 0.25} (`realdata.RATIOS`, the overload settings of the CWRU and Paderborn sweeps). 150 cells.
- Front end: 16-bit folded word on [−λ, λ), step q = λ / 2^15, half fold step L = 32 768 codes; original codes k = round(x / q); folded codes f = ((k + L) mod 2L) − L (ideal integer fold).
- Coders, all with the FS-1 order-2 linear predictor (Q14 coefficients): **A** codes k; **B** codes f directly; **C** codes f with a running unwrap of the history and a residual wrapped into [−L, L). C's decoder reproduces f bit-exactly.
- Cost: block-adaptive Rice code (256-residual blocks, 5-bit parameter, verbatim escape) plus fixed header bits (192 for A and B, 256 for C), in bits per sample. Zero-order entropy is logged as a secondary figure only.

**First run INVALID** (`fs2-2026-11-29-first.log`). The negative control (λ = 1.25 × peak, no folding) required identical A, B and C payloads. A and B were identical on all 26 signals, but C was larger on the six 12 kHz CWRU records (C/A 1.0557–1.1351). Cause: those records have single-sample steps of at least L codes even at λ = 1.25 × peak (max step 33 088–39 046 codes), so C, which sees only f, unwraps fast slews as folds. This is a property of coder C, not a code defect. Amendment B (commit fcd8b0b, before the re-run) restricts the C part of the negative control to signals where the Itoh condition holds; H1–H3 and all other rules are unchanged, and the H1–H3 numbers are identical in both logs.

**Valid run.** Controls: positive (50 Hz tone, r = 0.25) |C/A − 1| = 0.00005, PASS; negative 26/26 PASS; C round trip bit-exact on 151/151 cells plus 26 negative-control cells.

| Hypothesis (bar fixed in the prereg) | Cells | Result | Verdict |
|---|---|---|---|
| H1: C ≤ 1.02 × A on every cell where the Itoh condition holds | 33 | C/A 1.0000–1.0001 (median 1.0000) | **HELD** |
| H2: B ≥ 1.10 × C on every cell with ≥ 1 fold per 1000 samples | 126 | B/C 0.9039–1.3678 (median 1.0010); 97 cells below the bar | **FALSIFIED** |
| H3 (exploratory): median C/A ≤ 1.05 on Itoh-violating cells | 117 | C/A 0.9807–1.2060 (median 1.0231); 66 cells above 1.02 | **HELD** (exploratory) |

Per data set (post hoc, labelled as such in the log; median bits/sample):

| Data set | Cells (Itoh holds) | A | B | C | C/A | B/C | H2 cells with B/C ≥ 1.10 |
|---|---|---|---|---|---|---|---|
| CWRU 48 kHz | 42 (28) | 11.925 | 14.486 | 12.276 | 1.0001 | 1.1452 | 29/37 |
| CWRU 12 kHz | 36 (0) | 14.591 | 14.739 | 15.532 | 1.0529 | 0.9553 | 0/32 |
| Paderborn 64 kHz | 72 (5) | 14.143 | 14.354 | 14.433 | 1.0117 | 0.9930 | 0/57 |

**Reading.**
- Where the Itoh condition holds, storing the folded stream with the modular coder costs the same as storing the unfolded signal; the only difference is the 64-bit header. Folding neither saves nor costs storage in that regime.
- H2 failed because the fold penalty of naive coding depends on how large the prediction residual already is relative to L. On the 48 kHz CWRU records the residual is small and each fold is an outlier (B median 14.5 % above C). On the 12 kHz CWRU and 64 kHz Paderborn records the LPC2 residual is already comparable to L at this resolution, so a fold adds little; on 12 kHz CWRU, B is cheaper than C (median B/C 0.9553) because C pays for mistaken unwraps.
- Where the Itoh condition fails, C is a median 2.3 % above A (up to 20.6 %, CWRU 135 at r = 0.25). C's fitted predictor coefficient sum ranged 0.88635–1.00000; a sum below 1 turns each mistaken 2L unwrap offset into a residual bias.
- Across all cells A costs 9.465–16.356 bits/sample. For broadband records at this resolution, lossless coding of either domain gains little over storing the raw 16-bit folded word.

**Limitations.** Single predictor (LPC2) and a single Rice block size; a higher-order predictor or a context-mixing coder could change the ratios. The fold is ideal and in software on in-range recordings; fold-step gain error and threshold noise are out of scope. The step size is tied to λ (16-bit folded word), which for small r is finer than the recordings' own resolution. One negative-control rule was amended after it failed (disclosed above). Lossless only.

### 4d. Balrogg (arXiv:2611.32641) from the FoldAudio angle: PARK

Szewczyk, "Lossless Re-Encoding of Vorbis and Opus Audio Files" (arXiv:2611.32641, code github.com/iczelia/balrogg, GPL-3.0; abstract and introduction opened 2026-11-29, code not run). Balrogg parses Ogg Vorbis and Ogg Opus packets up to the entropy-coding stage and re-codes the symbols with adaptive context-mixing models; the abstract reports 16.2 % (Vorbis music), 10.6 % (Vorbis speech) and 5.4 % (Opus speech) size reduction, with the original file restored bit-exactly.

Verdict **PARK**. Balrogg recompresses lossy codec bitstreams. FoldAudio produces raw PCM or folded integer samples, and the fold relies on bit-exact integers, which a lossy codec would destroy. There is no shared stage to apply it to. The licence (GPL-3.0) also prevents reusing its code in this MIT repository; only the ideas are usable. Reopen if (a) folded or recovered audio is ever distributed as Vorbis/Opus files, or (b) the FS-2 coder C is upgraded from Rice to an adaptive context model for the wrapped residual, where Balrogg's prior-seeded adaptive models are a relevant design reference.

## 5. Second pass: imprint / irregular→square (2026-11-05)

The 2026-10-27 request named two pictures the first table under-covered relative to QTT: (i) folding that leaves a **small imprint** of a 2D sheet, then unfolds back to a complex shape; (ii) **irregular → square** folding for arrays/signals, not only meshes. Geometry images (#7) and fold-and-cut (#8) already scored NO; this pass looked for prior art that is closer to those pictures, plus any 2024–2026 folding compression for 1D sensor / vibration / audio that is **not** QTT/TT.

### 5.1 Search method (this pass)

- WebSearch + WebFetch, 2026-11-05. Query families: origami imprint / inverse origami / surface compression by folding; irregular→square for arrays/signals; Miura-ori / map / accordion fold as a data transform; V-pleat / crease-pattern data encoding; folding OR origami compression of vibration / audio / accelerometer / time series, excluding tensor-train / QTT; leaf / insect-wing packing as imprint analogues; irregular-*tensor* compression (word collision check).
- Every citation below was **opened** (abstract page, publisher page, author PDF, or MIT DSpace record) unless marked **unverified**.
- Soft freeze: docs only. No QTT / FS-1 redo. No smoke probe unless a candidate scored MID with a clear tiny falsification (none did).

### 5.2 New candidates

| # | Idea (what "folds") | Score | One plain sentence | Already well known? |
|---|---|---|---|---|
| 12 | **Inverse-origami surface compression:** simulate packing a 3D shell into a small folded state, extract crease lines, unfold back [15] | **NO** | Closest literal match to "imprint then unfold", but the win is *physical volume*, not bytes, and the object is a shell mesh. | New (SIGGRAPH Asia 2025); domain is fabrication, not coding. |
| 13 | **Leaf / bud packing (corrugated Miura-like unfold)** [16] | **NO** | Nature's imprint: a leaf packs into a bud and unfolds; beautiful geometry, zero byte lever for a 1D record. | Yes (1998). |
| 14 | **V-pleat data origami:** encode a 1D dataset in the surface areas of folded V-pleats on paper [17] | **NO** | Craft / visualization encoding of numbers into physical pleat area; not a digital compressor and not measured against xz. | Yes (2022 chapter). |
| 15 | **Light-IT / Light-IT++:** compact lossy coding of *irregular tensors* (variable-length slices) via a shared vocabulary + factors [18] | **NO** | Real compression paper, but "irregular" here means ragged multi-way tables (EHR, stocks), not an irregular *shape* folded onto a square; our records are regular 1D series. | New (KDD 2024); PARAFAC2/Tucker lineage, not geometric folding. |
| 16 | **Origami as a sensor (e.g. inverted-Kresling capacitive)** [19] | **NO** | Folding produces a capacitance signal; it does not compress one. | New (2026 arXiv); soft-robotics sensing. |

Also seen, not scored as folding-math compression: (a) 1D→2D reshape of a vibration window into a square matrix as a CNN input for fault diagnosis — that is a feature layout for classifiers, usually *larger* than the samples, not a coder; (b) compressive sensing on distributed acoustic sensing streams — random projections, already adjacent to count-sketch (#9), not origami. Search for 2024–2026 papers that fold or origami-encode 1D vibration / audio / accelerometer for *byte* compression, and that are not QTT/TT, returned **no opened match**. That absence is a search result, not a proof that none exist (§6).

### 5.3 Why #7 and #8 still do not transfer to 1D vibration

Short measured argument, no new experiment.

- **Geometry images (#7)** need a 2D manifold (a cut mesh) to parameterize onto a square image, then an image coder. A CWRU / Paderborn record is a 1D time series: there is no surface to cut. The only 1D analogue is "reshape N samples into √N × √N and image-code". That is a reorder-plus-coder pipeline. Space-filling reorder before a general coder was already scored NO as #6 (a 1D series is already in time order; Hilbert gains are for 2D/3D grids). FS-1 further showed that a structured fold of the same samples lost to an order-2 linear predictor plus the same coders (median hybrid/baseline 1.021 on seven CWRU records). So the square-reshape route has no remaining lever we have not already stress-tested under a fair baseline.
- **Fold-and-cut / computational origami (#8), and now #12/#13/#14,** produce crease patterns or physical packed states. The "imprint" is geometry (crease coordinates, mountain/valley bits, panel mesh). Storing that imprint plus any residual needed to rebuild a vibration record is a *description of a folding*, not an entropy code of the samples. Nothing in the opened papers claims, let alone measures, fewer bytes than quantize-then-xz/zstd on a 1D sensor stream. Physical volume reduction ≠ byte reduction.

### 5.4 Second-pass verdict

Nothing new scored BIG or MID. No smoke probe. QTT-as-predictor stays closed (FS-1). The parallel watch stays open at low cadence for folding math that is **not** QTT-as-predictor and that has a plausible byte lever on data we hold. Imprint / irregular→square, as published, remains physical-geometry or wrong data shape for our records.

## 6. Limitations


- Search coverage is limited to what WebSearch surfaced plus papers referenced by opened papers. Absence of a vibration-specific QTT-vs-zstd benchmark, or of a 2024–2026 non-QTT folding compressor for 1D vibration/audio, in my results does not prove none exists.
- The smoke probe uses 2 real records and stdlib coders only (no zstd). It is exploratory, and its numbers must not be quoted as a result.
- QTT was tried only in natural (time-major) bit order. Other bit orders, or a short-time transform before folding, are not covered by the probe. FS-1 does not cover them either unless amended before running.
- FS-1 and the smoke probe are lossy. FS-2 is lossless on integer codes at a fixed step; lossless compression of float64 sensor bytes was not scored.
- Nothing here is cryptography. "Folding" in this memo carries no secrecy or integrity claim.
- FS-2 is summarized in `docs/foldaudio-whitepaper.md` §9.5 (v1.27); the other results in this memo add no table to the whitepaper.

## 7. References

Opened = the page/PDF was loaded (or the MIT DSpace / publisher abstract page) on 2026-11-02/03 or 2026-11-05.

1. Bhandari, A., Krahmer, F., Raskar, R. "On Unlimited Sampling." SampTA 2017. arXiv:1707.06340. https://arxiv.org/abs/1707.06340 (opened)
2. Bhandari, A., Krahmer, F., Raskar, R. "On Unlimited Sampling and Reconstruction." IEEE Trans. Signal Processing version. arXiv:1905.03901. https://arxiv.org/abs/1905.03901 (opened; recovery condition T ≤ 1/(2Ωe); discusses Itoh unwrapping and Modulo-PCM, Ericson & Ramamoorthy 1979)
3. Oseledets, I. V. "Tensor-Train Decomposition." SIAM J. Sci. Comput. 33(5):2295–2317, 2011. doi:10.1137/090752286. PDF: https://users.math.msu.edu/users/iwenmark/Teaching/CMSE890/TENSOR_oseledets2011.pdf (opened; TT-SVD Alg. 1, quasi-optimality √(d−1)); note: http://oseledets.github.io/news/tensor-train-decomposition-paper-finally-published/ (opened)
4. Khoromskij, B. N. "O(d log N)-Quantics Approximation of N-d Tensors in High-Dimensional Numerical Modeling." Constructive Approximation 34(2):257–280, 2011. doi:10.1007/s00365-011-9131-1. https://link.springer.com/article/10.1007/s00365-011-9131-1 (opened; exponentials have QTT rank 1)
5. Latorre, J. I. "Image compression and entanglement." arXiv:quant-ph/0510031, 2005. https://arxiv.org/abs/quant-ph/0510031 (opened)
6. Ballester-Ripoll, R., Lindstrom, P., Pajarola, R. "TTHRESH: Tensor Compression for Multidimensional Visual Data." IEEE TVCG 26(9):2891–2903, 2020 (online 2019). arXiv:1806.05952. https://arxiv.org/abs/1806.05952 (opened)
7. Gu, X., Gortler, S. J., Hoppe, H. "Geometry Images." ACM SIGGRAPH 2002 / ACM TOG 21(3):355–361. https://hhoppe.com/proj/gim/ (opened)
8. Demaine, E. D., Demaine, M. L., Lubiw, A. "Folding and Cutting Paper." JCDCG'98, LNCS 1763:104–117, 2000. https://erikdemaine.org/papers/JCDCG98/ (opened)
9. Demaine, E. D., O'Rourke, J. *Geometric Folding Algorithms: Linkages, Origami, Polyhedra.* Cambridge University Press, 2007. https://erikdemaine.org/papers/GFALOP/ (opened)
10. Luo, H., Wang, J., Liu, Q., Chen, J., Klasky, S., Podhorszki, N. "zMesh: Exploring application characteristics to improve lossy compression ratio for adaptive mesh refinement." IEEE IPDPS 2021. https://digitalcommons.njit.edu/fac_pubs/4138/ (opened; up to 16.5 % (ZFP) / 133.7 % (SZ) ratio gain from Z-order/Hilbert level reordering)
11. Haupt, C., Otoo, E., Cheng, L. (as listed in search results) "Effect of d-Dimensional Re-orderings on Lossless Compression of Radio-Astronomy and Digital Elevation Data." IEEE Access, 2021. doi:10.1109/ACCESS.2021.3084838. **Unverified:** publisher and author pages returned 403/404/401 to my fetches; author list, title and the ~13 % SRTM figure come from search results only.
12. Charikar, M., Chen, K., Farach-Colton, M. "Finding Frequent Items in Data Streams." ICALP 2002 (TCS 2004). https://www.cs.princeton.edu/courses/archive/spring04/cos598B/bib/CharikarCF.pdf (opened)
13. Shao, "Compressed Sensing with Quantized Tensor Trains (QTTs)." arXiv:2609.36506, 2026. https://arxiv.org/abs/2609.36506 (opened; synthetic, noiseless, oracle ranks)
14. Dickinson, G. D., et al. "An alternative approach to nucleic acid memory." Nature Communications 12, 2021. https://www.nature.com/articles/s41467-021-22277-y (opened)

15. Aoki, T., Tachi, T., Konaković Luković, M. "Discovering Folding Lines for Surface Compression." SIGGRAPH Asia 2025 Conference Papers (SA Conference Papers '25), Article 98, 1–12. doi:10.1145/3757377.3763983. MIT DSpace: https://hdl.handle.net/1721.1/164532 (opened 2026-11-05; abstract + citation record; ACM fulltext fetch timed out). Code mirror: https://github.com/Toshiki67/Discovering_Folding_Lines_for_Surface_Compression (opened; empty README at fetch time).
16. Kobayashi, H., Kresling, B., Guest, S. D. "The geometry of unfolding tree leaves." Proc. R. Soc. Lond. B 265:147–154, 1998. doi:10.1098/rspb.1998.0276. https://doi.org/10.1098/rspb.1998.0276 (**unverified body:** publisher and PMC PDF fetches timed out / 403 on 2026-11-05; title, authors, year and DOI confirmed from search/DOI records; scored NO on domain alone — biological packing geometry, not byte coding).
17. Hayes, S. "V-Pleat Data Origami." In *Making with Data*, A K Peters/CRC Press, 2022, ch. 3. doi:10.1201/9781003264903-3. https://www.taylorfrancis.com/chapters/edit/10.1201/9781003264903-3/pleat-data-origami-sarah-hayes (opened; publisher abstract: encodes a 1D dataset in folded V-pleat surface areas on paper).
18. Kwon, T., Ko, J., Jung, J., Jang, J.-G., Shin, K. "Compact Decomposition of Irregular Tensors for Data Compression: From Sparse to Dense to High-Order Tensors." KDD '24, 2024. doi:10.1145/3637528.3671846. PDF: http://dmlab.kaist.ac.kr/~kijungs/papers/lightitKDD2024.pdf (opened).
19. de Souza Oliveira, H., Li, X., Jafarpour, M., Milana, E. "Ori-Sense: origami capacitive sensing for soft robotic applications." arXiv:2602.18379, 2026. https://arxiv.org/abs/2602.18379 (opened).

Also seen but **not opened** (excluded from scoring): Oseledets, "Approximation of 2^d×2^d matrices using tensor decomposition," SIAM J. Matrix Anal. Appl. 31(4), 2010 (doi:10.1137/090757861; publisher returned 403). It is the original QTT-matrix paper. Also a 2025 IEEE TIM tensor-train DMD bearing-fault paper, which uses TT for fault features, not compression. Second-pass searches also surfaced 1D→2D reshape-for-CNN fault-diagnosis papers and DAS compressive-sensing pipelines; those are classifier layouts or random projections, not folding-math compressors, and were not added to the score table.
