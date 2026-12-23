<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02316 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lenrispodun (ITI-214) -> NLRP3 (`nlrp3_BROAD_02316`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Evaluated orally in 5 Phase 1/2 trials (`NCT01900522` MRD 14d; `NCT03489772` `1` and `10 mg` SD healthy fMRI; `NCT03387215` `10`, `30`, `90 mg` SD HFrEF; `NCT03257046` `1–90 mg` QD x7d in Parkinson disease; `NCT05766813` `30 mg` QD Phase 2 PD). No US FDA label (OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu)**:
  - In `NCT03387215` (`PMID:34461742`, HFrEF `10/30/90 mg` oral solution), plasma concentrations rose dose-dependently over 45 min with **`Tmax = 0.75–1.1 h`**, `Tlag = 0–0.08 h`, and **`t1/2 ~ 22 h`** (`2–3%` of peak remaining at Day 5).
  - Crucially, **numeric human plasma `Cmax` (`ng/mL`/`nM`), absolute oral `%F`, and human plasma protein binding (`fu`) are unpublished** in retrieved EuropePMC/PubMed/CT.gov records (`Cmax` in `PMID:34461742` is plotted graphically only). Lipophilicity and size (`MW 507.57`, `ALogP 5.06`, `2` Ro5 violations) favor substantial plasma protein binding and low unbound fraction.
- **BBB Penetration**: Confirmed in healthy humans by pharmaco-fMRI (`1 mg` single oral dose altered inferior frontal gyrus BOLD signaling during stop-signal task, `d = 0.63`, `PMID:35488084`) and in rodents by prefrontal `cAMP`/`cGMP` elevation (`PMID:29726015`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3769414`, `LENRISPODUN`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `2` Ro5 violations (`MW 507.57 > 500`, `ALogP 5.06 > 5`), `PSA 78.65 A^2`, `HBD 1`, `QED 0.38`.
- **Targets vs. NLRP3**: Picomolar **PDE1 inhibitor** (`PDE1A Ki = 33 pM`, `>1,000-fold` selective over `PDE4D`, `PMID:27342643`; ChEMBL bovine brain `PDE1 Ki = 0.15 nM`, `IC50 = 50.0 nM`; human `PDE4A Ki = 62.0 nM`). Zero experimental `NLRP3` bioactivity (`3` potent ChEMBL records); docking `-10.89 kcal/mol` (`STABLE_BINDER`, `0.876 A` RMSD).
- **Safety / Dose Ceiling**: Single oral doses (`10–90 mg`) in HFrEF produced zero SAEs and no QTc prolongation (`-4 ms` at 2 h) or arrhythmias, but lowered SBP (`-3 to -8 mmHg`, `P<0.001`) and caused mild-moderate hypotension/orthostatic hypotension in `5/27` (`19%`) subjects plus parosmia (`15%`, `PMID:34461742`). `NCT01900522` terminated for business reasons.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` trials (`NCT01900522`, `NCT03489772`, `NCT03387215`, `NCT03257046`, `NCT05766813`; `0` NLRP3/aging trials).
- **Conclusion**: Despite `~22 h` human `t1/2` and CNS engagement at `1 mg`, absent published numeric `Cmax`/`%F`/`fu`, `2` Ro5 violations, `33 pM` (`0.15 nM`) PDE1 target saturation, and `19%` hemodynamic hypotension AEs constrain unbound escalation for unvalidated `NLRP3` (`PK_LOW_EXPOSURE`).