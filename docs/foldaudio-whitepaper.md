# Modulo Folding as an Alternative to Hard Clipping in Audio and Vibration Acquisition: Recovery Conditions, Self-Diagnosing Failure Detection, and Calibration

**Technical report, version 1.27**
**Date:** 2026-11-29
**Author:** Ashlynn (GitHub: [Dastille](https://github.com/Dastille))
**Repository:** <https://github.com/Dastille/FoldAudio> (MIT License)
**Evidence class:** numerical simulation, plus software folding of public measured accelerometer recordings (Section 6.6). No hardware folding front end was built or measured for this work.

> **Revision note (v1.27, 2026-11-29).** Section 9.5, Table 28: pre-registered measurement of the lossless storage cost of folded samples on the 25 pinned measured records (150 cells). With a wrap-aware predictor the folded stream costs the same as the unfolded signal where the first-order condition holds (C/A 1.0000–1.0001, 33 cells; H1 held) and a median 2.3 % more where it fails (exploratory H3 held at median 1.0231). The predicted penalty of at least 10 % for naive coding of the folded stream was falsified (97 of 126 cells below the bar). The first run was invalid because the no-fold negative control did not account for records that violate the first-order condition without folding; the control was narrowed by a disclosed amendment before the re-run.

> **Revision note (v1.26, 2026-11-23).** Section 6.6, Table 27: second pre-registered prediction test of the ripple-depth threshold on bearings that did not set it, this time with a spike-count eligibility screen so that the selected bearings can be labelled at low torque. The pre-registration, the fixed screen order over the 20 unused bearings of the dataset and their archive checksums were committed before any of their records was read (`artifacts/paderborn/prereg-2026-11-23-spiky-new-bearing.md`, commit 515040f). The screen counted spikes in the vibration channel only (no reference, depth or phase) and stopped after five bearings with four eligible: KA06, KA07, KA09 and KI03, all artificially damaged (commit d85998d, 100 new file pins). Ripple depths and predicted labels were committed next (commit 9d804e7): all four bearing medians (0.0054–0.0093) are below the fixed threshold 0.0097, so all four were predicted to lock. All four could be labelled. KA09 locks as predicted (R_between 0.940); KA06 (0.795), KA07 (0.688) and KI03 (0.760) scatter. With three of four labelled bearings contradicting their prediction, the pre-registered verdict is **FALSIFIED**. All pipeline controls passed. On these damaged bearings the threshold does not predict the low-torque phase label, and no other threshold on the same depth would separate them in the pre-stated direction (scatter above the threshold) either. Whether it still holds for healthy bearings cannot be tested with this dataset. Limitation 12 updated.

> **Revision note (v1.25, 2026-11-16).** Section 6.6, Table 26: first attempt to use the ripple-depth threshold as a predictor on bearings that did not set it. The six healthy bearings are all used, so the three new bearings are artificially damaged ones of the smallest damage class (KA01, KA05, KI01; level 1). The pre-registration and 60 new file pins were committed before any number on these bearings (`artifacts/paderborn/prereg-2026-11-16-new-bearing.md`, commit 088eae6); the ripple depths and predicted labels were committed next (commit 5676883), before any spike or phase number. All three bearing medians (0.0061–0.0073) are below the fixed threshold 0.0097, so all three were predicted to lock. The prediction could be checked on one bearing only: KA05 locks at N15_M01 (R_between 0.976), as predicted. KA01 and KI01 have fewer than 10 spikes in every N15_M01 record, so their low-torque phase cannot be measured with the existing spike gate, although both are spiky at 900 rpm. With one valid bearing the pre-registered verdict is **UNTESTABLE**. All three pipeline controls passed. The threshold has still not been tested on a bearing predicted to scatter. Limitation 12 updated.

> **Revision note (v1.24, 2026-11-11).** Section 6.6, Table 25: the Table 24 ripple-depth lead was tested on held-out records under a pre-registration committed with the new file pins before any held-out number (`artifacts/paderborn/prereg-2026-11-11-ripple-heldout.md`, commit b93e12f). On 55 N15_M01 records not used for the labels, all three scatter bearings again have a larger median 100 Hz current ripple depth than all three lock bearings (scatter 0.0110–0.0188, lock 0.0062–0.0074; one-sided exact permutation p 0.05, the floor for 3 vs 3), the five bearings whose held-out values were never printed before give the same order (p 0.10, the floor for 2 vs 3), and a threshold fixed in advance at 0.0097 classifies 6 of 6 bearing medians correctly. Per record it is right on 47 of 55 and the record ranges overlap, so it is a bearing-level tendency, not a per-record test. This shows the depth difference is stable across records within each of these six bearings. It does not show why, and six bearings on one rig cannot confirm it as a general predictor. Limitation 12 updated.

> **Revision note (v1.23, 2026-11-10).** Section 6.6, Table 24: a pre-registered, explicitly exploratory search for what separates the three low-torque scatter bearings (K001, K004, K006) from the three lock bearings (K002, K003, K005), on the same 65 N15_M01 records that defined the labels. None of the four pre-registered covariates separates the groups: speed coefficient of variation, measured torque-channel mean, median spike amplitude and bearing-module temperature all overlap (two-sided exact permutation p 0.40, 0.70, 0.40, 1.00). The positive control (R_between itself) separates (p 0.10, the floor for 3 vs 3) and the negative control (shuffled labels) overlaps, so the pipeline can return both answers. Not blind and not a verdict: the 100 Hz ripple modulation depth, already printed in earlier logs, does separate at bearing level (scatter medians 0.0127–0.0153 vs lock 0.0057–0.0067; p 0.10) but record ranges overlap; it is a lead to test on held-out records, not a finding. The run-in hours from the official documentation overlap. Limitation 12 updated.

> **Revision note (v1.22, 2026-11-08).** Section 6.6, Table 23: the low-torque phase scatter check was extended to the last three healthy bearings in the dataset (K004, K005, K006; 60 fresh records, pre-registered). The pre-registered prediction that all three lock was **falsified**: K004 (R_between 0.649) and K006 (0.163) scatter at N15_M01, K005 locks (0.910), and every 900 rpm control locks (0.980–0.998). Across all six healthy bearings, three scatter at low torque (K001, K004, K006) and three lock (K002, K003, K005). The v1.20 and v1.21 statements that the scatter is specific to K001 are withdrawn. The cause is not established. Limitation 12 updated.

> **Revision note (v1.21, 2026-11-06; K001-specific reading withdrawn in v1.22).** Section 6.6, Table 22: a pre-registered check of whether a third healthy bearing (K003) scatters at low torque like K001 or locks like K002. On 20 fresh K003 records (N15_M01_F10 and N09_M07_F10, measurements 1–10), using the same original 100 Hz current-magnitude ripple reference as the confirmatory phase pipeline, Q3 locks (R_between 0.989 at N15_M01) and the N09 control passes (0.9998). Together with K002 (0.983), this supports that the K001 low-torque scatter (0.490) is specific to K001's records, not a property of healthy bearings or of the low-torque condition. The cause of the K001 scatter is still not established. K004 was not run. Limitation 12 updated.

> **Revision note (v1.20, 2026-11-02).** Section 6.6, Table 21: a pre-registered test of why K001's spike phase scatters at low torque (N15_M01). Hypothesis: at 1500 rpm the motor's electrical fundamental (4 pole pairs, about 99.97 Hz) lies inside the 95–105 Hz reference band, so part of the current-magnitude reference follows the rotor rather than the supply. On 30 fresh K002 records the formal reading was met (pipeline control passed, residual-reference agreement 0.943, 28.9° from the 900 rpm phase against a 30° bar), but the test does not discriminate: K002 does not reproduce the scatter (original-reference agreement 0.983 at N15_M01), so the repair check was untestable, and on K002 removing the coherent part lowered agreement and moved the phase away from the 900 rpm value. The K001 low-torque scatter is therefore specific to K001's records, not to the operating condition or drive. Its cause is not established.

> **Revision note (v1.19, 2026-10-31).** Section 6.6, Tables 19–20: (a2) on 80 fresh K001/KI04 records (measurements 11–20) the K001 phase scatter is partly a weak-reference effect. The four K001 records with a current-reference line below 26 dB sit further from the common phase (median 55° vs 15°), and dropping them lifts K001's between-record agreement from 0.763 to 0.814. All pre-registered verdicts held, but the low bin had only the minimum 4 records, and the low-torque condition still scatters with a strong reference. (b) A second healthy bearing, K002, is spiky like K001 (20/20). Its spikes are locked to the inverter (16 kHz 18/20, 100 Hz 20/20) and not to mechanical lines, and the 10 kHz low-pass meets the condition bar on 18/20 records; both misses are at 900 rpm, as with K001.
>
> **Revision note (v1.18, 2026-10-31).** Section 6.6: a pre-registered absolute small-spike guard (threshold fixed from spike-free KA04 steps) with a same-tile control closes the K001 question as *not separable on this rig*: no K001 tile is free of small spikes (0/20 records testable), and KI04 is equally low after LP10 (10/20 below the bar). The first control run failed because of an amplitude error in the control; a disclosed amendment fixed it.
>
> **Revision note (v1.17, 2026-10-31).** Section 6.6: the stretch rule's tile-own-peak check censored exactly the low-headroom tiles (a method bug); a new pre-registered 1024-sample guarded-tile test failed its control gate (tile-subset noise, 0.62 dB), so its verdicts are untestable. Exploratory: the gaps between large K001/KI04 spikes are full of smaller spikes, so K001's own spike-free level cannot be isolated this way. The K001 question stays open.

> **Revision note (v1.16, 2026-10-31).** Section 6.6: despike adjacent-pair bug fixed (burst gate 39/40); the pre-registered spike-free stretch test is untestable because K001/KI04 have no clean 0.1 s tile. The K001 question stays open.
>
> **Revision note (v1.14, 2026-10-30).** Section 6.6 adds a negative method result after Table 18: an attempt to measure the healthy bearing's own spike-free headroom by removing isolated spikes and averaging over their neighbours failed. Its pre-registered verdicts came out formally "held" (`artifacts/paderborn/prereg-2026-10-30-k001-spike-free.md`) but carry no evidence, because real spikes arrive as short alternating bursts that the neighbour average smears instead of removing (despiked headroom −1.23 to 1.94 dB on both spike-bearing bearings). Why K001 misses the bar is still open. Numbers are asserted in `tests/test_k001_spike_free.py`.
>
> **Revision note (v1.13, 2026-10-29).** Section 6.6 adds Table 18: the fixed 3 dB headroom bar of the pre-fold low-pass rule is replaced by a bar per operating condition, the lowest raw headroom of the spike-free KA04 bearing on measurements 1–5 of that condition (`artifacts/paderborn/prereg-2026-10-29-headroom-bar.md`). On 60 records never scored for headroom (measurements 6–10), the bar was stable on fresh spike-free records (16/20, 80 %) and the 10 kHz low-pass met it on 35/40 spike-bearing records (87.5 %, exactly the pre-registered bar) with no fault line lost and no silent failure, so the rule held, with no margin. All five misses are on the healthy bearing K001. Numbers are asserted in `tests/test_headroom_bar.py`.

> **Revision note (v1.12, 2026-10-28).** Section 6.6 adds Table 17: a pre-registered confirmatory re-run of the v1.11 spike-phase reading on 40 Paderborn records never analysed before (measurements 6–10 of both spike-bearing bearings, `artifacts/paderborn/prereg-2026-10-28-phase-confirm.md`), with the pipeline control now scaled with spike count. All three predictions held: burst-like concentration on 38/40 records, one common phase across records ($R_\text{between}$ 0.805), and a grand mean of −68.9°, 3.2° from the v1.11 estimate. Limitation 12 is updated. Numbers are asserted in `tests/test_spike_phase_confirm.py`.

> **Revision note (v1.11, 2026-10-27).** Section 6.6 adds Table 16: the phase of the Paderborn spikes within the 100 Hz cycle, measured against the 100 Hz ripple of the motor current space-vector magnitude on the 32 held-out spike-bearing records (`artifacts/paderborn/prereg-2026-10-27-phase.md`). The pre-registered verdicts are untestable: the pipeline control used a fixed bar that random spike sets of fewer than about 116 spikes exceed by chance, and 7 records have 22–112 spikes. Read without that bar (exploratory), the spikes fall at a fixed point of the cycle on every record, about 66° (1.8 ms) ahead of the current-ripple maximum, which fits supply-synchronous bursts better than weakly gated switching edges. Limitation 12 is updated. Numbers are asserted in `tests/test_spike_phase.py`.

> **Revision note (v1.10, 2026-10-26).** Section 6.6 adds a pre-registered held-out confirmation (`artifacts/paderborn/prereg-2026-10-26-heldout.md`) of the v1.9 spike findings on 48 further Paderborn records (measurements 2–5 of the same 12 conditions; 32 spike-bearing). The electrical origin replicated: 16 kHz switching lock 30/32, 100 Hz lock 32/32, and at 900 rpm the lock follows 100 Hz (twice the supply) rather than the 60 Hz motor frequency (1/8), so the 100 Hz gating is no longer only exploratory. Mechanical evidence stayed at 3/32. The 10 kHz pre-fold low-pass kept every fault line and caused no silent failure but reached 3 dB headroom on 27/32 records (84 %), short of the pre-registered 87.5 %, so that design rule is now recorded as inconclusive rather than held. Limitations 6 and 12 are updated. Numbers are asserted in `tests/test_paderborn_spikes.py`.
>
> **Revision note (v1.9, 2026-10-25).** Section 6.6 adds a pre-registered probe of the single-sample spikes that removed the fold headroom on the Paderborn records (`artifacts/paderborn/prereg-2026-10-25.md`, committed before the run). The spikes are electrical by the stated criteria: their timing is phase-locked to the rig's 16 kHz inverter switching frequency in all 8 spike-bearing records, and not to shaft speed or the bearing defect frequencies (mechanical hypothesis falsified, 1 of 8). An exploratory check added after the run found every spike-bearing record also locked to 100 Hz, twice the supply frequency, at both shaft speeds. A causal 4th-order 10 kHz low-pass ahead of the fold restored 3.1–6.3 dB of headroom on all 8 records without losing the envelope-spectrum fault lines; a 5 kHz low-pass gave more headroom but cost one inner-ring line 3.1 dB. Limitations 6 and 12, Section 10 and the conclusion are updated. Numbers are asserted in `tests/test_paderborn_spikes.py` (data-dependent parts required by `scripts/local_check.sh --full`).
>
> **Revision note (v1.8, 2026-10-23).** Section 6.6 adds a second measured dataset: 12 Paderborn KAt bearing records at 64 kHz [19], [20] (144 cells). The slew rule again predicted every cell and no failure was silent, but a pre-registered prediction that fold would gain at least 7.5 dB at 64 kHz was falsified: median headroom was +0.38 dB, and 3 of 12 records had none, because their peaks are single-sample spikes. Limitation 6 and the conclusion are updated. Numbers are asserted in `tests/test_paderborn.py` (skipped unless the files are cached; required by `scripts/local_check.sh --full`).
>
> **Revision note (v1.7, 2026-10-20).** Section 6.6 adds Table 13: the one-tone calibration of Section 7 applied to the 3,000 non-ideal measured-record cells of Table 12. At 60 dB injection SNR the 57 invisible cells fall to 0 and no trusted sample is more than 0.04 % of peak off. The same run showed that an inaccurate calibration is worse than none (at 40 dB injection SNR, invisible cells rose to 216; at 20 dB, 4 kept reconstructions slipped and 9,199 overloaded samples were left trusted), so Section 7.4 adds an acceptance gate on the fit residual: a calibration whose residual RMS exceeds 0.5 % of λ is not applied. With the gate, the 50, 40 and 20 dB runs reproduce the uncalibrated Table 12 numbers exactly. Limitations 1 and 10 are updated. Numbers are asserted in `tests/test_realdata.py` and `tests/test_calibrate.py`; the measured-record ones are skipped in CI unless the CWRU files are cached, and a local run log is committed.

> **Revision note (v1.6, 2026-10-19).** Section 6.6 adds Table 12: the 13 measured CWRU records passed through the 25 non-ideal front ends of Section 3.7 and the `UNRECOVERABLE` fallback of Section 3.6 (3,000 cells). No unwrap was kept that was off by λ or more. The run found a defect in the fallback mask: with a wrap-threshold error the front end can leave a slow excursion just past λ unwrapped and clipped at the converter rail, with steps too small for the event mask, so 117 overloaded samples in 21 fallback cells were left marked trusted. The fallback now also marks every rail-clipped sample untrusted (Section 3.6), which covers all of them. Limitation 1 is updated. Numbers are asserted in `tests/test_realdata.py` (skipped in CI unless the CWRU files are cached; a local run log is committed).
>
> **Revision note (v1.5, 2026-10-17).** Recovery results are now counted over cells that were actually overloaded (input peak ≥ λ). Five of the 280 failure-map cells (6 V row; peaks 4.94–4.99 V) never reach λ, so they were "recovered" trivially and inflated the recovery, agreement and accuracy counts. Tables 4, 6, 7 and 9, the abstract and Sections 4.4, 4.5, 6.3, 6.5, 7.3 and 7.4 are restated over overloaded cells, with an explicit overloaded-cell count. Failure, flagging and false-"recoverable" counts are unchanged (every failure is an overloaded cell). The seed-7 grid (Tables 3 and 5) and all 120 CWRU cells (Table 10) were already fully overloaded. No code result changed; the new counts are printed by `python -m foldcrypt claims` and asserted in `tests/test_claims.py`.
>
> **Revision note (v1.4, 2026-10-17).** Claim audit, no new experiments. Spot numbers that no demo table prints are now reproduced by `python -m foldcrypt claims` and asserted in `tests/test_claims.py` (Sections 3.6, 4.4, 4.5, 5.3, 6.2, 7.1, 7.4). Corrected: Section 4.5 σ-estimate error (about 5 % → at most 3.6 %); Section 5.3 burst peak (0.85–0.94 A on inspected cells → 0.82–0.98 A over all 280 cells; 5 of the 40 cells in the 6 V row never exceed λ). Section 3.6 now names the seven captures and adds the full seed-7 range. Section 7.5 is marked unverified. Section 6.6 notes that it is not checked in CI.
>
> **Revision note (v1.3, 2026-10-16).** Sections 4.4–4.5 add the combined derate-plus-noise slew specification and a blind quiet-window noise estimate. No earlier result changed.
>
> **Revision note (v1.2, 2026-10-15).** Section 4.4 now states a fitted noise margin for the slew specification ($k = 5$). Section 3.6 specifies the `UNRECOVERABLE` fallback output. No earlier result changed.
>
> **Revision note (v1.1, 2026-10-14).** Adds Section 6.6: the fold, blind-unwrap and self-check chain applied to 13 measured bearing-fault accelerometer records from the CWRU Bearing Data Center. Limitations 1 and 6, Sections 9.2 and 10, and the conclusion are updated accordingly. No v1.0 result changed.
>
> **Revision note (v1.0, 2026-10-13).** This version replaces the working draft v0.1 of 2026-10-02 ("FoldAudio: Intentional Modulo Fold Instead of Hard Clip"). Changes: (i) scope widened from audio to two applications, audio recording and IEPE vibration/shock instrumentation; (ii) blind absolute-level recovery added, so the oracle original used in v0.1 is no longer needed for AC-coupled signals; (iii) new sections on recovery conditions, blind failure detection, a 280-cell failure map, ADC quantization, non-ideal front-end sweeps, one-tone front-end calibration, and a per-capture status word; (iv) introduction and related work rewritten against published instrumentation and unlimited-sensing literature; (v) all numbers re-run from the repository on 2026-10-13. Two corrections to earlier repository notes are recorded in Section 6.3 and Section 4.6.

---

## Abstract

When a signal exceeds the input range of an acquisition chain, conventional converters saturate. The samples above the rail are lost, and the loss often goes unflagged. This report evaluates a different overload behaviour: a centred modulo (fold) nonlinearity with threshold $\lambda$, applied before quantization in place of hard clipping. Recovery uses first-order difference unwrapping. The input is recovered exactly, up to one global multiple of $2\lambda$, whenever $\max_n \lvert x[n]-x[n-1]\rvert < \lambda$, that is, whenever the slew rate stays below $\lambda f_s$. For AC-coupled signals such as IEPE accelerometer outputs, the remaining offset is fixed blindly from a zero-mean or quiet-baseline prior, with no reference signal. We pair the reconstruction with three blind diagnostics (baseline slip, near-threshold step, rail contact), which combine into a four-level capture status.

On synthetic audio at 48 kHz ($\lambda = 0.45$ full scale), fold-and-unwrap reconstructs three test signals to the 120 dB metric ceiling, against 3.3–4.2 dB for hard clipping. A deliberately impulsive fourth signal fails, and does so without tripping the diagnostics. On synthetic vibration records at 51.2 kHz ($\lambda = 5$ V), a 280-cell sweep of ringing impacts, 275 of which actually overload the input, shows that the slew rule predicts the outcome in all 275 overloaded cells (109 recovered, 166 failed). All 166 failures are flagged blindly, with no silent failures and no slip false alarms. ADC resolution from 4 to 24 bits does not move this boundary. Additive noise and front-end errors (fold-step gain, threshold, offset, INL) do not produce silent unwrap failures. They do, however, introduce a bounded, unflagged peak error. A one-tone (159.2 Hz) calibration removes the part of that error that the capture cannot otherwise reveal. The calibration study also gives a design rule: trim the fold step short, never long. On 13 measured bearing-fault accelerometer records (CWRU Bearing Data Center), with overload emulated in software by lowering $\lambda$ below the record peak, the slew rule again predicts all 120 cells, and all 94 failures are flagged with no silent failures. At 48 kHz, fold recovers exactly with $\lambda$ at 0.33–0.5 of peak (7.5–9.8 dB of extra range) and preserves kurtosis and crest factor, which clipping depresses. At 12 kHz the per-sample step of these impacts exceeds their peak, so no overload is recoverable. Limitations are stated in Section 8. The main ones are that no folding hardware was built, that the measured-data study applies the fold in software to records acquired within range, and that folding at the digitizer cannot repair saturation that has already occurred inside a sensor's internal amplifier.

---

## Contents

1. Introduction and problem statement
2. Related work
3. Method
4. Recovery conditions and failure detection
5. Experimental setup
6. Results
7. Front-end calibration
8. Limitations
9. Applications and integration guidance
10. Reproducibility
11. Conclusion
12. References

Appendix A. Notation · Appendix B. Revision history

---

## 1. Introduction and problem statement

### 1.1 Overload in audio capture

A digital audio recorder maps the analog input onto a fixed code range. A sound that drives the input past full scale (a shout close to the microphone, a percussive transient, wind on the capsule) is hard-clipped. Every sample above the rail is replaced by the rail value. The information in those samples is gone. Declipping algorithms (Section 2.3) can estimate plausible peaks, but they cannot measure them. Guo and Bhandari give a recent account of this failure mode on consumer recording devices, together with a hardware-validated modulo alternative [6].

### 1.2 Overload in IEPE accelerometer measurement chains

The same problem is more consequential in vibration and shock testing, where peak amplitudes are often the quantity under test. An IEPE (ICP®) accelerometer chain can overload at two points.

* **At the sensor's internal amplifier.** Hambric notes that ICP accelerometers are typically limited to a ±5 V output swing. Signals beyond it are clipped. The resulting broadband effect on a PSD is not always visible, so time histories should be checked for flat-topped peaks [1]. PCB TN-30 describes amplifier saturation from out-of-range input or from excitation near the sensor's resonance. Its signature is a clipped peak followed by an exponential decay of the baseline voltage. TN-30 also notes that a low DAQ sample rate can attenuate peaks and mask the saturation [2]. HBK gives the maximum linear output of a DeltaTron/ICP transducer as 5 V RMS (7.07 V peak) [5].
* **At the digitizer.** When the conditioned signal exceeds the selected input range, the DAQ clips. The NI-DAQmx documentation distinguishes analog (pre-digitization) from digital (post-digitization) overloads. It notes that the driver returns all data whether or not an overload occurred, and advises applications to "discard questionable data or return a flag when the driver reports an overload" [3]. The Siemens Simcenter knowledge base describes overloads as distorting both the amplitude and the frequency content of the data. It recommends range setting with headroom (commonly 6 dB), autoranging, and overload logging [4]. HBK states the consequence directly: "An overloaded measurement is erroneous and has to be re-measured. There is no way of estimating the correct result" [5].

Current practice therefore handles digitizer overload by prevention (ranging, headroom, wide-dynamic-range inputs) and by detection followed by rejection. In both cases the overloaded transient is not measured. For one-shot events such as crash, drop, pyroshock, machine run-up or destructive tests, repeating the test can be expensive or impossible.

### 1.3 Approach

This report evaluates replacing saturation at the digitizer with a modulo (fold) characteristic. Inputs beyond $\pm\lambda$ wrap back into the converter range instead of sticking at the rail. The out-of-range information is then encoded as an integer multiple of $2\lambda$ that is not recorded but can be inferred from the sample sequence. The approach belongs to the unlimited-sensing and modulo-ADC family [7]–[11]. This work adds no new reconstruction theory. Its contribution is an engineering evaluation aimed at instrumentation use:

1. a recovery condition stated as a slew-rate specification, $\max \lvert \dot{x} \rvert < \lambda f_s$, checked against simulation;
2. blind absolute-level recovery for AC-coupled signals, with no reference recording;
3. blind failure diagnostics and a per-capture status word, assessed for silent-failure and false-alarm rates;
4. sensitivity of the recovery boundary and of peak accuracy to quantization, sensor noise, and fold-step gain, threshold, offset and INL errors;
5. a one-tone front-end calibration and a resulting fold-step design rule;
6. the same pipeline applied to audio test signals, including a deliberate failure case.

In the repository and its command-line tools, the two application configurations are called **FoldAudio** (audio recording) and **ShockDAQ** (IEPE vibration and shock acquisition). They share one implementation.

### 1.4 Scope

The evaluation is confined to software models of a folding front end driven by synthetic signals. Specific numerical settings, such as $\lambda = 5$ V for the vibration chain, are modelling assumptions and do not describe a particular product. Section 8 lists the limitations.

---

## 2. Related work

### 2.1 Modulo sampling and unlimited sensing

Bhandari, Krahmer and Raskar introduced the Unlimited Sampling Framework. A modulo nonlinearity is applied before the ADC, and a bandlimited signal is recovered from its folded samples. The guaranteed sampling density depends on bandwidth, not on the ratio of signal amplitude to threshold. The guarantees extend to bounded noise, including quantization [7]. Bhandari, Krahmer and Poskitt later demonstrated a hardware modulo ADC prototype together with a Fourier-domain (Prony) recovery method [8]. Krishna et al. proposed an unlimited-dynamic-range ADC that also records two reset bits per sample. Explicit reset information relaxes the oversampling requirement to a per-sample change below $2V_{\mathrm{ref}}$. They validated the design in 65 nm CMOS simulation and with a discrete prototype [9]. Ordentlich et al. studied modulo-based conversion for reducing quantizer resolution [10]. For audio, Guo and Bhandari present USF-Audio, a hardware-validated modulo acquisition chain with a reconstruction method that also covers classical clipping and wrap-around overflow [6]. Vaghela, Appaiah and Mulleti address symbol detection directly on folded samples for low-bit-rate modulo ADCs [11]. That is a communications problem, not waveform recovery, but it shares the folding model used here.

Relative to this literature, the present work deliberately uses the simplest recovery available: first-order unwrapping with no side information. Under that choice the per-sample limit is $\lambda$, not the $2V_{\mathrm{ref}}$ of [9], and the work does not exploit the bandwidth-only guarantees of [7]. The method is chosen because it is cheap enough for streaming firmware and because its failure boundary can be stated as a single slew-rate specification. The report's focus is what happens at and beyond that boundary.

Folding-and-interpolating ADC architectures, which use folding internally to reduce comparator count [15], are a different technique. They do not extend the input range.

### 2.2 Wide-dynamic-range and dual-range acquisition

The established alternative is to widen the linear range. HBK's Dyn-X input digitizes the signal synchronously with two 24-bit delta-sigma ADCs and merges the two streams in real time. The result is a single 10 V peak input range with no attenuator settings. HBK reports noise and spurious content below −160 dB in a 6 Hz effective noise bandwidth [5]. In professional audio, Zaxcom NeverClip likewise combines two ADCs per input, for a stated 125–137 dB of dynamic range depending on the device [16]. Dual-gain channels and dual-range sensors follow the same principle. These solutions are mature and measured. Their cost is a second conversion path per channel. Folding instead keeps one converter of fixed range and moves the range extension into reconstruction, at the price of a slew-rate limit (Section 4). It does not compete with wide-range inputs on noise floor.

### 2.3 Declipping

Audio declipping reconstructs clipped samples using sparsity, inpainting, or learned priors [12], [13]. Zaviska et al. survey and benchmark the main families [13]. Declipping works on data already lost and can only estimate the missing peaks. Folding changes the acquisition so that the peaks are measured, then reconstructs them by inverting a known nonlinearity. The two approaches are complementary: declipping still applies when a fold reconstruction is reported as unrecoverable (Section 3.6).

### 2.4 Phase unwrapping

First-order difference unwrapping is the classical Itoh procedure from interferometric phase measurement [14]. Its validity condition (absolute sample-to-sample change below half the wrap period) is the condition analysed in Section 4.

---

## 3. Method

### 3.1 Fold (modulo) capture

Let $x[n]$ be the sampled analog input and $\lambda > 0$ the fold threshold. The ideal folding front end outputs

$$
y[n] \;=\; \mathcal{M}_\lambda\big(x[n]\big) \;\triangleq\; \big((x[n] + \lambda) \bmod 2\lambda\big) - \lambda \;\in\; [-\lambda,\, \lambda),
$$

so that

$$
x[n] \;=\; y[n] + 2\lambda\, m[n], \qquad m[n] \in \mathbb{Z}.
$$

The integer sequence $m[n]$ (the wrap count) is not stored. An $N$-bit quantizer follows the fold. It is modelled as an ideal mid-riser with step $\Delta = \lambda / 2^{N-1}$ on $[-\lambda, \lambda)$.

### 3.2 Baseline: hard clipping

The reference behaviour is saturation at the same threshold:

$$
c[n] \;=\; \min\!\big(\lambda,\, \max(-\lambda,\, x[n])\big).
$$

Throughout this report, silent soft saturation in a sensor or DAQ is modelled as hard clipping at $\lambda$ with no overload flag.

### 3.3 First-order unwrapping

Define the wrapped first difference

$$
\tilde{d}[n] \;=\; \big(y[n] - y[n-1]\big) - 2\lambda\, \operatorname{round}\!\left(\frac{y[n]-y[n-1]}{2\lambda}\right) \;\in\; [-\lambda,\, \lambda],
$$

and the unwrapped estimate

$$
\hat{x}[n] \;=\; y[0] + \sum_{k=1}^{n} \tilde{d}[k].
$$

Section 4.1 shows that $\hat{x}[n] = x[n] - 2\lambda\, m[0]$ for all $n$ under the recovery condition. The estimate is therefore exact apart from a single unknown global offset.

### 3.4 Blind absolute-level recovery

IEPE sensors are AC-coupled (constant-current excitation behind a coupling capacitor), so the long-run mean of the measured signal is close to zero. The global offset is chosen as

$$
k^\star \;=\; \operatorname{round}\!\left(-\frac{\mu}{2\lambda}\right), \qquad \tilde{x}[n] = \hat{x}[n] + 2\lambda\, k^\star,
$$

where $\mu$ is either the record mean (zero-mean prior) or the mean of the minimum-variance window of length $W$ (quiet-baseline prior, $W = 2048$ samples by default). This choice is correct whenever the true level estimate lies within $\lambda$ of zero. No reference recording is used. The audio results in v0.1 picked $k$ against the original signal (an oracle). Section 6.1 reports both.

### 3.5 Blind diagnostics

Three checks use only the folded samples $y$ and the reconstruction $\tilde{x}$:

* **Slip check.** Let $\mu_{\mathrm{start}}$ and $\mu_{\mathrm{end}}$ be the quiet-window means (window 1024 samples) inside the first and last 20 % of the record. Flag if $\lvert \mu_{\mathrm{start}} - \mu_{\mathrm{end}} \rvert > \lambda$. An unwrap error during an event leaves a persistent $2\lambda$ step in the baseline, and this check detects that step.
* **Edge check.** Flag if any wrapped step satisfies $\lvert \tilde{d}[n] \rvert \ge 0.9\,\lambda$, meaning the reconstruction ran within 10 % of its limit.
* **Rail check.** Count samples with $\lvert y[n] \rvert \ge \lambda - \epsilon$ (with $\epsilon$ one LSB for a quantized capture). An ideal fold output never sits at the rail. A non-ideal fold can push values past the converter range, where they clip (Section 3.7).

### 3.6 Capture status

The checks combine into one status per capture, in priority order:

| Status | Condition | Interpretation | Recommended handling |
|---|---|---|---|
| `UNRECOVERABLE` | slip **or** edge check set | unwrap may have slipped; level may be wrong by multiples of $2\lambda$ | do not use the reconstruction; fall back to the clipped value and report an overload (see below) |
| `BOUNDED_ACCURACY` | rail count > 0 (and not `UNRECOVERABLE`) | unwrap held, but some overload samples were clipped at the converter rail | use the reconstruction; tag overload peaks with a bounded-accuracy qualifier |
| `RECOVERED` | input exceeded $\lambda$, no flag | overload reconstructed | use the reconstruction; record that an overload occurred |
| `IN_RANGE` | input never exceeded $\lambda$ | conventional linear capture | normal handling |

**Fallback output for `UNRECOVERABLE`.** The reference implementation (`shockdaq.recover_or_clip`) discards the reconstruction and emits the folded samples $y$. Wherever $\lvert x \rvert < \lambda$ these equal the input exactly. Inside an overload event they are bounded in $[-\lambda, \lambda)$. A blind event mask marks those samples as untrusted, together with every sample at the converter rail, and the peak is reported as a lower bound, $\ge \lambda$. (The rail samples were added in v1.6: on measured records a wrap-threshold error can leave a slow excursion just past $\lambda$ unwrapped and clipped at the rail, outside the event mask; Section 6.6.) This carries the same information as a clipped capture with an overload flag. Clipping the reconstruction at $\pm\lambda$ was rejected: after a slip the reconstructed baseline is offset by $2\lambda$, so the clipped tail sits at the rail. On seven failing captures (the six seed-7 failure-map bursts at 8 kHz ring with $A$ = 8–40 V, and the past-limit impact case), clipping the reconstruction gave −11 to −16 dB SNR relative to a true hard clip (the hard-clipped input as reference), against −0.9 to +1.9 dB for the folded samples. Over all 33 failing cells of the seed-7 grid the ranges are −18 to −11 dB and −1.0 to +8.7 dB. The event mask covered every $\lvert x \rvert \ge \lambda$ sample in 168 burst cells (56 cells × seeds 7–9). It shares the isolated-impulse blind spot of Section 4.6.

### 3.7 Non-ideal front-end model

To test robustness, the ideal fold is replaced by the following model. All parameters are dimensionless fractions of $\lambda$:

$$
\begin{aligned}
m[n] &= \left\lfloor \frac{x[n] + \lambda(1 - e)}{2\lambda} \right\rfloor, \\
y_0[n] &= \operatorname{clip}_{[-\lambda,\lambda)}\!\Big( x[n] - 2\lambda (1+g)\, m[n] + o\,\lambda \Big), \\
y[n] &= Q_N\!\Big( y_0[n] + a\,\lambda \sin\!\big(\pi\, y_0[n]/\lambda\big) \Big),
\end{aligned}
$$

with fold-step gain error $g$ (the front end subtracts $2\lambda(1+g)$ per wrap while recovery assumes $2\lambda$), wrap-threshold error $e$, quantizer offset $o$, a smooth INL bow of amplitude $a$, and optional $N$-bit quantization $Q_N$. Sensor and electronic noise is added before the fold as white Gaussian noise with standard deviation $\sigma = \operatorname{rms}(x)/10^{\mathrm{SNR}/20}$. In that case the ground truth is the noisy input, because folding cannot remove noise that was present before it. The offset term is excluded from the accuracy error, since a conventional ADC has the same offset.

---

## 4. Recovery conditions and failure detection

### 4.1 Exact-recovery condition

**Proposition.** If $\lvert x[n] - x[n-1] \rvert < \lambda$ for all $n \ge 1$, then $\hat{x}[n] = x[n] - 2\lambda\, m[0]$ for all $n$.

*Proof sketch.* $y[n] - y[n-1] = \big(x[n]-x[n-1]\big) - 2\lambda\big(m[n]-m[n-1]\big)$. Wrapping into $[-\lambda, \lambda]$ removes the integer multiple of $2\lambda$ and leaves the unique representative in that interval. When $\lvert x[n]-x[n-1] \rvert < \lambda$, that representative is $x[n]-x[n-1]$ itself, so $\tilde{d}[n] = x[n]-x[n-1]$. Summing gives $\hat{x}[n] = y[0] + x[n] - x[0] = x[n] - 2\lambda m[0]$. $\square$

If a single step violates the condition, $\tilde{d}[n]$ differs from the true step by a nonzero multiple of $2\lambda$. That error persists in every later sample unless a later violation happens to cancel it.

### 4.2 Slew-rate form

A sufficient continuous-time condition is a bound on the slew rate:

$$
\sup_t \lvert \dot{x}(t) \rvert \;<\; \lambda f_s .
$$

For a sinusoid $A\sin(2\pi f t)$ the maximum slew is $2\pi A f$, which gives

$$
A\, f \;<\; \frac{\lambda f_s}{2\pi}.
$$

| Configuration | $\lambda$ | $f_s$ | Slew limit $\lambda f_s$ | Pure-sine limit $A f$ |
|---|---|---|---|---|
| Vibration chain (modelled) | 5 V | 51.2 kHz | 256,000 V/s | ≈ 40,700 V·Hz (e.g. 10 V at ≈ 4.1 kHz) |
| Audio chain (modelled) | 0.45 FS | 48 kHz | 21,600 FS/s | ≈ 3,440 FS·Hz |

The limit scales linearly with $f_s$ and with $\lambda$. It does not depend on how far the signal exceeds $\lambda$, so a slow 40 V transient is recoverable while a fast 6 V transient may not be. Multi-component signals have a tighter limit. The ringing burst used in the failure map (Section 5.3) carries a 0.4× component at 2.1 f, which reduces its admissible $A f$ by a factor of about 1.8 relative to a pure sine.

### 4.3 Quantization

With an $N$-bit quantizer, each folded sample carries an error of at most $\Delta/2$. A conservative condition is $\max \lvert \Delta x \rvert < \lambda - \Delta$. Section 6.4 shows that in practice the plain condition $\max \lvert \Delta x \rvert < \lambda$ predicts the outcome at every resolution tested, while the conservative condition is slightly worse at 4 bits. The recovery boundary does not move between 4 and 24 bits. Quantization therefore limits resolution (error within one LSB of the input) and leaves the recoverable range unchanged.

### 4.4 Noise

Noise added before the fold increases sample-to-sample differences. The recovery condition still applies exactly, but it applies to the noisy input the fold actually sees, not to the noiseless signal on a specification sheet. In practice, the slew specification must be derated by a margin of several noise standard deviations (Section 6.5). Recovery introduces no error beyond the noise itself.

A fitted form of this margin is $\max \lvert \Delta x_{\mathrm{signal}} \rvert < \lambda - k\sigma$, where $\sigma$ is the front-end noise RMS and the margin is clamped to $[0, \lambda]$. The fit used the nine noise rows of the non-ideal sweep (ideal, then 60 to 0 dB SNR; 56 cells × 5 seeds, 2,520 cells). The smallest $k$ on a 0.25 grid with no case of "predicted recoverable but slipped" is 4.75, rounded up to $k = 5$. Against the noiseless specification rule ($k = 0$), false "recoverable" predictions fall from 119 to 0 and, counting only the 2,497 cells whose input actually reaches λ, agreement rises from 2,378 to 2,412 (2,401 to 2,435 of 2,520 if the 23 in-range cells, which agree trivially, are included). The cost is 85 conservative predictions, all on overloaded cells at SNR ≤ 30 dB; rows at 40 dB and above are unchanged. A fit on three seeds alone gave $k = 4$, which still left 4 false predictions on the two held-out seeds. The margin covers noise only. The residual INL-driven misses of Section 6.5 (3–4 cells per INL row) still need the derated rule; the combined form in Section 4.5 clears them.

### 4.5 Front-end errors

When the unwrap holds, each front-end error leaves a bounded peak error that follows directly from the model in Section 3.7:

* **Fold-step gain error $g$:** $\tilde{x}[n] - x[n] = -2\lambda g\, m[n]$, a staircase proportional to the wrap count. At a peak of amplitude $X_{\mathrm{pk}}$ the error is approximately $g\,X_{\mathrm{pk}}$.
* **Threshold error $e$ and offset $o$:** maximum error of about $\lvert e \rvert \lambda$ and $\lvert o \rvert \lambda$. The affected samples spill outside the converter range and clip at the rail.
* **INL bow $a$:** maximum error $a\lambda$. The bow slope at mid-scale, $1 + \pi a$, also narrows the slew limit by roughly a factor $(1 - \pi a)$.

A derated slew condition that accounts for all four is

$$
\max_n \lvert x[n] - x[n-1] \rvert \;<\; \lambda \big(1 - 2\lvert g \rvert - \lvert e \rvert - \lvert o \rvert - \pi a\big).
$$

Combining that derate with the noise margin of Section 4.4 gives the single specification used when both are present:

$$
\max_n \lvert \Delta x_{\mathrm{signal}} \rvert \;<\; \lambda D - k\sigma,
\qquad
D = \max\big(0,\, 1 - 2\lvert g \rvert - \lvert e \rvert - \lvert o \rvert - \pi\lvert a \rvert\big),
$$

with the right-hand side clamped at zero. On the INL and combined rows of the non-ideal sweep (1,400 cells, five seeds; 1,376 of them overloaded), this combined rule removes the 12 residual false-"recoverable" predictions that the noise margin alone left, at a cost of 19 additional conservative cells (14 of them on the 5 % INL row). Ideal and ≥ 40 dB rows are unchanged. For live firmware, $\sigma$ need not be known a priori: the sample standard deviation of the quietest window of the folded capture estimates it (at most 3.6 % relative error over five synthetic quiet-baseline-plus-noise records, one of them folded mid-overload).

The gain-error staircase returns to zero whenever the signal returns to baseline ($m = 0$). The slip check therefore cannot detect it, and neither can the edge check. This accuracy error is invisible to blind diagnostics and must be removed by calibration (Section 7).

### 4.6 Scope of the blind diagnostics

The slip check detects persistent level errors, and the edge check detects reconstruction close to its limit. Neither detects an isolated violation that returns the reconstruction to the correct level afterwards. The audio test signal `harsh_kick` is an example. It has single-sample spikes of 2.5 FS with $\lambda = 0.45$. The true step of about 2.5 wraps to a residual of about −0.2 ($0.44\lambda$, below the 0.9λ edge threshold). The spike then returns to baseline, so no level slip remains. The reconstruction is wrong at those samples (SNR 14.1 dB, below the 16.5 dB of hard clipping), yet both checks read clear (Section 6.1). The zero-silent-failure result of Section 6.3 therefore holds for the ringing-transient signal class tested there. It is not a general guarantee. Isolated single-sample excursions larger than $\lambda$ need either a slew-limiting anti-alias filter ahead of the fold (Section 9) or a separate impulse detector.

---

## 5. Experimental setup

### 5.1 Audio test signals ($f_s$ = 48 kHz, $\lambda$ = 0.45 FS)

| Signal | Duration | Description | Peak / $\lambda$ |
|---|---|---|---|
| `tone_burst` | 1.0 s | 440 Hz sinusoid, raised-cosine envelope, peak 1.8 | 4.0 |
| `speech_like` | 2.0 s | three tones (180/900/2100 Hz) with 3.5 Hz syllabic modulation, three Gaussian-windowed 320 Hz bursts (peak 2.15), white noise 0.01 | 4.8 |
| `music_peaks` | 2.5 s | 110–330 Hz harmonic bed, seven kick-like Gaussian bursts (60 Hz + 1.8 kHz), noise 0.008 | 7.8 |
| `harsh_kick` | 1.0 s | 220 Hz tone at 0.15 with three single-sample ±2.5 spikes (deliberate failure case) | 5.6 |

Amplitudes are in units of digital full scale before the fold, so values above 1 represent the analog headroom that a folding front end would capture. Listening WAV files are peak-normalized. All metrics use the unscaled floating-point arrays.

### 5.2 Vibration test signals ($f_s$ = 51.2 kHz, $\lambda$ = 5 V)

| Case | Description |
|---|---|
| `gearbox_startup` | 2 s linear chirp 20 → 400 Hz with second harmonic and rising envelope, three Gaussian-windowed run-up transients (85 Hz + 1.2 kHz), noise 0.1 V RMS |
| `impact_transient` | 1.5 s quiet 60/180 Hz baseline, two damped ringing impacts (850 and 970 Hz fundamentals, 0.4× component at 2.1 f; rise 1.8 ms, decay 12 ms) |
| `impact_too_fast` | as `impact_transient` with amplitude parameter 60 V. Deliberately exceeds the slew limit |
| `gearbox_fold_long` | `gearbox_startup` through a non-ideal fold with fold step 1 % long ($g = +0.01$) |

### 5.3 Failure-map grid

A single damped ringing burst (Section 5.2 envelope, 0.5 s record, impact at 40 % of the record, 60 Hz baseline at 0.4 V, white noise 0.075 V RMS) is swept over amplitude parameter $A \in \{6, 8, 10, 14, 20, 30, 40\}$ V and ring frequency $f \in \{0.5, 1, 2, 3, 4, 6, 8, 12\}$ kHz. That gives 56 cells per noise seed. Five seeds (7–11) give 280 cells. The measured peak $\lvert x \rvert$ is 0.82–0.98 A over all 280 cells, so the 6 V row sits at the threshold: its peaks are 4.94–5.87 V, and 5 of its 40 cells never exceed $\lambda$. Those 5 cells (peaks 4.94–4.99 V) are recovered trivially, because the fold is the identity below $\lambda$, so from v1.5 on all recovery, agreement and accuracy counts are stated over the 275 overloaded cells (input peak $\ge \lambda$). With sensor noise added (Section 6.5) the overloaded count per configuration is 275–280. Recovery is always blind (quiet-baseline prior).

### 5.4 Metrics and outcome definitions

* **SNR:** $10\log_{10}\big(\sum x^2 / \sum (x-\tilde{x})^2\big)$. It is reported as 120 dB when the error energy is below $10^{-12}$ (numerically exact), so 120 dB is a ceiling, not a measurement.
* **Peak error:** $\big\lvert \max\lvert x \rvert - \max\lvert \tilde{x} \rvert \big\rvert$.
* **HF spectral bias:** relative difference in RMS spectral magnitude between estimate and reference over 0.15–0.45 of Nyquist. This is a simple indicator, not a standard vibration metric.
* **Recovered (ideal front end):** blind SNR ≥ 60 dB.
* **Recovered (quantized):** every reconstructed sample within one LSB of the input.
* **Recovered (non-ideal):** no unwrap slip, i.e. maximum absolute error < $\lambda$. **Accurate:** recovered, with maximum error ≤ 1 % of the true peak.
* **Silent failure:** not recovered, with neither the slip nor the edge check set. **Slip false alarm:** recovered, with the slip check set.

### 5.5 Software

Python 3 with NumPy, CPU-only, deterministic seeds. SciPy is used only to read the MATLAB files of Section 6.6. The test suite (`python -m pytest -q`) runs in GitHub Actions CI on every push and pull request to `main` (`.github/workflows/ci.yml`, Python 3.11 and 3.12); the test count is not hardcoded here, see the CI run for the commit. The full measured-record sweep test (`tests/test_realdata.py`) is skipped unless the CWRU files have been cached by `python -m foldcrypt shockdaq-real`; a local run with the cache is logged in `artifacts/cwru-run-2026-10-17.log`. CI also runs `pip-audit`, which audits the installed third-party dependencies only: foldcrypt itself is not on PyPI, so it is excluded (`--skip-editable`).

---

## 6. Results

All values below were regenerated on 2026-10-13 (Section 6.6 on 2026-10-14) with the commands in Section 10.

### 6.1 Audio

**Table 1.** Fold-and-unwrap compared with hard clip, $\lambda = 0.45$, $f_s$ = 48 kHz. Fold fraction is the fraction of samples with $\lvert x \rvert > \lambda$.

| Signal | Peak | max $\lvert\Delta x\rvert$ | Fold fraction | SNR, fold (dB) | SNR, clip (dB) | Difference (dB) | Slew condition met |
|---|---|---|---|---|---|---|---|
| tone_burst | 1.80 | 0.10 | 71.7 % | 120.00 (ceiling) | 4.22 | +115.78 | yes |
| speech_like | 2.15 | 0.13 | 15.4 % | 120.00 (ceiling) | 4.12 | +115.88 | yes |
| music_peaks | 3.49 | 0.30 | 9.0 % | 120.00 (ceiling) | 3.32 | +116.68 | yes |
| harsh_kick | 2.50 | 2.51 | < 0.01 % (3 samples) | 14.08 | 16.48 | −2.39 | **no** |

The demo selects the global offset against the original (oracle). Applying the blind zero-mean and quiet-baseline priors of Section 3.4 instead gives identical results ($k^\star = 0$, same SNR) on all four signals. For `harsh_kick`, the slip and edge checks both read clear, which is the blind-spot described in Section 4.6.

The three signals that satisfy the slew condition are reconstructed to numerical precision. The signal that violates it is reconstructed worse than hard clipping. The difference figures (+116 dB) reflect the 120 dB ceiling and are not perceptual measures. On these synthetic signals, the meaningful result is that reconstruction is exact inside the slew condition.

### 6.2 Vibration: individual cases

**Table 2.** $\lambda = 5$ V, $f_s$ = 51.2 kHz. "Oracle" picks the global offset using the original. "Blind" uses the zero-mean prior.

| Case | Peak (V) | max $\lvert\Delta x\rvert$ (V) | Peak err., clip (V) | Peak err., fold (V) | SNR clip (dB) | SNR fold, oracle (dB) | SNR fold, blind (dB) | Blind = oracle | HF bias clip / fold | Slip/edge | Rail samples | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gearbox_startup | 12.82 | 0.94 | 7.819 | 0.000 | 13.35 | 120.00 | 120.00 | yes | 0.014 / 0.000 | — | 0 | RECOVERED |
| impact_transient | 8.27 | 1.21 | 3.267 | 0.000 | 19.35 | 120.00 | 120.00 | yes | 0.080 / 0.000 | — | 0 | RECOVERED |
| impact_too_fast | 53.47 | 7.42 | 48.466 | 303.315 | 2.22 | −31.27 | −29.70 | no | 3.012 / 16.114 | slip + edge | 0 | UNRECOVERABLE |
| gearbox_fold_long | 12.82 | 0.94 | 7.819 | 0.100 | 13.35 | 42.00 | 42.00 | yes | 0.014 / 0.001 | — | 92 | BOUNDED_ACCURACY |

Hard clipping loses 7.8 V of a 12.8 V run-up peak and 3.3 V of an 8.3 V impact, and no clipping flag is raised. Inside the slew limit, fold recovery is exact and blind level recovery matches the oracle. Past the slew limit (`impact_too_fast`, max step 7.4 V > λ), the fold reconstruction is far worse than clipping. The status word reports it as `UNRECOVERABLE`, so the clipped values plus an overload flag are used instead. With a 1 % long fold step, the unwrap holds. 92 samples clip at the rail, the peak error is 0.10 V of 12.8 V, and the capture is reported as `BOUNDED_ACCURACY`.

Blind level recovery was also tested on records that begin in the middle of an overload (the first sample already wrapped). There, trusting the first sample ($k = 0$) gives −13.8 dB (gearbox) and −24.4 dB (impact), while both blind priors select the correct offset ($k^\star = +1$ and $-1$) and reach the 120 dB ceiling. When a DC shift of $1.2\lambda$ is added to the gearbox record, so the signal is no longer AC-coupled, the zero-mean prior fails (−4.0 dB). This is the expected limit of the prior.

### 6.3 Failure map (ideal front end)

**Table 3.** Outcome grid, seed 7 (56 cells, all 56 overloaded). `ok` = recovered blind; `ok~` = recovered with edge warning; `F!` = failed and flagged; `FS` = failed silently (none occurred).

| $A$ (V) \ ring (Hz) | 500 | 1000 | 2000 | 3000 | 4000 | 6000 | 8000 | 12000 |
|---|---|---|---|---|---|---|---|---|
| 6  | ok | ok | ok | ok | ok | ok~ | F! | F! |
| 8  | ok | ok | ok | ok | ok | F! | F! | F! |
| 10 | ok | ok | ok | ok | F! | F! | F! | F! |
| 14 | ok | ok | ok | F! | F! | F! | F! | F! |
| 20 | ok | ok | F! | F! | F! | F! | F! | F! |
| 30 | ok | ok | F! | F! | F! | F! | F! | F! |
| 40 | ok | F! | F! | F! | F! | F! | F! | F! |

**Table 4.** Failure-map summary.

| | Seed 7 | Seeds 7–11 |
|---|---|---|
| Cells | 56 | 280 |
| Overloaded cells (input peak ≥ λ) | 56 | 275 |
| Recovered / failed (overloaded cells) | 23 / 33 | 109 / 166 |
| In-range cells (never reach λ; trivially "recovered") | 0 | 5 |
| Slew rule agrees with outcome (overloaded cells) | 56 / 56 | 275 / 275 |
| Failures flagged (slip or edge) | 33 / 33 | 166 / 166 |
| — caught by slip check | 33 | 157 |
| — caught by edge check | 33 | 166 |
| Silent failures | 0 | 0 |
| Slip false alarms on recovered cells | 0 | 0 |
| Edge warnings on recovered cells | 1 | 7 |

The boundary follows the slew rule exactly on every overloaded cell. Before v1.5 this table read 114 / 166 recovered / failed and 280 / 280 agreement; those counts included the 5 in-range cells. Every failure in this signal class is flagged. Correction to earlier repository notes: the slip check alone catches 157 of 166 failures over five seeds, not all of them. The edge check catches all 166, and the combined status catches all 166. The edge check also produces 7 warnings on recovered cells near the boundary. Those are conservative warnings, not missed failures.

### 6.4 Quantization

**Table 5.** The same 56-cell grid (seed 7; all 56 overloaded) through an $N$-bit modulo ADC. "Recovered" means within one LSB of the input. "Tight rule" is $\max\lvert\Delta x\rvert < \lambda - \Delta$.

| Bits | LSB (V) | Recovered | Failed | Plain rule agrees | Tight rule agrees | Flagged | Silent | Slip false alarms | Edge on recovered |
|---|---|---|---|---|---|---|---|---|---|
| ideal | — | 23 | 33 | 56 | — | 33 | 0 | 0 | 1 |
| 4 | 0.6250 | 23 | 33 | 56 | 54 | 33 | 0 | 0 | 1 |
| 6 | 0.1562 | 23 | 33 | 56 | 56 | 33 | 0 | 0 | 1 |
| 8 | 0.0391 | 23 | 33 | 56 | 56 | 33 | 0 | 0 | 1 |
| 12 | 0.0024 | 23 | 33 | 56 | 56 | 33 | 0 | 0 | 1 |
| 16 | 0.0002 | 23 | 33 | 56 | 56 | 33 | 0 | 0 | 1 |
| 24 | < 0.0001 | 23 | 33 | 56 | 56 | 33 | 0 | 0 | 1 |

The same cells fail at every resolution from 4 to 24 bits. The plain slew rule agrees with the outcome in 56 of 56 cells at every depth. The conservative rule is slightly worse at 4 bits (54/56), because worst-case rounding seldom occurs. Quantization limits accuracy to one LSB and leaves the recoverable range and the failure flagging unchanged. The quantization sweep in the CLI uses a single seed. The five-seed result is reported for the ideal front end only (Table 4).

### 6.5 Non-ideal front end

**Table 6.** 280 cells per configuration (56 cells × 5 seeds); every count except "Overloaded" and "Silent" is over the overloaded cells only (input peak ≥ λ; noise raises the count above 275 at low SNR). "Silent" is 0 over all cells. "Rule (noisy)": slew rule evaluated on the input the fold actually saw. "Rule (clean)": rule evaluated on the noiseless burst, as a specification sheet would. "Derated": rule of Section 4.5. "Unflagged > 1 %": recovered with no slip but more than 1 % of peak in error, with neither the slip nor the edge check set.

| Configuration | Overloaded | Recovered | Failed | Rule (noisy) | Rule (clean) | Derated | Flagged | Silent | Slip false alarms | Edge on recovered | Accurate | Unflagged > 1 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ideal | 275 | 109 | 166 | 275 | 275 | 275 | 166 | 0 | 0 | 7 | 109 | 0 |
| noise 60 dB | 275 | 109 | 166 | 275 | 275 | 275 | 166 | 0 | 0 | 7 | 109 | 0 |
| noise 40 dB | 276 | 109 | 167 | 276 | 275 | 276 | 167 | 0 | 0 | 6 | 109 | 0 |
| noise 30 dB | 276 | 109 | 167 | 276 | 275 | 276 | 167 | 0 | 0 | 6 | 109 | 0 |
| noise 20 dB | 278 | 111 | 167 | 278 | 277 | 278 | 167 | 0 | 0 | 11 | 111 | 0 |
| noise 15 dB | 278 | 109 | 169 | 278 | 275 | 278 | 169 | 0 | 0 | 15 | 109 | 0 |
| noise 10 dB | 279 | 99 | 180 | 279 | 265 | 279 | 180 | 0 | 0 | 13 | 99 | 0 |
| noise 5 dB | 280 | 76 | 204 | 280 | 242 | 280 | 204 | 0 | 0 | 4 | 76 | 0 |
| noise 0 dB | 280 | 53 | 227 | 280 | 219 | 280 | 227 | 0 | 0 | 11 | 53 | 0 |
| gain −5 % | 275 | 109 | 166 | 275 | 275 | 268 | 166 | 0 | 0 | 14 | 0 | 95 |
| gain −1 % | 275 | 109 | 166 | 275 | 275 | 272 | 166 | 0 | 0 | 7 | 16 | 86 |
| gain +0.1 % | 275 | 109 | 166 | 275 | 275 | 274 | 166 | 0 | 0 | 7 | 109 | 0 |
| gain +1 % | 275 | 109 | 166 | 275 | 275 | 272 | 166 | 0 | 0 | 7 | 22 | 80 |
| gain +5 % | 275 | 109 | 166 | 275 | 275 | 268 | 166 | 0 | 0 | 7 | 2 | 100 |
| threshold −10 % | 275 | 109 | 166 | 275 | 275 | 268 | 166 | 0 | 0 | 12 | 1 | 96 |
| threshold −2 % | 275 | 109 | 166 | 275 | 275 | 272 | 166 | 0 | 0 | 7 | 59 | 47 |
| threshold +2 % | 275 | 109 | 166 | 275 | 275 | 272 | 166 | 0 | 0 | 7 | 69 | 35 |
| threshold +10 % | 275 | 109 | 166 | 275 | 275 | 268 | 166 | 0 | 0 | 8 | 0 | 101 |
| offset +2 % | 275 | 109 | 166 | 275 | 275 | 272 | 166 | 0 | 0 | 7 | 59 | 46 |
| offset +10 % | 275 | 109 | 166 | 275 | 275 | 268 | 166 | 0 | 0 | 7 | 0 | 102 |
| INL 1 % | 275 | 106 | 169 | 272 | 272 | 275 | 169 | 0 | 0 | 6 | 106 | 0 |
| INL 2 % | 275 | 106 | 169 | 272 | 272 | 274 | 169 | 0 | 0 | 7 | 40 | 59 |
| INL 5 % | 275 | 105 | 170 | 271 | 271 | 261 | 170 | 0 | 0 | 13 | 15 | 79 |
| combined, mild¹ | 275 | 108 | 167 | 274 | 274 | 274 | 167 | 0 | 0 | 6 | 108 | 0 |
| combined, severe² | 276 | 108 | 168 | 275 | 274 | 274 | 168 | 0 | 0 | 7 | 40 | 61 |

¹ 60 dB noise, $g$ = 0.1 %, $e$ = 0.5 %, $o$ = 0.5 %, INL 0.2 %, 16 bit. ² 40 dB noise, $g$ = 0.5 %, $e$ = 1 %, $o$ = 1 %, INL 1 %, 12 bit.

The in-range cells (0–5 per row) are excluded above. They still matter for accuracy: under threshold, offset and INL errors some of them are more than 1 % off without any flag (for example all 5 in-range cells of each INL row, and 5 in the +10 % threshold row). That is a plain-ADC accuracy error, not a fold effect; `python -m foldcrypt claims` lists it per row.

Findings:

1. **No silent unwrap failures and no slip false alarms in any of the 24 configurations** (6,720 non-ideal cells in total, 6,623 of them overloaded).
2. **Noise moves the boundary but does not invalidate the rule.** Evaluated on the noisy input, the rule agrees on every overloaded cell at every noise level (275–280 per row). Evaluated on the noiseless specification, agreement falls to 265 of 279 at 10 dB SNR and 219 of 280 at 0 dB. The maximum reconstruction error relative to the noisy input is zero in every noise configuration. Noise costs slew margin only.
3. **INL narrows the boundary.** In 12 of the 6,623 overloaded non-ideal cells, all in the INL and combined configurations, the plain rule predicted success but the unwrap slipped. All 12 were flagged. The derated rule of Section 4.5 never predicted success for a failing cell (0 of 6,623). In exchange it is conservative: 69 overloaded cells it rejected did in fact recover.
4. **Fold errors cost accuracy, not reliability.** Table 7 gives the observed maximum errors on recovered cells. They match the bounds of Section 4.5.

**Table 7.** Maximum absolute error on recovered overloaded cells.

| Configuration | Max error (V) | Max error / peak | Predicted |
|---|---|---|---|
| gain −5 % | 2.00 | 9.9 % | ≈ $g$ of peak |
| gain −1 % | 0.40 | 2.0 % | ≈ $g$ of peak |
| gain +1 % | 0.30 | 1.8 % | ≈ $g$ of peak |
| gain +5 % | 1.50 | 9.1 % | ≈ $g$ of peak |
| threshold ±2 % | 0.10 | 1.7–1.8 % | $\lvert e\rvert\lambda$ = 0.10 V |
| threshold ±10 % | 0.50 | 9.8–9.9 % | $\lvert e\rvert\lambda$ = 0.50 V |
| offset +2 % / +10 % | 0.10 / 0.50 | 1.8 % / 9.7 % | $\lvert o\rvert\lambda$ |
| INL 1 % / 2 % / 5 % | 0.05 / 0.10 / 0.25 | 1.0 % / 2.0 % / 5.0 % | $a\lambda$ |
| combined, mild | 0.05 | 0.9 % | — |
| combined, severe | 0.20 | 1.9 % | — |

For a peak error of 1 % or less, each of $g$, $e$, $o$ and $a$ must be held to roughly 0.5–1 %. Gain and INL errors are partly invisible to blind diagnostics (Section 4.5), which motivates the calibration in Section 7.

### 6.6 Measured bearing-fault recordings

To test the recovery condition and the blind diagnostics on measured waveforms, the chain was applied to drive-end accelerometer records (units g, 0 hp load, 1796–1797 rpm) from the Case Western Reserve University Bearing Data Center [17], a standard benchmark for rolling-element bearing diagnostics [18]. Seven records are sampled at 48 kHz (normal baseline 97; inner-race, ball and outer-race faults of 0.007 in, records 109, 122, 135, and of 0.021 in, records 213, 226, 238), and six at 12 kHz (records 105, 118, 130, 209, 222, 234, same fault types and sizes). Each 48 kHz record is also evaluated after 4:1 subsampling without an anti-alias filter, to isolate the effect of sample rate on the same physical event. The CWRU acquisition did not overload. Overload is emulated by setting $\lambda = r\cdot\max\lvert x\rvert$ with $r \in \{0.8, 0.6, 0.5, 0.4, 0.33, 0.25\}$, applying an ideal fold, and recovering blindly with the zero-mean prior. A cell is recovered when $\max\lvert\tilde{x}-x\rvert \le 10^{-6}\max\lvert x\rvert$.

**Table 10.** Outcome totals on measured records (120 cells: 20 record variants × 6 thresholds).

| Quantity | Value |
|---|---|
| overloaded cells ($\lambda = r \cdot$ peak, every $r < 1$) | 120 / 120 |
| slew rule $\max\lvert\Delta x\rvert < \lambda$ predicts outcome | 120 / 120 |
| recovered exactly | 26 (all at 48 kHz; 26 / 42 cells) |
| failed | 94 (78 / 78 cells at 12 kHz) |
| failures flagged (slip or edge) | 94 / 94 |
| silent failures | 0 |
| slip false alarms | 0 |
| edge check set on a recovered cell (conservative) | 3 |

**Table 11.** 48 kHz records. Extra range is $20\log_{10}(\max\lvert x\rvert / \max\lvert\Delta x\rvert)$, the largest overload the first-order condition permits. Clipped indicators are at $r = 0.5$; fold-recovered indicators equal the true values wherever recovery succeeds.

| Record | Condition | $\max\lvert\Delta x\rvert$ / peak | Extra range | Lowest $r$ recovered | Clip SNR ($r$=0.5) | Kurtosis true / clipped | Crest factor true / clipped |
|---|---|---|---|---|---|---|---|
| 97 | normal | 0.42 | 7.5 dB | 0.5 | 23.2 dB | 2.8 / 2.5 | 4.2 / 2.2 |
| 109 | inner race 0.007 in | 0.38 | 8.3 dB | 0.4 | 19.5 dB | 6.0 / 4.7 | 6.1 / 3.2 |
| 122 | ball 0.007 in | 0.35 | 9.0 dB | 0.4 | 24.6 dB | 3.1 / 2.8 | 4.9 / 2.5 |
| 135 | outer race 0.007 in | 0.40 | 7.9 dB | 0.5 | 15.8 dB | 6.7 / 4.9 | 5.2 / 2.8 |
| 213 | inner race 0.021 in | 0.37 | 8.7 dB | 0.4 | 21.0 dB | 4.2 / 3.4 | 5.3 / 2.7 |
| 226 | ball 0.021 in | 0.32 | 9.8 dB | 0.33 | 29.7 dB | 3.2 / 3.0 | 5.6 / 2.8 |
| 238 | outer race 0.021 in | 0.40 | 7.9 dB | 0.5 | 19.6 dB | 20.8 / 15.9 | 11.5 / 6.0 |

Three observations follow. First, the recovery condition and the blind diagnostics, developed on synthetic signals, hold on measured impact waveforms with their real noise and quantization: every failure was flagged and no recovered record raised a slip alarm. Second, the usable range extension is modest and set by the sample rate. At 48 kHz the largest per-sample step is 0.32–0.42 of the peak, which permits 7.5–9.8 dB of extra range. At 12 kHz, recorded natively or subsampled, the largest step is 1.03–1.61 times the peak. Recovery requires $\lambda > \max\lvert\Delta x\rvert$ and overload requires $\lambda < \max\lvert x\rvert$, so no overload of these waveforms can be recovered at that rate. Bearing impacts excite structural resonances in the kHz range, which is why the step is large relative to the peak. Third, clipping biases exactly the time-domain indicators used for fault detection: at $r = 0.5$, kurtosis on the 0.021 in outer-race record falls from 20.8 to 15.9 and crest factor from 11.5 to 6.0, whereas recovered records reproduce both exactly. Details and per-cell data are in `docs/shockdaq-realdata.md` and `artifacts/realdata/metrics.json`.

**Non-ideal front end and fallback on measured records (v1.6).** The same 120 record-threshold cells were passed through each of the 25 front-end configurations of Section 3.7 (ideal; additive noise at 60 to 0 dB SNR relative to the record RMS, on top of the record's own noise, fixed seeds; fold-step gain −5 to +5 %; wrap threshold ±2 and ±10 %; offset 2 and 10 %; INL 1, 2 and 5 %; the mild and severe combined rows) and then through the firmware path `shockdaq.recover_or_clip` (blind quiet-window prior, slip/edge/rail checks, fallback to the folded samples on `UNRECOVERABLE`). Error is measured against the input the fold saw, including the converter DC offset, as in Section 6.5. Two properties were tested: no kept reconstruction is off by $\lambda$ or more anywhere (no silent slip), and on fallback every overloaded sample ($\lvert x\rvert \ge \lambda$) is marked untrusted.

**Table 12.** Non-ideal front ends on the measured records (3,000 cells: 120 cells × 25 configurations). "Trusted error" is the largest error, as a fraction of the record peak, on samples the output does not mark untrusted. "Invisible" counts kept reconstructions more than 1 % off whose status is still `RECOVERED` (no slip, edge or rail indication).

| Quantity | Value |
|---|---|
| cells falling back to the folded samples (`UNRECOVERABLE`) | 2,492 (97 of 120 on the ideal front end) |
| cells keeping the reconstruction | 508 (all at 48 kHz) |
| kept reconstructions off by $\ge \lambda$ (silent slip) | 0 |
| overloaded samples left trusted on fallback, event mask only (before v1.6) | 117 in 21 cells (threshold ±2 / ±10 % and combined rows) |
| the same with event mask plus rail samples (v1.6) | 0 |
| kept cells with a trusted sample > 1 % off | 145 (gain ±1 / ±5 %, INL 2 / 5 %, severe combined) |
| of those, invisible | 57 (gain −1 % 16, gain −5 % 16, INL 2 % 11, INL 5 % 14) |
| fallback cells with a trusted sample > 1 % off | 50 (INL 2 % 7, INL 5 % 43; at most 3.9 % of peak) |
| largest trusted error | 8.0 % of peak (gain ±5 %, uncalibrated) |
| fraction of the record marked untrusted on fallback | median 100 % in every configuration (lowest single cell 6.2 %, record 238 at 48 kHz) |

The safety properties carry over to measured data once rail samples are included in the fallback mask: no kept reconstruction slipped, and no overloaded sample was left trusted. The accuracy limits are those of Sections 6.5 and 7: uncalibrated gain and INL errors give a bounded error (here up to 1.6 % of peak at $\lvert g\rvert$ = 1 %, 8.0 % at 5 %, 4.0 % at INL 5 %), and the 57 invisible cells all come from the short-fold-step and INL rows, the error types the calibration of Section 7 addresses (Table 9 on synthetic data; Table 13 below on these records). On fallback the folded samples carry the converter's INL, so INL also limits the accuracy of the samples left trusted. Finally, the fallback mask is honest but not selective on these records. On these records the suspicious steps lie closer together than the 1,024-sample merge gap, so the overload events merge and in most fallback cells the whole record is marked untrusted. Shortening the merge gap from 1,024 to 16 samples still covered every overloaded sample but marked a median 79 % of the record, so the default was not changed (`scripts/probe_fallback_mask.py`). A local run of the Table 12 sweep, the probe and the full test suite with the CWRU cache present is committed as [`artifacts/cwru-nonideal-run-2026-10-19.log`](../artifacts/cwru-nonideal-run-2026-10-19.log). For continuously impacting machines, a fallback capture is in practice a rejected capture with a correct overload flag.

**Calibration on measured records (v1.7).** The one-tone calibration of Section 7 was applied to every cell of Table 12. For each record, threshold and front-end configuration, the 159.2 Hz calibration tone was folded by the same front end at the record's $\lambda$ and sample rate, $\hat{g}$ and $\alpha_k$ were fitted, the INL correction was applied to the folded record, and `recover_or_clip` undid wraps with the calibrated step. The calibration was applied to all 25 configurations, including those whose error it does not model (noise, threshold, offset), so any harm it does there would appear in the counts. Hypothesis: at 60 dB injection SNR the 57 invisible cells fall to 0, with still no silent slip and no overloaded sample left trusted. Falsifier: any invisible cell, slip or uncovered sample after calibration.

**Table 13.** Table 12 sweep (3,000 cells) without calibration and with calibration at four injection SNRs, with and without the residual acceptance gate of Section 7.4. "Rejected" counts cells whose calibration failed the gate and was therefore not applied. Columns as in Table 12; "bad kept / bad fallback" count cells with a trusted sample more than 1 % of peak off.

| Run | Injection SNR | Gate | Rejected | Fallback | Silent slip | Uncovered samples | Bad kept / bad fallback | Invisible | Largest trusted error (% of peak) |
|---|---|---|---|---|---|---|---|---|---|
| uncalibrated (Table 12) | – | – | – | 2,492 | 0 | 0 | 145 / 50 | 57 | 8.000 |
| calibrated | 60 dB | on | 0 | 2,489 | 0 | 0 | 0 / 0 | 0 | 0.037 |
| calibrated | 60 dB | off | – | 2,489 | 0 | 0 | 0 / 0 | 0 | 0.037 |
| calibrated | 50 dB | on | 3,000 | 2,492 | 0 | 0 | 145 / 50 | 57 | 8.000 |
| calibrated | 50 dB | off | – | 2,488 | 0 | 0 | 0 / 0 | 0 | 0.467 |
| calibrated | 40 dB | on | 3,000 | 2,492 | 0 | 0 | 145 / 50 | 57 | 8.000 |
| calibrated | 40 dB | off | – | 2,476 | 0 | 0 | 524 / 19 | 216 | 4.850 |
| calibrated | 20 dB | on | 3,000 | 2,492 | 0 | 0 | 145 / 50 | 57 | 8.000 |
| calibrated | 20 dB | off | – | 2,996 | 4 | 9,199 | 4 / 2,465 | 4 | 142.371 |

The hypothesis held at 60 dB: no invisible cell, no slip, no uncovered sample, and no trusted sample more than 0.04 % of peak off in any configuration. The small error that calibration adds to the ideal and unmodelled rows (up to 0.04 % of peak, from the noise of the estimated $\hat{g}$) is far below the 1 % bar. The ungated rows show the hazard. With a noisy calibration tone, an inaccurate $\hat{g}$ and inaccurate INL coefficients are applied to every channel, including channels that had no error to correct. At 40 dB this produced more invisible errors than no calibration (216 against 57). At 20 dB the INL correction distorted the folded samples enough that 4 kept reconstructions slipped and the fallback mask missed 9,199 overloaded samples. The residual gate rejects every calibration at 50 dB or below and accepts every one at 60 dB, and a rejected calibration leaves the result identical to the uncalibrated run. The gate is conservative: ungated, the 50 dB calibration also removed all 57 invisible cells on these records (largest trusted error 0.47 % of peak), but its $\hat{g}$ misses the 10⁻³ target of Section 7.2 on the synthetic grid, so it is rejected. `python scripts/probe_cal_gate.py` reproduces Table 13; the local run is committed as [`artifacts/cwru-cal-run-2026-10-20.log`](../artifacts/cwru-cal-run-2026-10-20.log). As in the rest of this section, the front-end errors are applied in software with the same model the calibration assumes, so this shows that the calibration works on measured waveforms, not that it captures every error of a real front end.

*Reproducibility note:* every number in this section is reproducible with `python -m foldcrypt shockdaq-real --cells`, which downloads the 13 CWRU records (about 45 MB, SHA-256 checked) and needs the `[real]` extra (SciPy). Because of that download, Section 6.6 is **not checked in CI**: the matching test (`tests/test_realdata.py::test_cached_cwru_sweep_has_no_silent_failures`) is skipped unless the files are cached locally. A full local re-run on 2026-10-17 (code commit `a480ef2`, Python 3.13.5; command, data SHA-256 checksums, complete output, the formerly skipped test passing, and a number-by-number comparison with Tables 10–11 and this text, all matching) is committed as [`artifacts/cwru-run-2026-10-17.log`](../artifacts/cwru-run-2026-10-17.log); `python scripts/check_cwru_numbers.py` repeats that comparison for Tables 10–13 against the committed metrics files (this part runs in CI); with `--recompute` it also verifies the pinned SHA-256 checksums, re-runs the sweeps from the cached records and diffs every field against the committed files, and `--table13-all` re-runs every calibrated row of Table 13. A full local run on 2026-10-21 is committed as [`artifacts/cwru-check-run-2026-10-21.log`](../artifacts/cwru-check-run-2026-10-21.log). The raw CWRU data is not committed.

**Second dataset: Paderborn KAt at 64 kHz (v1.8).** To test whether the sample-rate finding carries to another rig and sensor chain, the same chain (Table 10 method) was run on the `vibration_1` channel of the Paderborn University KAt Bearing DataCenter [19], obtained from the Zenodo mirror [20]: bearings K001 (healthy), KA04 (outer ring, fatigue pitting) and KI04 (inner ring, fatigue pitting), measurement 1 at each of the four operating conditions, 64 kHz, 4 s, plus 4:1 subsampled copies (16 kHz); 144 cells. Four predictions were recorded before scoring (`artifacts/paderborn/prereg-2026-10-23.md`). Held: the slew rule predicted 144/144 cells; 0 silent failures (140 failures, all flagged); at 16 kHz no record had headroom (12/12). Falsified: "every 64 kHz record has headroom and the median is at least 7.5 dB". Median headroom was +0.38 dB, 3 of 12 records had none, and only the four outer-ring records at $r$ = 0.8 recovered (4/144 cells). The cause is single-sample spikes: on the healthy and inner-ring records the peak is one sample that jumps away and straight back, so $\max\lvert\Delta x\rvert \approx$ peak (49–845 such spikes per record; 0–2 on the outer-ring records, which keep 3.2–4.2 dB; 0 on the seven CWRU 48 kHz records). The origin of the spikes is examined in the next paragraph. The safety result therefore transfers to a second dataset; the range benefit does not, and a high sample rate is necessary but not sufficient. Reproduce with `python scripts/run_paderborn.py` (about 530 MB of archives, MD5 and SHA-256 checked; needs `unar`); details in `docs/shockdaq-paderborn.md`.

**Origin of the Paderborn spikes (v1.9).** Three hypotheses, their statistics, thresholds and seed were committed before the analysis (`artifacts/paderborn/prereg-2026-10-25.md`). The rig data used are from [19]: 6203 test bearing with 8 balls, ball diameter 6.75 mm, pitch diameter 28.55 mm and 0° contact angle, giving ball-pass factors BPFO = 3.0543 and BPFI = 4.9457 times shaft frequency (catalogue values 3.0531 and 4.9469 [21]); inverter switching frequency 16 kHz; accelerometer charge amplifier low-passed at 30 kHz; phase currents and vibration sampled synchronously at 64 kHz. The 8 records with at least 10 spikes (healthy K001 and inner-ring KI04, four conditions each) were analysed, with KA04 as a spike-free control. Phase locking of the spike times to a band was measured by the vector strength $R$ with a Rayleigh test, Bonferroni-corrected across the band, at $\alpha = 10^{-3}$.

**Table 14.** Spike-origin hypotheses on the 8 spike-bearing Paderborn records (pre-registered criteria, `artifacts/paderborn/spike-probe-2026-10-25.log`).

| Hypothesis | Criterion (evidence per record) | Records with evidence | Verdict |
|---|---|---|---|
| H1 electrical | spike times locked to 16 kHz ± 1 %, or ≥ 50 % of spikes within ±2 samples of a phase-current step above its 99th percentile (≥ 3 × chance) | 8/8 (16 kHz band 8/8, $R$ = 0.30–0.89, $p \le 2.3\cdot10^{-4}$; current criterion 1/8) | **held** |
| H2 mechanical | spike times locked to $f_r$, BPFO or BPFI (± 3 %), no decoy band locked | 1/8 (2/8 ignoring the decoy rule); $f_r$ 0/8; BPFI never below $p = 10^{-3}$ on KI04 | **falsified** |
| H3 pre-fold filter | causal 4th-order Butterworth low-pass; ≥ 3 dB headroom on ≥ 7/8, fault line within 3 dB, 0 silent failures | 10 kHz: headroom 3.13–6.30 dB on 8/8 (raw −0.60 to +0.75 dB), fault-line change on KI04 + KA04 −0.46 to +2.02 dB, 14/48 cells recovered (raw 0/48), 0 silent | **held** (10 kHz) |

At 5 kHz the low-pass gave 8.58–10.86 dB and recovered 35/48 cells with no silent failure, but reduced the BPFI envelope line of one inner-ring record from 24.2 to 21.1 dB, just past the pre-registered 3 dB limit, so that variant is recorded as falsified. A 3-point median, reported only as a bound because no analog filter is a median, reached 3 dB on none of the 8 records (−0.41 to +2.24 dB). The current-coincidence fraction was 28–56 % of spikes against 3.9–6.3 % at random samples, a 5–14-fold excess that nevertheless met the 50 % threshold on only one record; no spike appears on the current channels at the same sample. Two further checks were added after the pre-registered run and are reported as exploratory. Every spike-bearing record is locked to 100 Hz ($R$ = 0.74–0.96), including the 900 rpm records, whose motor electrical frequency (60 Hz) is not locked ($R$ = 0.12 and 0.15). Equal-width control bands at 8, 12, 20 and 24 kHz are locked in none of 32 record-bands (lowest $p = 2.3\cdot10^{-3}$), so the 16 kHz result is specific to the switching frequency. The pre-registered decoy bands were triggered on 6 of 8 records, mainly by one decoy whose band edge falls 4.5 Hz from the 100 Hz locking; the H2 verdict holds with or without the decoy rule. The coupling path (radiated or conducted switching interference, ground return, supply-gated bursts) was not identified. Reproduce with `python scripts/probe_paderborn_spikes.py` (about 25 s once the archives are cached); details in `docs/shockdaq-paderborn.md`.

**Held-out confirmation (v1.10).** The v1.9 probe was re-run unchanged on measurements 2–5 of the same 12 bearing × condition cells (48 records, SHA-256 pinned before analysis), under rules committed beforehand (`artifacts/paderborn/prereg-2026-10-26-heldout.md`). 32 records are spike-bearing (all K001 and KI04; 24–493 spikes).

**Table 15.** Held-out confirmation on 32 spike-bearing Paderborn records (pre-registered criteria, `artifacts/paderborn/heldout-2026-10-26.log`).

| Rule | Criterion | Result | Verdict |
|---|---|---|---|
| R1 | 100 Hz ± 3 % locked on ≥ 90 % | 32/32, $R$ = 0.40–0.98 | **held** |
| R1b | at 900 rpm: 100 Hz on ≥ 90 % and motor $f_e$ = 60 Hz on ≤ 25 % | 100 Hz 8/8, $f_e$ 1/8 | **held** |
| R2 | 16 kHz ± 1 % locked on ≥ 90 % | 30/32 | **held** |
| R3 | mechanical evidence (v1.9 H2 rule) on ≤ 25 % | 3/32 (healthy K001 at 900 rpm, BPFO band edge) | **held** |
| R4 | 10 kHz low-pass: ≥ 3 dB on ≥ 87.5 %, no fault line lost, 0 silent | 27/32 at 2.13–6.58 dB; 0 of 32 lines lost (−1.79 to +1.55 dB); 50/192 cells recovered, 0 silent | **inconclusive** |

The 5 kHz low-pass, reported descriptively, again lost the inner-ring line on the N15_M07_F04 condition (2 records, by 3.9 and 3.3 dB). An observation made after the run: the spike-free KA04 held-out records themselves have 1.60–5.04 dB raw headroom, 5 of 16 below 3 dB, so the 3 dB bar, taken from KA04 measurement 1, is not a stable property of spike-free data on this rig. Reproduce with `python scripts/heldout_paderborn.py` (about 75 s); details in `docs/shockdaq-paderborn.md`.

**Spike phase within the supply cycle (v1.11).** A 100 Hz lock fixes the period of the spike pattern but not where in the cycle the spikes fall. Two mechanisms are distinguishable by concentration: bursts confined to part of each cycle (for example rectifier conduction) give a high vector strength against a supply-synchronous reference, whereas switching edges whose coupling probability varies sinusoidally with the supply ripple cannot exceed $R = 0.5$. The reference was built from the currents only, before any phase was computed (`artifacts/paderborn/prereg-2026-10-27-phase.md`): the current space-vector magnitude $|i_s|$ (Clarke transform of the two recorded phase currents, means removed, three-wire assumption), band-passed at 95–105 Hz without phase shift, Hilbert phase, with 0° at the ripple maximum. In a balanced machine $|i_s|$ has no component at the motor electrical frequency. Pre-registered criteria on the 32 held-out spike-bearing records: P1, $R_\text{ref} \ge 2/\pi$ (spikes uniform over half a cycle) with $p < 10^{-3}$ on ≥ 90 % of records; P2, a common phase across records (second-order Rayleigh $R_\text{between} \ge 0.8$, $p < 10^{-3}$, and an independent circular-shift null at $p \le 0.01$); P3, a grand mean within ±45° of the ripple maximum. A pipeline control (99th percentile of $R_\text{ref}$ for random spike sets ≤ 0.2 on every record) gated all three.

**Table 16.** Spike phase against the 100 Hz ripple of $|i_s|$, 32 held-out spike-bearing Paderborn records (`artifacts/paderborn/spike-phase-2026-10-27.log`). The verdict column applies the pre-registered rules; the result column is exploratory where marked.

| Item | Criterion | Result | Verdict |
|---|---|---|---|
| Reference | 100 Hz line of $\lvert i_s\rvert$ ≥ 10 dB above 80–120 Hz | 32/32 valid (21.6–37.1 dB; ripple 0.27–1.48 % of mean) | valid |
| Pipeline control | random-set $R_\text{ref}$ 99th percentile ≤ 0.2 on every record | exceeded on 7 records (up to 0.439; 22–112 spikes) | **failed → P1–P3 untestable** |
| P1 burst-like | $R_\text{ref} \ge 2/\pi$, $p < 10^{-3}$, on ≥ 90 % | 30/32 (exploratory); $R_\text{ref}$ 0.39–0.95 | untestable |
| P2 common phase | $R_\text{between} \ge 0.8$, $p < 10^{-3}$, shift null $p \le 0.01$ | 0.873, $p = 2.6\cdot10^{-11}$, shift null $p = 5.0\cdot10^{-4}$ (exploratory) | untestable |
| P3 near ripple maximum | grand mean within ±45° | −65.7° (exploratory; between the ±45° and ±90° bars) | untestable |

The control failed because the bar was fixed rather than scaled with spike count: for $N$ random phases the 99th percentile of $R$ is approximately $\sqrt{\ln 100 / N}$, which exceeds 0.2 for $N < 116$. The observed null percentiles are 0.959–1.049 times that value on all 32 records, so the reference itself adds no concentration; the failure is in the criterion, not the pipeline. Restricting the exploratory reading to the 25 records that pass the fixed bar gives the same picture (23/25 burst-like, $R_\text{between}$ = 0.841, grand mean −66.7°). At 900 rpm, where neither the motor frequency (60 Hz) nor its second harmonic is near 100 Hz, the 8 records give $R_\text{ref}$ = 0.735–0.949 and a grand mean of −60.7°, within 7.1° of the 1500 rpm records. Read with these caveats, the spikes are supply-synchronous bursts at a fixed point roughly 1.8 ms ahead of the current-magnitude ripple maximum, not uniformly gated switching edges. Whether that point is rectifier conduction cannot be decided from these data, because the dataset does not record the DC-link voltage and the phase relation between DC-link ripple and current ripple depends on the drive's current control. Reproduce with `python scripts/probe_spike_phase.py` (about 10 s); details in `docs/shockdaq-paderborn.md`.

**Confirmatory re-run on fresh records (v1.12).** The v1.11 reading was turned into fixed predictions and tested on 40 records not previously analysed: measurements 6–10 of bearings K001 and KI04 under all four operating conditions, extracted from the same checksum-verified archives and SHA-256-pinned before analysis (`artifacts/paderborn/prereg-2026-10-28-phase-confirm.md`). Reference, statistics and shift null are unchanged; the pipeline control is now $\text{99th percentile} \le 1.2\sqrt{\ln 100 / N}$ per record, and the phase prediction is tied to the v1.11 estimate (−65.7°).

**Table 17.** Confirmatory spike phase, 40 fresh spike-bearing Paderborn records (`artifacts/paderborn/spike-phase-confirm-2026-10-28.log`).

| Item | Criterion | Result | Verdict |
|---|---|---|---|
| Reference | 100 Hz line of $\lvert i_s\rvert$ ≥ 10 dB above 80–120 Hz | 40/40 valid (16.8–34.5 dB; ripple 0.22–1.52 % of mean) | valid |
| Pipeline control | random-set 99th percentile ≤ $1.2\sqrt{\ln 100/N}$ on every record | 0.952–1.044 × $\sqrt{\ln 100/N}$ (N = 14–657) | passed |
| C1 burst-like | $R_\text{ref} \ge 2/\pi$, $p < 10^{-3}$, on ≥ 80 % | 38/40 (95 %); $R_\text{ref}$ 0.17–0.94; 1 record ≤ 0.5 | **held** |
| C2 common phase | $R_\text{between} \ge 0.8$, $p < 10^{-3}$, shift null $p \le 0.01$ | 0.805, $p = 5.5\cdot10^{-12}$, shift null $p = 5.0\cdot10^{-4}$ (floor of 2,000 draws) | **held** |
| C3 same phase as v1.11 | grand mean within 30° of −65.7° (falsified beyond 60°) | −68.9° (3.2° away; 1.91 ms before the ripple maximum) | **held** |

At 900 rpm (10 records, reference cannot be motor-made) all 10 are burst-like, $R_\text{between}$ = 0.999 and the grand mean is −62.1°; at 1500 rpm (30 records) the grand mean is −71.9°, 9.8° away. C2 passed narrowly: the 1500 rpm subset alone gives $R_\text{between}$ = 0.744, which would be inconclusive by itself. Split by bearing (post hoc, exploratory), KI04 is tight ($R_\text{between}$ 0.967, −62.8°) while the healthy bearing K001 scatters ($R_\text{between}$ 0.657, −77.9°): two K001 records at 1500 rpm and low load sit near +95° to +111°, and the one non-concentrated record (K001, 1500 rpm, F04, measurement 8, $R_\text{ref}$ = 0.17) has the weakest current reference in the set (16.8 dB, ripple 0.22 %). These records are successive recordings of the same two bearings on the same rig and drive, so the result shows the phase is stable within this test bench, not across inverters. Reproduce with `python scripts/confirm_spike_phase.py` (about 9 s); details in `docs/shockdaq-paderborn.md`.

**Condition-matched headroom bar (v1.13).** The low-pass rule of Tables 14–15 compared filtered headroom with a fixed 3 dB bar taken from one spike-free record, and the held-out spike-free records spread 1.60–5.04 dB around it. Measurements 1–5 of the spike-free bearing KA04 group by operating condition (the low-force condition N15_M07_F04 sits about 2 dB lower), so the bar was redefined before any measurement 6–10 headroom was computed: $B_c$ = the lowest KA04 raw headroom in condition $c$ over measurements 1–5, floored to 0.01 dB (3.31, 3.94, 2.95 and 1.60 dB for N15_M07_F10, N09_M07_F10, N15_M01_F10 and N15_M07_F04). The 20 fresh KA04 records were SHA-256-pinned in the same commit as the pre-registration. Named assumption: the spike-free level of KA04 (outer-ring damage) applies to K001 (healthy) and KI04 (inner-ring damage) on the same rig and sensor; this is not tested.

**Table 18.** Condition-matched headroom bar, Paderborn measurements 6–10 (`artifacts/paderborn/headroom-bar-2026-10-29.log`).

| Item | Criterion | Result | Verdict |
|---|---|---|---|
| B1 bar stable | fresh spike-free KA04 raw headroom ≥ $B_c$ on ≥ 70 % and ≥ 3/5 per condition (falsified ≤ 50 %) | 16/20 (80 %; 4, 3, 4, 5 of 5); raw 2.22–5.53 dB; 0 KA04 records spiky | **held** |
| B2 low-pass meets bar | 10 kHz low-pass headroom ≥ $B_c$ on ≥ 87.5 % of spike-bearing records; no fault line lost; 0 silent | 35/40 (87.5 %); 2.75–6.48 dB; lines 0/40 lost; 0 silent; slew rule agrees in 240/240 cells | **held** (no margin) |
| Old fixed bar (descriptive) | 10 kHz low-pass headroom ≥ 3.0 dB | 39/40 | — |

All five misses are K001 records: three at 900 rpm (3.20–3.75 dB against 3.94 dB) and one each in N15_M07_F10 (3.27 against 3.31 dB) and N15_M01_F10 (2.75 against 2.95 dB); KI04 met the bar on 20/20. The fresh spike-free controls themselves missed the bar on 4/20, so after filtering the spike-bearing records miss it at about the rate normal records do. The condition bar is stricter than the fixed 3 dB bar at 900 rpm and looser at low force; it is not uniformly easier. Scored after the fact against the same bars (exploratory, already-seen data), the measurement 2–5 low-pass headrooms meet them on 24/32 (75 %), which would have been inconclusive, so the rule's pass rate sits near the bar rather than safely above it. The fold recovered 68 of 240 low-pass cells. Reproduce with `python scripts/headroom_bar.py` (about 100 s); details in `docs/shockdaq-paderborn.md`.

**Healthy-bearing spike-free level: method failure (v1.14).** All five Table 18 misses are on K001, which raises whether the healthy bearing's own spike-free headroom is lower than KA04's (the untested assumption above). A pre-registered explanatory test (the misses were already known) estimated that level by replacing each detected isolated spike with the mean of its neighbours, repeating until none was found, and taking the raw headroom of the result. The method control passed: 300 ideal single-sample spikes injected into each of the 20 KA04 records were removed exactly. On the real records the method did not work. Despiking changed up to 4.3 % of a record's samples and the despiked headroom stayed at −1.23 to 1.94 dB on the spike-bearing records. K001 reached $B_c$ on 0/20, and KI04 fell below it on 18/20 even though KI04 met the bar 20/20 after the 10 kHz low-pass. The pre-registered verdicts (despiked headroom below the bar on all five misses; low-pass headroom above despiked headroom on 40/40) are therefore formally "held" but carry no evidence about K001. The cause is the spike shape: the spikes arrive as short alternating bursts, and because the detector's threshold is relative to the current peak, a later pass flags the quiet sample inside a burst but not its neighbour, leaving a two-sample plateau that is no longer an isolated spike. The control did not catch this because it used only ideal isolated spikes. Why K001 misses the bar remains open. Reproduce with `python scripts/k001_spike_free.py` (about 3 s); details in `docs/shockdaq-paderborn.md`. **Burst-shaped method gate (v1.15).** Single-sample fakes are now kept only as a negative control: they are too clean to validate a despike method. The gate is `inject_bursts`, which adds the seven real K001 samples above (`K001/N09_M07_F10_K001_6.mat`, samples 142765–142771, scaled to 3× peak, sign alternating burst to burst) to spike-free KA04 records. Neighbour-average despiking passes the single-sample control on all 40 cached KA04 records but fails the burst gate (error above 0.25 dB on 18 of 40, up to 5.7 dB; `artifacts/paderborn/d0-burst-gate-2026-10-30.log`), as it should. This only fixes the test; it says nothing new about why K001 misses the bar.
python scripts/fs2_fold_storage.py               # Section 9.5 Table 28 (v1.27) -> stdout, saved as artifacts/folding-scout/fs2-2026-11-29.log (~12 s, needs CWRU + Paderborn caches)

**Adjacent-pair despike fix and spike-free stretches (v1.16).** Pre-registered in `artifacts/paderborn/prereg-2026-10-31-stretch-headroom.md` before any stretch number was computed. *Why 22 of 40 burst rows read exactly 0 dB:* in those rows every one of the 300 injected bursts was removed, and headroom is a max statistic set by native samples outside the burst windows, so the error is exactly zero. Two conditions make a row read 0 dB: no burst survives, and the burst's low-level samples left by neighbour averaging (about 0.18 × the 3× peak scale) stay below the record's own largest step (1.0–2.9 on KA04). On a smooth test tone the second condition fails and the gate still fails after the fix (locked in `tests/test_stretch_headroom.py`). In the 18 failing rows 1–4 bursts survived: the quiet sample between the burst's two same-sign lobes was flagged in the same pass as both lobes, was "repaired" toward the still-unrepaired lobes, and left a two-sample plateau the single-sample detector never flags again. That was a bug in the despike pass, not physics. Fix: within any run of adjacent flagged samples only the one with the largest deviation from its neighbour mean is replaced per pass. The burst gate now passes on 39/40 KA04 records (worst 0.61 dB on N15_M01_F10 `_9`), and the single-sample control still passes 40/40 (pre-registered ≥ 38/40: held). Re-running the v1.14 test with the fix leaves its verdicts and the despiked range on spike-bearing records (−1.23 to 1.94 dB) unchanged; the most samples changed in one record falls to 3.5 %. So the plateau bug was not why the despiked level was low on real records, and the despiked level still does not separate K001 from KI04. *Spike-free stretches:* the pre-registered measure (fixed 0.1 s / 6400-sample tiles, no detected spike within 32 samples) found **no** spike-free tile on any K001 or KI04 record `_6.._10`. The longest gap between detected spikes is a median of 6429 samples on K001. With 300 injected bursts the control also had no tiles left (S0 FAIL), so S1 and S2 are **UNTESTABLE**. The stretch bar from KA04 `_1.._5` is 4.46 / 5.32 / 4.02 / 2.92 dB. Why K001 misses the bar remains **open**; a shorter stretch would be a new pre-registration, not a rescue of this one. Reproduce with `python scripts/stretch_headroom.py` (about 6 s); log `artifacts/paderborn/stretch-headroom-2026-10-31.log`.

**Guarded short tiles, raw and LP10 (v1.17).** Pre-registered in `artifacts/paderborn/prereg-2026-10-31-k001-gap-headroom.md` (commit ce06b81) before any headroom from this method was computed. *Why v1.16 found no clean tile:* before pre-registering we counted tiles only. At 1024 samples K001 still had 0 clean tiles. On K001 N09 `_6`, 53 tiles were clear of record-level spikes, but the tile's own-peak spike check then rejected all 53. That check can only fire when two opposite steps are each larger than half the tile peak, which means tile headroom is below 6.02 dB. So it removes exactly the low-headroom tiles the bar test is about. This is a method bug, and shortening the stretch alone would not have fixed it. The new test drops the check: tiles of 1024 samples, nothing within 32 samples of a record-level spike, at least 5 tiles, median raw headroom and median LP10 headroom (filter applied to the whole record). Bars come from KA04 `_1.._5`: raw 5.32 / 4.44 / 4.64 / 3.53 dB and LP10 6.74 / 9.26 / 5.72 / 4.59 dB (N15_M07_F10 / N09_M07_F10 / N15_M01_F10 / N15_M07_F04). *Gate G0 FAIL:* adding 300 real-shape bursts moved the KA04 value by up to 0.51 dB (raw) and 0.62 dB (LP10), against a 0.25 dB tolerance. So G1–G4 are **UNTESTABLE**. Exploratory diagnosis: no burst leaked into a guarded tile, and on the same tiles the injected and clean values agree to 0.00 dB. The error comes from the gate comparing the median over all ~250 clean tiles with the median over the ~71 tiles that survive injection. That is a design flaw in the gate, not leakage. *Exploratory numbers (not verdicts):* all 5 misses and all 20 K001 `_6.._10` records are below both bars. K001 median raw headroom is −0.08 dB and median LP10 is 4.32 dB; the five misses read 4.04–4.45 dB LP10. KA04 reads 4.72 / 6.32 dB. But KI04 is also low (raw 0.21 dB, LP10 5.73 dB, 10/20 below the LP10 bar), which is where the pre-registered specificity test G4 would have been called FALSIFIED. The old own-peak rule would reject 100 % of guarded K001 tiles and 98 % of KI04 tiles, against 0.6 % on KA04. So the gaps between large spikes are full of smaller spikes, and guarded tiles do not show the bearing's own spike-free level. **K001 is not explained.** What the data support is that K001 and KI04 both carry sub-threshold spikes everywhere, and K001 sits about 1.4 dB lower than KI04 after LP10. Reproduce with `python scripts/gap_headroom.py` (about 5 s); log `artifacts/paderborn/gap-headroom-2026-10-31.log`.

**Absolute small-spike guard, same-tile control (v1.18).** Pre-registered in `artifacts/paderborn/prereg-2026-10-31c-k001-abs-spike.md` (commit 0a1414d) before any headroom from this method was computed. Two fixes to v1.17. First, the control now compares clean and injected KA04 on the *same* tiles (chosen once from the injected record). Second, small spikes are found with a fixed absolute threshold instead of one tied to the record peak. The spike score is the smaller of two opposite-sign consecutive steps. The threshold T_c is its maximum on spike-free KA04 `_1.._5`: 1.337 / 1.132 / 1.315 / 1.077 (signal units, N15_M07_F10 / N09_M07_F10 / N15_M01_F10 / N15_M07_F04). A tile counts as clean if it has no score above T_c from 32 samples before it to 128 samples after it, and no record-level spike within 32 samples. Bars are the same as in v1.17. *Control:* same-tile A0 PASS (0.00 dB, 20/20). The small-spike sensitivity check A0s **FAILED** on the first run (0 % detected). Cause: the samples of the K001 burst alternate around zero, so the burst's score equals its amplitude rather than twice it, and the pre-registered amplitude of 0.75·T_c could never be detected. A disclosed amendment (commit 4c215d2, written after the K001 tile counts had been seen; it changes only that amplitude, to 1.5·T_c) gives A0s PASS (min 97.3 %). *Verdicts (amended run):* K001 has **0 clean tiles on 20/20 records**. Every K001 tile that is clear of large spikes still contains small spikes above the KA04 maximum, so A1 (own level) and A3 (small spikes explain the misses) are FALSIFIED only because K001 cannot be tested, not on measured values. A2 is **FALSIFIED** on measured values: KI04 is below the LP10 bar on 10/20 records (it is clean on 17 % of tiles; median LP10 5.92 dB). All three pre-registered closure rules fire, so **question (d) is closed: K001's own spike-free level cannot be separated from inverter EMI on this rig.** Exploratory: K001 tiles that carry only small spikes read 4.32 dB LP10, against 5.65 dB on KI04's equivalent tiles and 6.32 dB on clean KA04. Reproduce with `python scripts/abs_spike_headroom.py` (about 4 s); log `artifacts/paderborn/abs-spike-2026-10-31.log` (v1 run: `abs-spike-v1-2026-10-31.log`).

**Table 19.** K001 phase scatter vs current-reference SNR, 80 fresh records K001/KI04 × 4 conditions × measurements 11–20 (pre-registered `artifacts/paderborn/prereg-2026-10-31d-k001-ref-snr.md`, commit 109e9e2; log `artifacts/paderborn/ref-snr-phase-2026-10-31d.log`). Split: reference line < 26.0 dB (fixed from measurements 6–10). Deviation = circular distance from the grand mean of the high-SNR K001 records (−73.4°).

| Check | Rule | Result | Verdict |
|---|---|---|---|
| A0 pipeline (N-scaled null A) | all 80 usable records pass | 80/80 | pass |
| A1 low-SNR K001 deviate more | median d(low) ≥ d(high) + 20°, Mann–Whitney p < 0.05 | 54.9° vs 15.1° (n 4 vs 36), p = 0.037 | HELD |
| A1b R_ref tracks reference SNR (K001) | Spearman ρ ≥ 0.3, p < 0.05 | ρ = 0.80, p = 5e-10 | HELD |
| A2 KI04 tight | R_between ≥ 0.8 | 0.959 (40 records) | HELD |
| A3 K001 tighter without low-SNR | R_between(high) ≥ 0.8 and > all | 0.814 vs 0.763 (low only: 0.387) | HELD |

The pre-registered reading (A0 pass, A1 and A3 held) is met: K001 phase scatter is partly a weak-reference effect. Three limits keep this from being the whole answer. (i) The low bin had exactly the minimum of 4 records, and A1's p = 0.037 is just inside the 0.05 bar. (ii) A3 clears 0.8 by 0.014. (iii) Exploratory: K001 at N15_M01 (low torque) has 9 of 10 records with a strong reference (≥ 27 dB), yet its R_between is 0.490 (mean phases −153° to +26°). So the low-torque condition scatters independently of reference SNR. At N09, K001 agrees almost perfectly (0.999). Reference SNR and operating condition are confounded on this bench (named in the prereg). Reproduce with `python scripts/ref_snr_phase.py` (about 9 s).

**Table 20.** Second healthy bearing K002, 20 records (4 conditions × measurements 1–5; pre-registered `artifacts/paderborn/prereg-2026-10-31d-k002.md`, commit 78fb05d, pin-placement fix 1 commit later with no analysis run; log `artifacts/paderborn/k002-check-2026-10-31d.log`). Archive MD5 matches Zenodo; members SHA-256-pinned. Same probe code and bars as Tables 15 and 18.

| Check | Rule | Result | Verdict |
|---|---|---|---|
| K0 healthy K002 spiky like K001 | ≥ 16/20 spiky | 20/20 (18–601 spikes) | HELD |
| K1 16 kHz switching lock | ≥ 90 % | 18/20 | HELD (at the bar) |
| K2 100 Hz supply gating | ≥ 90 % | 20/20 (N09 5/5) | HELD |
| K3 mechanical lines absent | ≤ 25 % with evidence | 1/20 | HELD |
| K4 LP10 ≥ B_c | ≥ 87.5 %, 0 silent, rule all-correct | 18/20 (3 dB: 20/20); 0 silent; rule correct | HELD |
| K5 spike-free K002 vs bar | needs ≥ 8 spike-free records | 0 spike-free | UNTESTABLE |

Raw headroom on K002 is −0.35 to +0.25 dB on every record, so the fold fails without the pre-filter, as on K001. Both K4 misses are at N09 (LP10 3.06 and 3.34 dB vs B_c 3.94 dB), the same condition where most K001 misses fell (Table 18). Caveats: 18/20 records carry a decoy-band lock, which excludes them from the mechanical count. K3 is therefore weaker than 1/20 suggests. Healthy bearings have no fault line, so "lines lost" has 0 testable records and is not counted as a pass. A second healthy bearing on the same rig and drive is not a second rig. Reproduce with `python scripts/k002_check.py` (about 40 s; needs the `K002.rar` archive, 162 MB).

**Table 21.** Low-torque phase scatter vs the motor fundamental in the reference band, 30 fresh records K002 × {N15_M01_F10, N09_M07_F10} × measurements 6–20 (pre-registered `artifacts/paderborn/prereg-2026-11-02-n15m01-fundamental.md`, commit 116eff5, SHA-256 pins in the same commit; amendment A, commit ec24d6f, written from synthetic tests before any K002 number was computed; log `artifacts/paderborn/fundamental-phase-2026-11-02.log`). Coherent share F = variance of the least-squares fit of the 95–105 Hz band of |i_s| onto cos/sin of the current-vector electrical angle, over the band variance. Residual reference = Hilbert phase of the band minus that fit.

| Check | Rule | Result | Verdict |
|---|---|---|---|
| F0 pipeline (null A, both references; N09 share ≤ 0.05) | all 30 usable records pass | 30/30 pass; median F at N09 4e-7 | PASS |
| Q scatter replicates on K002 (descriptive) | original R_between at N15_M01 < 0.8 | 0.983 | not replicated |
| F1 coherent share at N15_M01 (descriptive after amendment A) | median F ≥ 0.5 | 0.73 (range 0.35–0.88) | HELD (not evidence) |
| F2 residual reference gives one phase at N15_M01 | R_between ≥ 0.8, p < 1e-3, null-B p ≤ 0.01 | 0.943, p 1.6e-6, null-B p 5.0e-4 | HELD |
| F3 residual tighter than original | needs Q replicated | — | UNTESTABLE |
| F4 residual phase = 900 rpm phase | distance ≤ 30° | −33.5° vs −62.4°: 28.9° | HELD (1.1° margin) |
| F5 control: removal harmless at 900 rpm | N09 residual R_between ≥ 0.8, shift ≤ 10° | 0.999, 0.0005° | PASS |

The pre-registered reading after amendment A (F0, F2, F5 pass; F3 untestable; F4 held) is met, but it carries little weight. (i) K002 does not scatter at low torque: with the original reference its 15 N15_M01 records agree at 0.983 (mean phases −76° to −37°), although its reference lines (22.4–28.3 dB) are weaker than K001's (23.9–33.3 dB). The scatter is therefore not a property of the N15_M01 condition, the drive, or reference SNR alone; it is specific to K001's records. (ii) With nothing to repair, F3 is untestable. On K002 the residual reference is slightly worse than the original (0.943 vs 0.983), and it moves the N15_M01 grand mean from 10° to 28.9° away from the 900 rpm phase. That is the direction expected if the fit removes part of the true supply line. (iii) Amendment A: the frequency of cos/sin θ_el (about 99.97 Hz) and a 100 Hz supply line differ by about 0.12 cycle over a 4 s record, so the fit absorbs most of a pure supply line (synthetic share about 0.84). F is therefore not evidence that a rotor-locked component exists. Exploratory, already-used K001 measurements 11–20 with the same code: median F 0.90; the residual lifts N15_M01 R_between from 0.490 to 0.987 at −50.3° (900 rpm: −62.8°). This is consistent with the hypothesis on K001, but it was seen before the test and cannot be confirmed: all 20 K001 measurements per condition have been used. Reproduce with `python scripts/fundamental_phase.py` (about 11 s; needs the K002 archive).


**Table 22.** Third healthy bearing (K003) N15_M01 phase scatter check, 20 fresh records K003 × {N15_M01_F10, N09_M07_F10} × measurements 1–10 (pre-registered `artifacts/paderborn/prereg-2026-11-06-k003-phase.md`, commit c9a3393, SHA-256 pins in the same commit; log `artifacts/paderborn/k003-phase-2026-11-06.log`). Same original 100 Hz |i_s| ripple reference as Table 17 / confirmatory phase; no fundamental residual split.

| Check | Rule | Result | Verdict |
|---|---|---|---|
| Usable N15_M01 / N09 | ≥ 8 each | 10 / 10 (all spiky; ref 21.7–29.9 dB) | testable |
| Q3 N15_M01 scatters on K003 | SCATTERS if R_between < 0.8; LOCKS if ≥ 0.8 and p < 1e-3 | R_between 0.989, p 5.6e-5; mean phases −65° to −36° | LOCKS |
| C3n N09 control locks | R_between ≥ 0.8 and p < 1e-3 | 0.9998, p 4.6e-5; grand mean −63.8° | PASS |

Reading (pre-registered): Q3 LOCKS and C3n PASS supports that the K001 N15_M01 scatter (R_between 0.490) is K001-record-specific, not a property of healthy bearings or of the low-torque condition. Context (already published): K002 locked at 0.983 under the same condition (Table 21). Three healthy bearings on one rig and drive are still one drive. The cause of the K001 scatter is not identified. K004 was not run. Reproduce with `python scripts/k003_phase.py` (about 4 s; needs the K003 archive).

**Superseded (v1.22):** the K001-specific reading above did not survive Table 23.

**Table 23.** Remaining healthy bearings (K004, K005, K006) N15_M01 phase scatter check, 60 fresh records {K004, K005, K006} × {N15_M01_F10, N09_M07_F10} × measurements 1–10 (pre-registered `artifacts/paderborn/prereg-2026-11-08-healthy-set-phase.md`, commit 8bf036e, SHA-256 pins in the same commit; log `artifacts/paderborn/healthy-set-phase-2026-11-08.log`; metrics `artifacts/paderborn/healthy-set-phase-metrics.json`). Same pipeline and per-bearing rules as Table 22, seed 20261108. Set rule: the hypothesis that only K001 scatters is FALSIFIED if any bearing with a passing control scatters.

| Bearing | Usable N15_M01 / N09 | N15_M01 R_between (p) | N15_M01 grand mean | N09 R_between (p) | Q3 | C3n |
|---|---|---|---|---|---|---|
| K004 | 10 / 10 | 0.649 (1.5e-2) | −108.3° | 0.9975 (4.8e-5) | SCATTERS | PASS |
| K005 | 10 / 10 | 0.910 (2.6e-4) | −54.3° | 0.980 (6.8e-5) | LOCKS | PASS |
| K006 | 10 / 10 | 0.163 (0.77) | −18.2° | 0.9979 (4.7e-5) | SCATTERS | PASS |

Set verdict (pre-registered): 3 valid bearings, 2 scatter → **FALSIFIED**. Every record was spiky and every reference line was valid; N15_M01 reference lines were 29.8–36.9 dB (K004), 20.0–30.5 dB (K005) and 30.2–38.5 dB (K006), so the two scattering bearings are not the weak-reference cases. Within a scattering bearing, individual records still lock to their own reference (per-record R 0.65–0.85 on K006); it is the record-to-record phase that moves. The 900 rpm phase agrees across these three bearings (grand means −62.0° to −64.6°) and with K003 (−63.8°, Table 22).

Reading: across the full healthy set of this dataset, low-torque (N15_M01) phase scatter occurs on three of six bearings (K001 0.490, K004 0.649, K006 0.163) and not on the other three (K002 0.983, K003 0.989, K005 0.910). It is not a K001 peculiarity. What separates the two groups is not identified; reference SNR does not (K006, which scatters most, has the strongest references in this run). One rig and one drive. Reproduce with `python scripts/healthy_set_phase.py` (about 10 s; needs the K004, K005 and K006 archives).

**Table 24.** What separates N15_M01 phase-scatter bearings from lock bearings (pre-registered, **exploratory**; `artifacts/paderborn/prereg-2026-11-10-scatter-covariates.md`, commit 3d15fee, before any covariate number; log `artifacts/paderborn/scatter-covariates-2026-11-10.log`; metrics `artifacts/paderborn/scatter-covariates-metrics.json`). Labels from Tables 19–23 (scatter K001/K004/K006, lock K002/K003/K005). Each covariate is computed on exactly the records that set each label (K001 measurements 11–20, K002 6–20, K003–K006 1–10; 65 records, already SHA-256 pinned, no new data), and the bearing value is the median over those records. Rule: SEPARATES if one group's three medians are all below the other's (no overlap), else OVERLAPS. Exact two-sided permutation over all 20 labellings of 3 vs 3; with no pre-stated direction the smallest possible p is 0.10, so no covariate can be confirmed here, with or without a Bonferroni correction (k = 4, bar 0.0125).

| Covariate (pre-registered) | Scatter medians K001 / K004 / K006 | Lock medians K002 / K003 / K005 | Verdict | Perm. p |
|---|---|---|---|---|
| C1 speed CV (std/mean, 4 kHz) | 1.59e-4 / 1.68e-4 / 1.09e-4 | 7.78e-4 / 1.68e-4 / 1.35e-4 | OVERLAPS | 0.40 |
| C2 torque channel mean (Nm) | 0.620 / 0.637 / 0.600 | 0.651 / 0.617 / 0.632 | OVERLAPS | 0.70 |
| C3 median spike amplitude (raw units) | 2.76 / 0.95 / 2.73 | 2.19 / 2.69 / 0.92 | OVERLAPS | 0.40 |
| C4 bearing-module temperature (°C) | 45.2 / 49.2 / 43.3 | 47.6 / 44.1 / 44.5 | OVERLAPS | 1.00 |
| P+ control: R_between | 0.490 / 0.649 / 0.163 | 0.983 / 0.989 / 0.910 | SEPARATES (PASS) | 0.10 |
| P− control: R_between, shuffled labels (seed 20261110) | — | — | OVERLAPS (PASS) | 1.00 |
| *Non-blind:* 100 Hz ripple depth | 0.0127 / 0.0137 / 0.0153 | 0.0061 / 0.0067 / 0.0057 | separates (not a verdict) | 0.10 |
| *Non-blind:* spikes per record (trimmed) | 278.5 / 168 / 308 | 114 / 296.5 / 155 | overlaps | 0.40 |
| *Context R0:* run-in hours (Lessmeier 2016, Table 7; K001 ">50" taken as 50) | 50 / 5 / 16 | 19 / 1 / 10 | overlaps | 0.70 |

Reading: none of the four pre-registered covariates separates scatter from lock bearings, and the controls show the test can give both answers. The torque channel reads about 0.6 Nm at the nominal 0.1 Nm setting on every bearing; this was not investigated (offset or scaling of that channel is possible) and is used only as a relative covariate. Ripple depth and spike count were in earlier logs and were seen before this test, so they are reported, not judged. Ripple depth separates at bearing level (the scatter bearings' median relative 100 Hz ripple on |i_s| is 1.9–2.7 times the lock bearings') but record-level ranges overlap (K001 0.0064–0.0163, K005 0.0034–0.0090), and with three bearings per group a chance separation has probability 0.10 for any one quantity. To test it: compute ripple depth on held-out N15_M01 records (K001 1–10, K002 1–5, K003–K006 11–20) and require the same direction, and, for a bearing-level claim, predict the label of a new bearing from its ripple depth before computing its phase. Neither was run. Reproduce with `python scripts/scatter_covariates.py` (about 5 s; needs the K001–K006 archives).

**Table 25.** 100 Hz current ripple depth on held-out N15_M01 records (pre-registered, **exploratory**, direction stated in advance: scatter > lock; `artifacts/paderborn/prereg-2026-11-11-ripple-heldout.md`, commit b93e12f, with 40 new SHA-256 pins for K003–K006 measurements 11–20, before any held-out number; code commit ff19a99; log `artifacts/paderborn/ripple-heldout-2026-11-11.log`; metrics `artifacts/paderborn/ripple-heldout-metrics.json`). Held-out records: K001 1–10, K002 1–5, K003–K006 11–20 (55 records), none used for the labels or Table 24. Depth is the median Hilbert envelope of the 95–105 Hz band of the current-vector magnitude over its mean, the same function as Table 24; bearing value is the median over its held-out records. K001's held-out depths 2–10 had already been printed in earlier logs, so K001 is not blind; H1b repeats the test without it.

| Bearing | Label | Training median (Table 24) | Held-out median | Records |
|---|---|---|---|---|
| K001 (not blind) | scatter | 0.0127 | 0.0118 | 10 |
| K004 | scatter | 0.0137 | 0.0110 | 10 |
| K006 | scatter | 0.0153 | 0.0188 | 10 |
| K002 | lock | 0.0061 | 0.0067 | 5 |
| K003 | lock | 0.0067 | 0.0062 | 10 |
| K005 | lock | 0.0057 | 0.0074 | 10 |

| Test (pre-registered) | Result | One-sided perm. p |
|---|---|---|
| P+ control: training medians recomputed match Table 24 (rel. tol. 1e-9) | PASS | — |
| P− control: held-out medians, shuffled labels (seed 20261110) | OVERLAPS (PASS) | — |
| H1: all three scatter medians above all three lock medians | **HELD** | 0.05 (floor) |
| H1b: same, five blind bearings only | **HELD** | 0.10 (floor) |
| H2: fixed threshold 0.0097 classifies each bearing median | **HELD** (6/6) | — |
| Descriptive: per-record classification at 0.0097 | 47/55; record ranges overlap | — |

Reading: the ripple-depth difference seen in Table 24 is stable on fresh records from the same six bearings. That rules out the reading that the Table 24 separation came from which records happened to set the labels. It does not identify a mechanism: ripple depth and phase scatter could share a cause (for example, the bearing's drag changing the operating point) rather than one causing the other. With six bearings the smallest possible p is 0.05, so this is a lead that survived one test, not a confirmed predictor. Confirming it needs a new healthy bearing whose label is predicted from its ripple depth before its spike phase is computed. Reproduce with `python scripts/ripple_heldout.py` (about 8 s, needs the K001–K006 cache).

**Table 26.** New-bearing prediction from ripple depth (pre-registered, **exploratory**; `artifacts/paderborn/prereg-2026-11-16-new-bearing.md`, commit 088eae6, with 60 new SHA-256 pins; stage 1 depths and predictions committed in 5676883 before stage 2 computed any spike or phase number; logs `artifacts/paderborn/new-bearing-depth-2026-11-16.log` and `new-bearing-phase-2026-11-16.log`; metrics `new-bearing-depth-metrics.json` and `new-bearing-phase-metrics.json`). Bearings: KA01 (outer ring, EDM trench), KA05 (outer ring, electric engraver), KI01 (inner ring, EDM trench), all artificial damage level 1 [19]; never used earlier in this work. Records: N15_M01_F10 and N09_M07_F10, measurements 1–10. Prediction: bearing median of the Table 25 ripple depth over the ten N15_M01 records; SCATTER if above T = 0.0097, else LOCK. Phase label: Table 22–23 pipeline and rules unchanged (spiky ≥ 10 spikes, reference ≥ 10 dB, ≥ 8 usable records per condition; LOCK if N15_M01 R_between ≥ 0.8 with p < 1e-3, SCATTER if R_between < 0.8; 900 rpm control C3n must pass). Verdict: UNTESTABLE with fewer than 2 labelled bearings, FALSIFIED if any labelled bearing contradicts its prediction, else HELD. Damage is a named confound.

| Bearing | N15_M01 depth median (range) | Predicted | Spiky N15_M01 / N09 records | N15_M01 R_between (p) | N09 R_between | Phase label | Match |
|---|---|---|---|---|---|---|---|
| KA01 | 0.00725 (0.00467–0.00789) | lock | 0 / 10 | — | — | none (gate) | — |
| KA05 | 0.00714 (0.00577–0.00914) | lock | 10 / 10 | 0.976 (7.3e-5) | 0.998 | lock | yes |
| KI01 | 0.00606 (0.00525–0.00760) | lock | 0 / 10 | — | — | none (gate) | — |

| Test (pre-registered) | Result |
|---|---|
| P+a: K001 measurements 11–20 depth median recomputed vs Table 24 (rel. tol. 1e-9) | PASS (0.0127149) |
| P+b: K001 measurements 11–20 R_between recomputed vs Table 19, N15_M01 / N09; K001 reads SCATTER | PASS (0.490 / 0.9992) |
| P−: KA05 N15_M01 R_between under random circular spike shifts, 99th percentile < 0.8 | PASS (0.651) |
| Verdict N: 1 labelled bearing (KA05, match) | **UNTESTABLE** |

Reading: the pre-registered test did not reach a verdict. On the one bearing that could be labelled, the threshold predicted the label correctly, but a single match is weak evidence: a coin-flip predictor would match with probability 0.5, and every new bearing was predicted to lock, so the threshold was never asked to identify a scatter bearing. The gate failure is itself an observation: on KA01 and KI01 the electrical spikes appear at 900 rpm (all ten records spiky) but not at 1500 rpm and 0.1 Nm, unlike the six healthy bearings, where every N15_M01 record used for a label was spiky (Tables 19–23). Why is not established (the damage, the bearing's drag, or the measurement session are possible). KA05's low-torque phase also locks near the healthy lock bearings' 900 rpm phase (grand mean −49.0° at N15_M01, −65.3° at 900 rpm). Taking a phase label from a bearing without spikes needs a different reference measurement, which this study does not have; a further prediction test needs bearings that are spiky at N15_M01, preferably including one predicted to scatter. Reproduce with `python scripts/new_bearing.py depth` then `python scripts/new_bearing.py phase` (stage 2 runs only when the stage 1 metrics file is committed and unchanged; about 3 s and 8 s; needs the K001, KA01, KA05 and KI01 archives).

**Table 27.** Second new-bearing prediction from ripple depth, with a spike-count eligibility screen (pre-registered, **exploratory**; `artifacts/paderborn/prereg-2026-11-23-spiky-new-bearing.md`, commit 515040f, with the archive MD5 values of all 20 candidate bearings; screen committed in d85998d with 100 new SHA-256 pins; stage 1 depths and predictions committed in 9d804e7 before stage 2 computed any reference or phase number; logs `artifacts/paderborn/spiky-screen-2026-11-23.log`, `new-bearing-2-depth-2026-11-23.log`, `new-bearing-2-phase-2026-11-23.log`; metrics `spiky-screen-metrics.json`, `new-bearing-2-depth-metrics.json`, `new-bearing-2-phase-metrics.json`). Candidate pool: the 20 bearings of the dataset never used in this work, screened in a fixed order (artificial damage first, then real damage). Screen: vibration channel only; a record is spiky with ≥ 10 single-sample spikes after the 0.1 s edge trim (the stage-2 usable count); a bearing is eligible with ≥ 8 of 10 spiky records at both N15_M01_F10 and N09_M07_F10; the screen stops at four eligible bearings. Screened: KA03 (3 of 10 N15_M01 records spiky; not eligible), KA06, KA07, KA09, KI03 (eligible). Prediction, phase label and verdict rules as Table 26, RNG seed 20261123; added control S0 checks that the stage-2 spike counts equal the screen counts.

| Bearing | N15_M01 depth median (range) | Predicted | Usable N15_M01 / N09 records | N15_M01 R_between (p) | N09 R_between | Phase label | Match |
|---|---|---|---|---|---|---|---|
| KA06 | 0.00543 (0.00229–0.00983) | lock | 10 / 10 | 0.795 (1.8e-3) | 0.998 | scatter | no |
| KA07 | 0.00931 (0.00464–0.01380) | lock (within 10 % of T) | 10 / 10 | 0.688 (8.8e-3) | 0.999 | scatter | no |
| KA09 | 0.00733 (0.00445–0.00989) | lock | 10 / 10 | 0.940 (1.5e-4) | 0.999 | lock | yes |
| KI03 | 0.00571 (0.00456–0.00677) | lock | 9 / 10 | 0.760 (5.5e-3) | 0.931 | scatter | no |

| Test (pre-registered) | Result |
|---|---|
| P+a: K001 measurements 11–20 depth median recomputed vs Table 24 (rel. tol. 1e-9) | PASS (0.0127149) |
| P+b: K001 measurements 11–20 R_between recomputed vs Table 19, N15_M01 / N09; K001 reads SCATTER | PASS (0.490 / 0.9992) |
| P−: N15_M01 R_between under random circular spike shifts, 99th percentile < 0.8, per labelled bearing | PASS (0.625–0.687) |
| S0: stage-2 spike counts equal screen counts | PASS |
| Verdict N: 4 labelled bearings, 1 match | **FALSIFIED** |

Reading: the threshold failed its first test with enough labelled bearings to reach a verdict. Every bearing was again predicted to lock, and three of the four scatter at low torque. The result does not hinge on the 0.8 boundary: KA06 (0.795) sits just below it, but KA07 (0.688) and KI03 (0.760) would still contradict the prediction if KA06 were counted as locked. It also does not hinge on the value of T: two of the scatter bearings (KA06 0.0054, KI03 0.0057) have lower median ripple depth than the lock bearing (KA09 0.0073), so on these bearings scatter does not go with larger ripple depth at all. The claim that ripple depth predicts the low-torque phase label is therefore withdrawn for damaged bearings on this rig. The Table 25 separation on the six healthy bearings stands as an observation on those bearings; it was set and checked on them only, and no new healthy bearing exists in this dataset to test it. All four bearings are artificially damaged, so damage remains a confound: a damaged bearing may change the relation, or the healthy-bearing separation may have been coincidental among six bearings (smallest attainable p 0.05). The screen selected on spike count only, but spikiness may itself depend on the damage. Low-torque scatter is now seen on 3 of the 6 healthy bearings and on 3 of the 5 damaged bearings labelled in Tables 26–27; its cause remains unidentified. Reproduce with `python scripts/new_bearing.py screen --run 2026-11-23`, then `depth --run 2026-11-23` and `phase --run 2026-11-23` (each stage refuses to run unless the previous stage's metrics file is committed and unchanged; about 6 min including downloads, then 14 s and 50 s; needs the K001, KA03, KA06, KA07, KA09 and KI03 archives).



---

## 7. Front-end calibration

### 7.1 Procedure

A known sinusoid at $f_c$ = 159.2 Hz ($\omega$ = 1000 rad/s, the usual accelerometer calibration reference frequency) and amplitude $4\lambda$ is injected electrically at the digitizer input for 1 s, with the accelerometer out of the loop. The amplitude, phase and DC level are treated as unknown. The folded record is unwrapped with the nominal step $2\lambda$, and the wrap count $M[n] = \operatorname{round}\big((\hat{x}[n]-y[n])/2\lambda\big)$ is formed. Under a fold-step gain error the nominal unwrap equals $x[n] - 2\lambda g M[n]$ exactly. A single linear least-squares fit,

$$
\hat{x}[n] \;\approx\; a\sin(\omega t_n) + b\cos(\omega t_n) + c \;-\; 2\lambda\,\hat{g}\, M[n] \;+\; \sum_{k=1}^{3} \alpha_k \sin\!\big(k\pi\, y[n]/\lambda\big),
$$

over samples not at the rail, gives the gain estimate $\hat{g}$ and the INL harmonics $\alpha_k$. In operation, the INL correction $y \leftarrow y - \sum_k \alpha_k \sin(k\pi y/\lambda)$ is applied first. Wraps are still detected with the nominal rule but undone with the calibrated step $2\lambda(1+\hat{g})$. The INL terms are required. Without them, a 5 % INL bow is absorbed into $\hat{g}$ as an apparent gain error of about +4.7 %.

### 7.2 Estimator accuracy

**Table 8.** Worst-case $\lvert \hat{g} - g \rvert$ over $g \in \{\pm 0.1, \pm 1, \pm 5\}$ %, ideal/16-bit/12-bit quantization, 3 seeds. Target ≤ $10^{-3}$.

| Calibration-tone SNR | Worst $\lvert \hat{g} - g \rvert$ | Meets target |
|---|---|---|
| noiseless | 3.1 × 10⁻⁶ | yes |
| 80 dB | 1.3 × 10⁻⁵ | yes |
| 60 dB | 3.2 × 10⁻⁴ | yes |
| 40 dB | 2.8 × 10⁻² | no |
| 20 dB | 1.0 | no (unwrap fails) |

At 60 dB injection SNR, the per-configuration estimates in Table 9 are within $2.3\times10^{-4}$ of the true gain, and the INL estimates are within $2\times10^{-4}\lambda$ of the true bow.

### 7.3 Effect on the burst grid

**Table 9.** Burst grid (280 cells per row) before and after calibration at 60 dB injection SNR, counted over overloaded cells. Of the 275 overloaded ideal-front-end cells, 109 are within the slew limit, so 109 is the maximum possible "accurate" count (before v1.5 this was given as 114 by including the 5 in-range cells). "Invisible" counts recovered cells more than 1 % off with no slip, no edge, **and no rail sample**, i.e. errors the capture gives no indication of.

| Configuration | $g$ / $\hat{g}$ | Overloaded | Accurate, before → after | Unflagged > 1 %, before → after | Invisible, before → after |
|---|---|---|---|---|---|
| ideal | 0 / −0.00008 | 275 | 109 → 109 | 0 → 0 | 0 → 0 |
| gain −5 % | −0.0500 / −0.05023 | 275 | 0 → 84 | 95 → 20 | 75 → 0 |
| gain −1 % | −0.0100 / −0.01016 | 275 | 16 → **109** | 86 → 0 | 68 → 0 |
| gain +0.1 % | +0.0010 / +0.00091 | 275 | 109 → 109 | 0 → 0 | 0 → 0 |
| gain +1 % | +0.0100 / +0.00988 | 275 | 22 → 58 | 80 → 47 | 5 → 0 |
| gain +5 % | +0.0500 / +0.04980 | 275 | 2 → 0 | 100 → 102 | 0 → 0 |
| INL 1 % | 0 / −0.00008 | 275 | 106 → **109** | 0 → 0 | 0 → 0 |
| INL 2 % | 0 / −0.00007 | 275 | 40 → **109** | 59 → 0 | 59 → 0 |
| INL 5 % | 0 / +0.00003 | 275 | 15 → **109** | 79 → 0 | 79 → 0 |
| combined, mild | +0.0010 / +0.00090 | 275 | 108 → **109** | 0 → 0 | 0 → 0 |
| combined, severe | +0.0050 / +0.00488 | 276 | 40 → 35 | 61 → 67 | 2 → 0 |

Across all rows, invisible errors on overloaded cells fall from 288 to 0 (304 → 0 if the 16 in-range cells are included). After calibration, there are still no silent unwrap failures and no slip false alarms in any row.

### 7.4 Interpretation and design rule

Calibration fully corrects negative gain errors (fold step short) and INL. It cannot correct samples that a front-end error pushed past the converter rail, because their values are clipped. With a long fold step ($g > 0$), the first sample after every wrap lands outside the range, so a +5 % step stays inaccurate after calibration. The same holds for threshold and offset errors, which this calibration does not model (the severe combined row). Those residual errors are not silent. Every such capture contains rail-clipped samples and is reported as `BOUNDED_ACCURACY` (Section 3.6). The rail check is conservative, however: in the mild combined configuration it fires on 99 of the 108 recovered overloaded cells, all of which are accurate.

**Design rule.** Trim the fold step slightly short ($g \le 0$) and calibrate it. Never trim it long. Keep the wrap threshold and the converter offset within about 0.5–1 % of $\lambda$. Reject any calibration whose fit residual exceeds 0.5 % of $\lambda$.

**Acceptance gate (v1.7).** The fit residual RMS of Section 7.1 tracks the injection noise directly. Over the 25 front-end configurations of Section 3.7, at 48 and 12 kHz with three noise seeds each, it was about 0.28 % of $\lambda$ at 60 dB injection SNR (worst $\lvert\hat{g}-g\rvert$ = 5.8 × 10⁻⁴, within the 10⁻³ target) and about 0.89 % at 50 dB (worst 3.9 × 10⁻³, outside it). A calibration is therefore accepted only if its residual RMS is at most 0.5 % of $\lambda$ (`calibrate.CAL_MAX_RESID_FRAC`, `FrontEndCal.accepted`); a rejected calibration is not applied and the channel is recovered and reported as uncalibrated. The gate matters because a wrong calibration is applied to every capture of that channel: on the measured records an ungated 40 dB calibration more than tripled the invisible errors, and an ungated 20 dB calibration caused silent slips (Table 13). The threshold was set with white injection noise only.

### 7.5 Alternatives evaluated and rejected

* Estimating $g$ blindly from the impact burst itself gave a bias of about 4 %, because the signal changes too much between samples to separate gain from waveform. *(Unverified: the code for this rejected alternative is not in the repository, so the figure cannot be reproduced.)*
* Interpolating across rail-clipped samples made fast bursts worse and was not adopted. *(Unverified: code not retained.)*

---

## 8. Limitations

1. **Evidence is synthetic or software-folded.** Sections 6.1–6.5 and 7 use synthetic signals. Section 6.6 uses measured accelerometer records, but those records were acquired within range and the overload is applied in software. No measured audio has been processed. The non-ideal front-end model and the one-tone calibration were applied to the measured records only in software, with the same error model on both sides (Tables 12–13).
2. **No hardware folding front end was built or tested in this work.** The fold is applied in software to simulated sample values. Hardware modulo ADCs have been demonstrated by others [8], [9], [6]. Their analog non-idealities, such as reset transients, comparator metastability, finite reset time, and anti-alias filter interaction, are represented here only by the simplified model of Section 3.7.
3. **Folding at the digitizer cannot repair clipping inside the sensor.** If an IEPE accelerometer's internal amplifier saturates (out-of-range input or resonance excitation, [1], [2]), the signal is already clipped before it reaches the DAQ. A folding digitizer will record the clipped waveform faithfully. Only a fold inside the sensor's own amplifier (Section 9.1) could address that case.
4. **$\lambda = 5$ V is an assumption.** It approximates the ±5 V swing typical of ICP accelerometers [1]. It is not the specification of any particular sensor, signal conditioner or DAQ. Many DAQ inputs accept ±10 V [4], [5].
5. **High-end DAQs already reduce digitizer-side clipping.** Single-range wide-dynamic-range inputs, for example HBK Dyn-X with a 10 V peak range and a noise floor below −160 dB in narrowband analysis [5], largely remove the need for range selection on laboratory systems. The case for folding is strongest where such inputs are too costly, too power-hungry, or not available (Section 9).
6. **Slew-rate limit.** First-order unwrapping needs $\max\lvert\Delta x\rvert < \lambda$. Sharp high-frequency ringing, impulsive glitches, and signals near the sensor's resonance can violate this. Outside the limit, fold reconstruction is worse than clipping, and the fallback must be the clipped value. On the measured bearing records of Section 6.6, the limit permits no recoverable overload at 12 kHz and 7.5–9.8 dB of extra range at 48 kHz. On the Paderborn records (Section 6.6, v1.8), single-sample spikes set the largest step at about the peak and removed the headroom on 3 of 12 records at 64 kHz. These spikes were traced to the rig's electrical environment (v1.9, confirmed on held-out records in v1.10): a causal 10 kHz low-pass ahead of the fold restored 3.1–6.3 dB on the 8 affected records of measurement 1 but reached 3 dB on only 27 of 32 held-out records (2.13–6.58 dB), so the anti-alias stage of a folding front end is part of the recovery condition, not an independent design choice.
7. **Diagnostic blind spot.** Isolated single-sample excursions larger than $\lambda$ that return to baseline are not detected by the slip or edge checks (Section 4.6). The zero-silent-failure result applies to the ringing-transient class in the failure map.
8. **AC-coupling prior.** Blind level recovery assumes a near-zero mean, or a quiet baseline, within $\lambda$ of zero. DC-coupled measurements with offsets comparable to $\lambda$ need a different level reference.
9. **Limited signal set.** The audio set has four signals and the vibration set has four cases plus one burst family. There are no listening tests, no perceptual metrics, and no standard vibration metrics (e.g. shock response spectra or ISO severity measures).
10. **Calibration scope.** The one-tone calibration models fold-step gain and INL. It does not model threshold error, temperature drift, or frequency-dependent effects. It requires an injection SNR of 60 dB or better. An inaccurate calibration is worse than none (Table 13), so the fit-residual gate of Section 7.4 must be enforced; the 0.5 %-of-λ threshold was set from white injection noise, and a real injection path with hum or drift may need a different threshold.
11. **Statistical depth.** The failure map uses five noise seeds. The quantization sweep and the audio demo use one.
12. **Spike-origin and pre-filter scope.** The spike-origin result (Section 6.6, v1.9) rests on two bearings of one rig; it was confirmed on four further measurements per operating condition (v1.10). It identifies the spikes as electrical by timing, not the coupling mechanism; the 100 Hz gating, exploratory in v1.9, held on the held-out records. The phase of the spikes within the 100 Hz cycle was exploratory in v1.11 (its pipeline control was mis-specified for small spike counts) and was confirmed on 40 fresh records in v1.12, but only within one rig and drive, and the reference is the current-magnitude ripple, not the unrecorded DC-link voltage, so the coupling mechanism is still not identified. The 10 kHz low-pass rule held against a per-condition spike-free bar in v1.13 only at exactly its pass threshold (35/40), with all misses on the healthy bearing, so it is a rig-specific guide, not a guarantee. Why the healthy bearing misses is not explained: an attempt to measure its own spike-free level by neighbour-average despiking failed on the real burst-shaped spikes (v1.14). The pre-fold filter was modelled in software on a recording that had already passed the rig's 30 kHz charge-amplifier filter and a 64 kHz digitiser, so it cannot show content above 32 kHz that a real filter ahead of a modulo converter would see. Fault-content preservation was checked only by envelope-spectrum lines at the bearing defect frequency, not by every diagnostic feature a user might rely on (for example, kurtosis falls with filtering, and on these records part of the raw kurtosis is the spikes themselves). v1.19: a second healthy bearing (K002) shows the same electrical spikes, so three of four bearings on this rig are spiky; all on one drive. The K001 phase scatter is only partly explained by reference SNR (Table 19); low-torque operation scatters independently. v1.20: K002 does not scatter at low torque (Table 21), so the K001 low-torque scatter is record- or bearing-specific. A rotor-locked component in the current reference fits K001 (exploratory) but could not be confirmed on fresh data. The phase reference cannot separate the motor fundamental from the supply line at 1500 rpm. v1.21: a third healthy bearing (K003) also locks at N15_M01 (R_between 0.989, Table 22), so among three healthy bearings on this rig only K001 scatters; the cause remains unidentified. v1.22: the remaining three healthy bearings were tested (Table 23); K004 and K006 scatter and K005 locks, so three of six healthy bearings scatter at low torque and the K001-specific reading of v1.20–v1.21 is withdrawn. The cause remains unidentified. v1.23: a pre-registered exploratory search over four covariates (speed stability, torque-channel mean, spike amplitude, bearing-module temperature) found none that separates the scatter from the lock bearings (Table 24); the relative 100 Hz current ripple depth, not blind, separates at bearing level only and is untested on held-out records. v1.24: on 55 held-out records the ripple depth again separates scatter from lock bearings at bearing level (Table 25; one-sided p 0.05, the floor for six bearings; 47/55 per record), so it is stable within these bearings but unconfirmed as a predictor on new bearings and not a mechanism. v1.25: a pre-registered prediction test on three new, artificially damaged bearings (Table 26) predicted lock for all three; it could be checked only on KA05, which locks as predicted, because KA01 and KI01 have no spiky records at N15_M01. The verdict is UNTESTABLE; the threshold has not been tested on a bearing predicted to scatter, and damaged bearings may not behave like healthy ones. v1.26: a second pre-registered test on four new, artificially damaged bearings selected by a spike-count screen (Table 27) is FALSIFIED: all four were predicted to lock, and three of them (KA06, KA07, KI03) scatter. On these bearings scatter does not go with larger ripple depth, so ripple depth is not a predictor of the low-torque phase label on damaged bearings of this rig; whether the healthy-bearing separation of Tables 24–25 generalises cannot be tested here (no further healthy bearing). The cause of the low-torque scatter is unidentified.

---

## 9. Applications and integration guidance

### 9.1 Sensor-integrated fold

Saturation inside the sensor (Limitation 3) is the one failure mode a digitizer-side fold cannot address. A modulo stage, or a reset-counting integrator, inside an IEPE or charge amplifier would keep the sensor's output within its ±5 V swing during shocks above range. The sensor could also report wrap events. A sensor-side implementation could use the explicit reset-bit approach of [9] rather than blind unwrapping, which raises the per-sample limit from $\lambda$ to $2\lambda$. This is a hardware research direction and has not been evaluated here.

### 9.2 Low-cost condition-monitoring nodes

Wireless or embedded condition-monitoring nodes typically pair one sensor channel with a single fixed-range ADC and a microcontroller. They have neither a second conversion path nor an operator to set ranges. Machine run-up, coast-down and impacts are the events most likely to exceed a range chosen for steady-state vibration. Unwrapping costs one subtraction, one rounding and one accumulation per sample. The blind checks need two windowed means and a running maximum. Both fit in the firmware budget of such nodes. The slew limit must be checked against the expected spectrum. A node sampling at 25.6 kHz with $\lambda$ = 5 V has a slew limit of 128,000 V/s. The measured bearing records of Section 6.6 show that this check is decisive: their impacts were recoverable at 48 kHz but not at 12 kHz. Nodes sampling between 10 and 25.6 kHz should not assume fold recovery on impact-rich signals; they still gain the status word, which reports the overload instead of passing a silently clipped record.

### 9.3 DAQ front-end firmware

On a conventional DAQ, a fold stage between the sample-and-hold and the quantizer (or an equivalent digital wrap in a converter with headroom bits) can replace "overload → discard" with the four-level status of Section 3.6. Recommended integration:

1. **State the specification as a slew rate.** Publish $\lambda f_s$, and derate it for front-end noise (several $\sigma$) and for fold-step, threshold, offset and INL tolerances (Section 4.5).
2. **Filter ahead of the fold.** The anti-alias filter limits slew. Choosing its corner with the slew specification in mind reduces the impulsive cases of Section 4.6.
3. **Trim and calibrate the fold step.** Trim short, never long. Run the one-tone calibration (Section 7) at production and service, at ≥ 60 dB injection SNR. Store $\hat{g}$ and $\alpha_k$ per channel.
4. **Export the status word with the data.** Report `UNRECOVERABLE` / `BOUNDED_ACCURACY` / `RECOVERED` / `IN_RANGE` per capture, or per block in streaming mode. Include the rail-sample count. On `UNRECOVERABLE`, fall back to the clipped value and keep the existing overload flag, consistent with current vendor guidance [3].
5. **Keep the folded raw data.** The unwrap is deterministic. Storing the folded samples lets a more capable offline reconstruction, such as higher-order methods [7], [8], be applied later to captures that failed the first-order check.

### 9.4 Audio recorders

Field recorders, camera audio and phone recording paths face the same unattended-gain problem. Speech and music at 48 kHz satisfied the slew condition in the tests above at peaks up to 7.8 λ. Single-sample clicks did not. A recorder implementation would need the same status reporting, plus a fallback to conventional declipping [13] for blocks flagged unrecoverable. For audio, this work offers no evidence beyond the synthetic results of Section 6.1. The hardware-validated audio results of [6] are the relevant reference for feasibility.

### 9.5 Lossless storage cost of folded samples

Recommendation 5 of Section 9.3 raises the question of what it costs to store the folded stream. A pre-registered test (FS-2; `artifacts/folding-scout/prereg-2026-11-29-fs2.md`, commit de1aacb) measured it on the 25 pinned measured records of Section 6.6 (13 CWRU; 12 Paderborn, K001/KA04/KI04 × 4 conditions; first 120 000 samples of each) at the six fold ratios of the measured-record sweeps ($\lambda/\text{peak}$ = 0.8, 0.6, 0.5, 0.4, 0.33, 0.25), 150 cells in total. The fold is an ideal integer fold of a 16-bit word on $[-\lambda, \lambda)$: step $q = \lambda/2^{15}$, $L = 2^{15}$ codes, folded codes $f = ((k + L) \bmod 2L) - L$ with $k = \operatorname{round}(x/q)$. Three lossless coders share one order-2 linear predictor with Q14 coefficients: A codes the unfolded codes $k$; B codes $f$ directly; C codes $f$ with a running unwrap of the history and a residual wrapped into $[-L, L)$, and its decoder returns $f$ bit-exactly. Cost is a block-adaptive Rice code (256-residual blocks, verbatim escape) plus header, in bits per sample.

The first run was invalid: the no-fold negative control assumed that $\lambda$ above the peak implies the first-order condition, but the six 12 kHz CWRU records have single-sample steps of at least $L$ even at $\lambda = 1.25 \times$ peak, so coder C unwrapped those steps as folds (C/A 1.0557–1.1351). The control was narrowed to signals that satisfy the condition, by a disclosed amendment committed before the re-run; the hypothesis numbers are identical in both runs. In the valid run all controls passed: tone positive control $|C/A - 1|$ = 0.00005, negative control 26/26, C round trip bit-exact on every cell.

**Table 28.** Lossless storage cost of folded versus unfolded codes (FS-2, `artifacts/folding-scout/fs2-2026-11-29.log`). Ratios are total bits including header.

| Pre-registered hypothesis | Cells | Measured | Verdict |
|---|---|---|---|
| H1: C ≤ 1.02 A where $\max\lvert\Delta k\rvert < L$ | 33 | C/A 1.0000–1.0001 | Held |
| H2: B ≥ 1.10 C where folds ≥ 1 per 1000 samples | 126 | B/C 0.9039–1.3678, median 1.0010; 97 below the bar | Falsified |
| H3 (exploratory): median C/A ≤ 1.05 where $\max\lvert\Delta k\rvert \ge L$ | 117 | C/A 0.9807–1.2060, median 1.0231 | Held |

Where the first-order condition holds, the wrap-aware coder stores the folded stream at the cost of the unfolded signal plus a 64-bit header; folding neither saves nor costs storage. Where it fails, coder C mistakes fast slews for folds and costs a median 2.3 % more than A (up to 20.6 %). Naive coding of the folded stream is penalized only when the prediction residual is small relative to $L$: on the 48 kHz CWRU records B was a median 14.5 % above C, while on the 12 kHz CWRU and 64 kHz Paderborn records the order-2 residual is already comparable to $L$ at this resolution and the median B/C was 0.9553 and 0.9930 (post hoc per-dataset medians, same log). Across all cells A costs 9.465–16.356 bits per sample, so for broadband vibration at this resolution neither domain codes much below the raw 16-bit folded word. Scope: one predictor order, one block size, ideal fold, software folding of in-range records; a higher-order or context-mixing coder may change the ratios.

---

## 10. Reproducibility

All results in this report are produced by the repository at the commit that introduces this version, except the two rejected alternatives of Section 7.5, which are marked unverified. Commands:

```bash
git clone https://github.com/Dastille/FoldAudio
cd FoldAudio
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,real]"

python -m pytest -q                               # full test suite (count: see CI)
python -m foldcrypt audio-demo                    # Table 1   -> artifacts/foldaudio/metrics.json  (FoldAudio)
python -m foldcrypt shockdaq-demo                 # Table 2   -> artifacts/shockdaq/metrics.json   (ShockDAQ)
python -m foldcrypt shockdaq-failmap              # Tables 3-4 (seed 7) -> failmap.json, failmap.svg
python -m foldcrypt shockdaq-failmap --quant      # Table 5   -> quantmap.json
python -m foldcrypt shockdaq-failmap --nonideal   # Table 6   -> nonidealmap.json (~25 s)
python -m foldcrypt shockdaq-calibrate            # Tables 8-9 -> calibration.json (~25 s)
python -m foldcrypt claims                        # spot numbers of Sections 3.6-7.4 + overloaded-only Tables 4, 6, 7, 9 (~45 s; asserted in tests/test_claims.py)
python -m foldcrypt shockdaq-real --cells         # Tables 10-11 (not run in CI) -> artifacts/realdata/metrics.json (downloads ~45 MB of CWRU data, SHA-256 checked)
python -m foldcrypt shockdaq-real --nonideal      # Table 12 (not run in CI; needs the CWRU cache) -> artifacts/realdata/nonideal-metrics.json (~25 s)
python scripts/probe_fallback_mask.py             # Table 12 event-mask-only row and merge-gap sensitivity (~40 s)
python -m foldcrypt shockdaq-real --nonideal --calibrated  # Table 13 60 dB gated row -> artifacts/realdata/nonideal-cal-metrics.json (~40 s)
python scripts/probe_cal_gate.py                  # Table 13, all rows (not run in CI; needs the CWRU cache; ~6 min)
python scripts/run_paderborn.py                   # Section 6.6 Paderborn paragraph (v1.8) -> artifacts/paderborn/metrics.json (~530 MB download, needs unar)
python scripts/probe_paderborn_spikes.py          # Section 6.6 Table 14 (v1.9) -> artifacts/paderborn/spike-probe-metrics.json (~25 s, needs the Paderborn cache)
python scripts/heldout_paderborn.py               # Section 6.6 Table 15 (v1.10) -> artifacts/paderborn/heldout-metrics.json (~75 s, needs the Paderborn cache)
python scripts/probe_spike_phase.py               # Section 6.6 Table 16 (v1.11) -> artifacts/paderborn/spike-phase-metrics.json (~10 s, needs the Paderborn cache)
python scripts/confirm_spike_phase.py             # Section 6.6 Table 17 (v1.12) -> artifacts/paderborn/spike-phase-confirm-metrics.json (~9 s, needs the Paderborn cache)
python scripts/headroom_bar.py                    # Section 6.6 Table 18 (v1.13) -> artifacts/paderborn/headroom-bar-metrics.json (~100 s, needs the Paderborn cache)
python scripts/ref_snr_phase.py                   # Section 6.6 Table 19 (v1.19) -> artifacts/paderborn/ref-snr-phase-metrics.json (~9 s, needs the Paderborn cache)
python scripts/k002_check.py                      # Section 6.6 Table 20 (v1.19) -> artifacts/paderborn/k002-check-metrics.json (~40 s, needs K002.rar)
python scripts/fundamental_phase.py               # Section 6.6 Table 21 (v1.20) -> artifacts/paderborn/fundamental-phase-metrics.json (~11 s, needs K002.rar)
python scripts/k003_phase.py                    # Section 6.6 Table 22 (v1.21) -> artifacts/paderborn/k003-phase-metrics.json (~4 s, needs K003.rar)
python scripts/healthy_set_phase.py              # Section 6.6 Table 23 (v1.22) -> artifacts/paderborn/healthy-set-phase-metrics.json (~10 s, needs K004/K005/K006.rar)
python scripts/scatter_covariates.py             # Section 6.6 Table 24 (v1.23) -> artifacts/paderborn/scatter-covariates-metrics.json (~5 s, needs K001-K006 cache)
python scripts/ripple_heldout.py                 # Section 6.6 Table 25 (v1.24) -> artifacts/paderborn/ripple-heldout-metrics.json (~8 s, needs K001-K006 cache)
python scripts/new_bearing.py depth              # Section 6.6 Table 26 (v1.25) stage 1 -> artifacts/paderborn/new-bearing-depth-metrics.json (~3 s)
python scripts/new_bearing.py phase              # Section 6.6 Table 26 (v1.25) stage 2 -> artifacts/paderborn/new-bearing-phase-metrics.json (~8 s; needs K001, KA01, KA05, KI01 cache)
python scripts/new_bearing.py screen --run 2026-11-23   # Section 6.6 Table 27 (v1.26) spike-count screen -> artifacts/paderborn/spiky-screen-metrics.json (downloads KA03-KI03; ~6 min)
python scripts/new_bearing.py depth --run 2026-11-23    # Section 6.6 Table 27 (v1.26) stage 1 -> artifacts/paderborn/new-bearing-2-depth-metrics.json (~14 s)
python scripts/new_bearing.py phase --run 2026-11-23    # Section 6.6 Table 27 (v1.26) stage 2 -> artifacts/paderborn/new-bearing-2-phase-metrics.json (~50 s)
python scripts/k001_spike_free.py                 # Section 6.6 healthy-bearing spike-free level (v1.14) -> artifacts/paderborn/k001-spike-free-metrics.json (~3 s, needs the Paderborn cache)
```

(The Python package directory is named `foldcrypt` for historical reasons.)

Five-seed failure-map totals (Table 4, right column) and the blind audio check (Section 6.1):

```bash
python - <<'PY'
import collections
from foldcrypt.failmap import run_failmap, summarize
tot = collections.Counter()
for seed in (7, 8, 9, 10, 11):
    tot.update(summarize(run_failmap(seed=seed)))
print(dict(tot))

from foldcrypt import foldaudio as fa
from foldcrypt.blind_level import recover_blind, slip_flag, edge_flag
lam = fa.DEFAULT_LAM
for name, x in {"tone_burst": fa.gen_tone_burst(), "speech_like": fa.gen_speech_like(),
                "music_peaks": fa.gen_music_peaks(), "harsh_kick": fa.gen_harsh_kick()}.items():
    y = fa.fold_capture(x, lam)
    r, k = recover_blind(y, lam)
    print(name, k, round(fa.snr_db(x, r), 2), slip_flag(r, lam), edge_flag(y, lam))
PY
```

Table 7 and the derated-rule counts in Section 6.5 come from the per-cell records returned by `foldcrypt.failmap.run_nonideal_sweep()` (fields `err_peak_V`, `peak_err_frac`, `predicted_ok`, `derated_ok`, `recovered_ok`, `rail_hits`).

Source modules: `modulo.py` (fold, quantizer), `unfold_detect.py` (first-order unwrap), `foldaudio.py` (audio signals and metrics), `shockdaq.py` (vibration cases and status word), `blind_level.py` (blind level, slip/edge/rail checks, INL inverse), `failmap.py` (grid, quantization and non-ideal sweeps), `calibrate.py` (one-tone calibration), `realdata.py` (CWRU download, checksum and measured-record sweep), `paderborn.py` (Paderborn download, checksum and sweep), `paderborn_spikes.py` (spike-origin probe and pre-fold filters). Environment: Python 3, NumPy (SciPy for Section 6.6), CPU only. All random generators are seeded.

---

## 11. Conclusion

In simulation, replacing hard clipping with a modulo fold turns an irreversible, often unflagged loss into an invertible encoding that is valid under one condition: the sample-to-sample change must stay below the fold threshold, equivalently a slew rate below $\lambda f_s$. Inside that condition, first-order unwrapping with a blind AC-coupling prior reconstructs the overload exactly, for synthetic audio and vibration signals alike. Outside it, reconstruction is worse than clipping. For the ringing-transient class studied, however, every failure was flagged blindly, with no false alarms. The flagging held across ADC resolutions of 4–24 bits, across sensor noise, and across fold-step, threshold, offset and INL errors. The front-end errors introduce one effect that blind checks cannot see: a bounded peak error proportional to the wrap count. A one-tone calibration removes it whenever the fold step is trimmed short. On measured bearing-fault records with software-applied overload, the same condition predicted every outcome and every failure was flagged, but the condition also bounds the benefit: about 8–10 dB of extra range at 48 kHz, and none at 12 kHz. On a second dataset at 64 kHz the safety result held again (144/144 cells predicted, no silent failure), but single-sample spikes left a median of only 0.4 dB of extra range, so a high sample rate alone does not guarantee a benefit. Those spikes were traced to the rig's inverter (locked to its 16 kHz switching frequency, not to shaft or bearing kinematics), and a causal 10 kHz low-pass ahead of the fold recovered 3.1–6.3 dB on the affected records while keeping the bearing fault lines. On 32 held-out records the electrical origin replicated, but that filter reached 3 dB on 27 of 32 (2.13–6.58 dB), so it helps without being a reliable design rule. The remaining limitations are significant: no hardware, no measured overload event, no protection against saturation inside the sensor, and a diagnostic blind spot for isolated impulses. The next required step is a measurement on a physical folding front end with real accelerometer and microphone signals, sampled at 48 kHz or faster for impact-rich machinery, with the anti-alias filter and electrical interference treated as part of the recovery condition.

---

## 12. References

URLs were accessed on 2026-10-13.

1. S. A. Hambric, *Signal Processing Impacts of ICP® Accelerometer Limit Violations*, PCB Piezotronics white paper WPL-96, Nov. 2023. <https://www.pcb.com/contentstore/mktgcontent/whitepapers/WPL_96_Signal_Processing_Impacts.pdf>
2. M. Lindstrom, *What's Wrong With My Piezoelectric Accelerometer?*, PCB Piezotronics Technical Note TN-30. <https://www.pcb.com/contentstore/mktgcontent/linkeddocuments/technotes/tn-30-what's_wrong_lowres.pdf>
3. National Instruments, "Overload Detection," *NI-DAQmx User Manual*. <https://www.ni.com/docs/en-US/bundle/ni-daqmx/page/overloaddetection.html>
4. Siemens Digital Industries Software, "Overloads," Simcenter Community knowledge article. <https://community.sw.siemens.com/s/article/overloads>
5. O. Thorhauge and N.-J. Jacobsen, "Dyn-X Technology: 160 dB Input Range," Hottinger Brüel & Kjær. <https://www.hbkworld.com/en/knowledge/resource-center/articles/dyn-x-technology>
6. R. Guo and A. Bhandari, "Digital Audio via Unlimited Sensing: Overflow Overcomes Clipping and Overflow," *Proc. EUSIPCO 2026*. <https://eurasip.org/Proceedings/Eusipco/Eusipco2026/pdfs/0000411.pdf>
7. A. Bhandari, F. Krahmer, and R. Raskar, "On Unlimited Sampling and Reconstruction," *IEEE Trans. Signal Process.*, vol. 69, pp. 3827–3839, 2021. arXiv:1905.03901. (Conference version: "On unlimited sampling," *Proc. SampTA*, 2017.)
8. A. Bhandari, F. Krahmer, and T. Poskitt, "Unlimited Sampling from Theory to Practice: Fourier-Prony Recovery and Prototype ADC," *IEEE Trans. Signal Process.*, 2022. arXiv:2105.05818.
9. A. Krishna, S. Rudresh, V. Shaw, H. R. Sabbella, C. S. Seelamantula, and C. S. Thakur, "Unlimited Dynamic Range Analog-to-Digital Conversion," arXiv:1911.09371, 2019. <https://arxiv.org/abs/1911.09371>
10. O. Ordentlich, G. Tabak, P. K. Hanumolu, A. C. Singer, and G. W. Wornell, "A Modulo-Based Architecture for Analog-to-Digital Conversion," *IEEE J. Sel. Topics Signal Process.*, vol. 12, no. 5, pp. 825–840, 2018.
11. K. Vaghela, K. Appaiah, and S. Mulleti, "Fold First, Detect Directly: Communication Symbol Detection Without Unfolding for Low-Bitrate Modulo-ADCs," arXiv:2609.11298, 2026.
12. A. Adler, V. Emiya, M. G. Jafari, M. Elad, R. Gribonval, and M. D. Plumbley, "Audio Inpainting," *IEEE Trans. Audio, Speech, Lang. Process.*, vol. 20, no. 3, pp. 922–932, 2012.
13. P. Záviška, P. Rajmic, A. Ozerov, and L. Rencker, "A Survey and an Extensive Evaluation of Popular Audio Declipping Methods," *IEEE J. Sel. Topics Signal Process.*, vol. 15, no. 1, pp. 5–24, 2021.
14. K. Itoh, "Analysis of the phase unwrapping algorithm," *Applied Optics*, vol. 21, no. 14, p. 2470, 1982.
15. W. Kester, "ADC Architectures VI: Folding ADCs," Analog Devices tutorial MT-025, 2009.
16. Zaxcom, "NeverClip Explained." <https://zaxcom.com/learn/what-is-neverclip/>
17. Case Western Reserve University Bearing Data Center, seeded-fault test data (records 97, 105, 109, 118, 122, 130, 135, 209, 213, 222, 226, 234, 238). <https://engineering.case.edu/bearingdatacenter> (accessed 2026-10-14)
18. W. A. Smith and R. B. Randall, "Rolling element bearing diagnostics using the Case Western Reserve University data: A benchmark study," *Mechanical Systems and Signal Processing*, vol. 64–65, pp. 100–131, 2015.
19. C. Lessmeier, J. K. Kimotho, D. Zimmer, and W. Sextro, "Condition Monitoring of Bearing Damage in Electromechanical Drive Systems by Using Motor Current Signals of Electric Motors: A Benchmark Data Set for Data-Driven Classification," *PHM Society European Conference*, vol. 3, no. 1, 2016. doi:10.36001/phme.2016.v3i1.1577
20. J. van den Hoogen, "Paderborn Bearing Dataset" (mirror of the KAt Bearing DataCenter archives), Zenodo, 2025. doi:10.5281/zenodo.15845309 (accessed 2026-10-23)
21. Schaeffler Technologies, bearinx-online catalogue, basic frequency factors for 6203-2Z (BPFO 3.0531, BPFI 4.9469), accessed 2026-10-25.

---

## Appendix A. Notation

| Symbol | Meaning |
|---|---|
| $x[n]$ | true input sample |
| $y[n]$ | folded (recorded) sample |
| $\lambda$ | fold threshold; converter range $[-\lambda, \lambda)$ |
| $m[n]$ | wrap count (integer), $x = y + 2\lambda m$ |
| $f_s$ | sample rate |
| $\hat{x}, \tilde{x}$ | unwrapped estimate; estimate after level correction |
| $N$, $\Delta$ | quantizer bits; LSB $= \lambda/2^{N-1}$ |
| $g, e, o, a$ | fold-step gain error, threshold error, offset, INL bow (fractions of $\lambda$ or of the step) |
| $\hat{g}, \alpha_k$ | calibrated gain error and INL harmonic coefficients |

## Appendix B. Revision history

| Version | Date | Changes |
|---|---|---|
| 0.1 | 2026-10-02 | Working draft: audio-only, oracle level selection, four-signal SNR table. |
| 1.0 | 2026-10-13 | Retitled and rewritten as a technical report. Added vibration application, blind level recovery, recovery-condition analysis, blind diagnostics and capture status, 280-cell failure map, quantization and non-ideal front-end sweeps, one-tone calibration, limitations and integration guidance. All figures re-run. Corrected slip-check coverage (157/166, not 166/166) and documented the impulsive-signal diagnostic blind spot. |
| 1.1 | 2026-10-14 | Added Section 6.6 (Tables 10–11): measured CWRU bearing-fault records with software-applied overload; 120/120 rule agreement, 0 silent failures; sample-rate finding (48 kHz recoverable, 12 kHz not). Updated abstract, Limitations 1 and 6, Section 9.2, reproducibility, conclusion and references. |
| 1.2 | 2026-10-15 | Section 4.4: fitted noise margin $\lambda - k\sigma$, $k = 5$ (false "recoverable" 119 → 0 of 2,520 noise cells). Section 3.6: `UNRECOVERABLE` fallback output (folded samples plus untrusted mask; peak reported as $\ge \lambda$). |
| 1.3 | 2026-10-16 | Sections 4.4–4.5: combined derate + noise slew rule (INL/combo false "recoverable" 12 → 0 of 1,400 cells; +19 conservative); blind quiet-window $\sigma$ estimate for live $\lambda - k\sigma$. |
| 1.4 | 2026-10-17 | Claim audit: spot numbers reproduced by `python -m foldcrypt claims` and asserted in `tests/test_claims.py`. Corrected §4.5 σ-estimate error (≈ 5 % → ≤ 3.6 %) and §5.3 burst peak range (0.85–0.94 A → 0.82–0.98 A; 5 of 40 cells in the 6 V row stay below λ). §3.6 names its seven captures and adds the full seed-7 range. §7.5 marked unverified. §6.6 noted as not checked in CI. |
| 1.6 | 2026-10-19 | Section 6.6, Table 12: CWRU records through the 25 non-ideal front ends and the `recover_or_clip` fallback (3,000 cells; 0 silent slips). Fallback mask now includes rail-clipped samples (117 overloaded samples in 21 cells were left trusted before). §3.6 and Limitation 1 updated. |
| 1.5 | 2026-10-17 | Recovery counted over overloaded cells only (input peak ≥ λ). Failure map 114/166 recovered/failed and 280/280 agreement → 109/166 and 275/275 overloaded cells (5 in-range cells removed). Tables 6, 7 and 9 restated with an "Overloaded" column; Table 9 accurate ceiling 114 → 109, invisible 304 → 288 → 0; §7.4 rail check 101/113 → 99/108; §4.4 agreement 2,401 → 2,435 of 2,520 → 2,378 → 2,412 of 2,497. Table 7 max error/peak: gain +1 % 1.9 → 1.8 %, threshold ±2 % 1.8–1.9 → 1.7–1.8 %, offset 1.9/9.9 → 1.8/9.7 %, INL 5 % 5.1 → 5.0 %. Failure and flag counts unchanged; CWRU cells all overloaded by construction. |
| 1.7 | 2026-10-20 | Section 6.6, Table 13: one-tone calibration applied to the 3,000 measured-record cells of Table 12; at 60 dB injection SNR the 57 invisible cells fall to 0 (max trusted error 0.04 % of peak). Ungated noisy calibration found harmful (40 dB: 216 invisible; 20 dB: 4 silent slips, 9,199 uncovered samples); §7.4 adds a fit-residual acceptance gate (≤ 0.5 % of λ). Limitations 1 and 10 updated. |
| 1.8 | 2026-10-23 | Section 6.6: second measured dataset (Paderborn KAt, 64 kHz, 12 records, 144 cells). Rule 144/144, 0 silent; pre-registered ≥ 7.5 dB headroom prediction falsified (median +0.38 dB; single-sample spikes). Limitation 6, conclusion, references 19–20 updated. |
| 1.9 | 2026-10-25 | Section 6.6, Table 14: pre-registered spike-origin probe on the Paderborn records. Electrical origin held (16 kHz switching lock 8/8), mechanical origin falsified (1/8); causal 10 kHz pre-fold low-pass restores 3.13–6.30 dB with fault lines kept (5 kHz loses one line by 3.1 dB). Exploratory: 100 Hz locking 8/8. Limitations 6 and 12, Section 10, conclusion, reference 21 updated. |
| 1.11 | 2026-10-27 | Section 6.6, Table 16: spike phase against the 100 Hz ripple of the current space-vector magnitude on 32 held-out Paderborn records. Pre-registered verdicts untestable (fixed pipeline-control bar exceeded by chance on 7 small-N records). Exploratory: 30/32 burst-like, common phase across records ($R_\text{between}$ 0.873), grand mean −65.7°. Limitation 12 updated. |
| 1.13 | 2026-10-29 | Section 6.6, Table 18: pre-registered condition-matched headroom bar from spike-free KA04 measurements 1–5, tested on measurements 6–10. B1 bar stable 16/20 held; B2 10 kHz low-pass meets bar 35/40 held with no margin (all misses K001), 0 lines lost, 0 silent. Limitation 12 updated. |
| 1.14 | 2026-10-30 | Section 6.6: pre-registered explanatory test of the healthy bearing's own spike-free headroom. Method control passed on ideal injected spikes; on real records neighbour-average despiking failed (despiked headroom −1.23 to 1.94 dB on K001 and KI04; K001 0/20 at the bar, KI04 18/20 below it), so the formally held verdicts carry no evidence. Limitation 12 updated. |
| 1.15 | 2026-10-30 | Section 6.6: fake-spike method gate now injects real K001 burst shapes (`inject_bursts`); single-sample fakes kept only as a negative control. Neighbour-average despike fails the burst gate (18/40 KA04 records above 0.25 dB). No change to claimed results. |
| 1.23 | 2026-11-10 | Section 6.6, Table 24: pre-registered exploratory covariate search, scatter (K001/K004/K006) vs lock (K002/K003/K005) at N15_M01 on the 65 label records. Speed CV, torque-channel mean, spike amplitude and bearing-module temperature all OVERLAP (p 0.40/0.70/0.40/1.00; floor 0.10); positive and negative controls pass. Non-blind ripple depth separates at bearing level only (p 0.10), untested on held-out records. Limitation 12 updated. |
| 1.24 | 2026-11-11 | Section 6.6, Table 25: pre-registered held-out test of the ripple-depth lead on 55 N15_M01 records (40 new pins). H1 HELD (one-sided p 0.05), H1b blind five HELD (p 0.10), H2 threshold 0.0097 HELD 6/6; 47/55 per record; controls pass. Exploratory; not a mechanism. Limitation 12 updated. |
| 1.27 | 2026-11-29 | Section 9.5, Table 28: pre-registered lossless storage cost of folded samples (FS-2) on 25 pinned measured records × 6 fold ratios. Wrap-aware coder vs unfolded: C/A 1.0000–1.0001 on 33 first-order-condition cells (H1 held); median 1.0231 on 117 violating cells (exploratory H3 held). Naive coder penalty ≥ 10 % falsified (97/126 below bar). First run invalid (negative control); control narrowed by a disclosed amendment before the re-run. |
| 1.26 | 2026-11-23 | Section 6.6, Table 27: second pre-registered new-bearing prediction from ripple depth, bearings chosen by a spike-count screen (vibration only) from the 20 unused bearings: KA06, KA07, KA09, KI03 (artificial damage). All predicted lock (medians 0.0054–0.0093 < T 0.0097); KA09 locks (0.940), KA06 (0.795), KA07 (0.688), KI03 (0.760) scatter. N FALSIFIED (4 labelled, 1 match). Controls P+a, P+b, P−, S0 pass. Ripple-depth predictor claim withdrawn for damaged bearings. Limitation 12 updated. |
| 1.25 | 2026-11-16 | Section 6.6, Table 26: pre-registered new-bearing prediction from ripple depth on three artificially damaged level-1 bearings (KA01, KA05, KI01). All predicted lock (medians 0.0061–0.0073 < T 0.0097). KA05 locks as predicted (R_between 0.976); KA01 and KI01 have no spiky N15_M01 records, so N is UNTESTABLE (1 labelled bearing). Controls P+a, P+b, P− pass. Limitation 12 updated. |
| 1.22 | 2026-11-08 | Section 6.6, Table 23: pre-registered N15_M01 phase check on the last three healthy bearings (K004–K006, 60 fresh records). Prediction that all lock FALSIFIED: K004 0.649 and K006 0.163 scatter, K005 0.910 locks; all 900 rpm controls pass. Three of six healthy bearings scatter; the K001-specific reading of v1.20–v1.21 is withdrawn. `pb.extractor()` 7-Zip fallback for the archives. Limitation 12 updated. |
| 1.21 | 2026-11-06 | Section 6.6, Table 22: pre-registered K003 N15_M01 phase scatter check on 20 fresh records. Q3 LOCKS (R_between 0.989), C3n PASS (0.9998): with K002 (0.983), supports that the K001 low-torque scatter (0.490) is K001-record-specific. K004 not run. Limitation 12 updated. |
| 1.20 | 2026-11-02 | Section 6.6, Table 21: pre-registered test of the K001 low-torque phase scatter against the motor fundamental inside the reference band, on 30 fresh K002 records. F0 pass, F2 held (residual 0.943), F4 held (28.9° vs 30° bar), F5 pass, F3 untestable: K002 does not scatter (original 0.983), so the formal reading is met without discriminating power; coherent share made descriptive by amendment A (collinearity). K001 scatter is record-specific. Limitation 12 updated. |
| 1.19 | 2026-10-31 | Section 6.6, Tables 19–20: (a2) pre-registered reference-SNR split on K001/KI04 measurements 11–20, A1/A1b/A2/A3 held (low bin n = 4; N15_M01 scatter persists at high SNR, exploratory); (b) second healthy bearing K002, K0–K4 held (spiky 20/20, 16 kHz 18/20, LP10 ≥ B_c 18/20, misses at N09), K5 untestable. Limitation 12 updated. |
| 1.18 | 2026-10-31 | Section 6.6: pre-registered absolute small-spike guard + same-tile control; A0 PASS; A0s FAIL (control amplitude bug) then PASS after disclosed amendment; K001 0 clean tiles 20/20, KI04 equally low (A2 FALSIFIED) → K001 question CLOSED as not separable on this rig. |
| 1.17 | 2026-10-31 | Section 6.6: tile-own-peak check found to censor low-headroom tiles; pre-registered 1024-sample guarded-tile test (raw + LP10) G0 FAIL (tile-subset noise) → UNTESTABLE; exploratory: sub-threshold spikes fill K001/KI04 gaps. K001 question open. |
| 1.16 | 2026-10-31 | Section 6.6: why 22/40 burst-gate rows read 0 dB (complete removal) and why 18 failed (simultaneous repair of adjacent flags, a bug); fix passes the burst gate 39/40. Pre-registered spike-free stretch headroom (6400-sample tiles) UNTESTABLE: 0 clean tiles on K001/KI04. K001 question open. |
| 1.12 | 2026-10-28 | Section 6.6, Table 17: pre-registered confirmatory spike-phase re-run on 40 fresh Paderborn records (measurements 6–10) with an N-scaled pipeline control. C1 burst-like 38/40, C2 common phase ($R_\text{between}$ 0.805), C3 grand mean −68.9° (3.2° from v1.11) all held. Limitation 12 updated. |
| 1.10 | 2026-10-26 | Section 6.6, Table 15: pre-registered held-out confirmation on 48 more Paderborn records (32 spike-bearing). 100 Hz lock 32/32 and supply-not-motor at 900 rpm held; 16 kHz lock 30/32; mechanical 3/32. The 10 kHz pre-fold low-pass reached 3 dB on 27/32 (pre-registered bar 87.5 %): inconclusive. Limitations 6, 12 and conclusion updated. |
