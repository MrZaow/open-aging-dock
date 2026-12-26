<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02316 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: ITI-214 (Lenrispodun) vs. NLRP3

### 1. Candidate & Physicochemical Profile
- **Compound:** ITI-214 (lenrispodun; freebase ChEMBL `CHEMBL3769414`, MW `507.57 g/mol`; phosphate salt PubChem CID `72704434` / `CHEMBL3770459`, CAS `1642303-38-5`, MW `605.6 g/mol`).
- **Physicochemical Properties (`CHEMBL3770459` / `CHEMBL3769414`):** `alogP = 5.06`, `LogD (pH 7.4) = 4.41`, `PSA = 78.65 Å²`, PBS solubility `22 µM` (`22,000 nM`), 2 Lipinski violations.
- **Primary Target Potency (Context):** Selective PDE1 inhibitor (`PDE1A Ki = 33 pM` [PMID `27342643`]; bovine brain `PDE1 Ki = 0.058 nM` [`CHEMBL3770459`]), with >1,000-fold selectivity over `PDE4A` (`Ki = 160 nM`), `PDE5A` (`Ki = 630 nM`), and `PDE3B` (`Ki = 3,100 nM`).

---

### 2. Human Dosing Regimen, Oral Bioavailability (%F) & PK
- **Clinical Dosing Regimens:** Evaluated orally (solution and tablet formulations) across single and once-daily (QD) schedules:
  - **Healthy Volunteers (CNS fMRI, `NCT03489772`, PMID `35488084`):** `1 mg` and `10 mg` single oral dose.
  - **Parkinson's Disease (`NCT03257046`, `NCT05766813`):** `1, 3, 10, 30, 90 mg` QD for 7 days (Phase 1/2 MAD) and `30 mg` QD oral tablets for 4 weeks (Phase 2).
  - **Systolic Heart Failure / HFrEF (`NCT03387215`, PMID `34461742`):** `10, 30, 90 mg` single oral dose (75–150 mg protocol arm).
- **Oral Bioavailability (`%F`):** Absolute human `%F` is **not publicly disclosed**. Preclinical rat PK (`9.75 mg/kg` PO vs. `1 mg/kg` IV, PMID `26789933` / `CHEMBL3770459`) shows **rat `%F = 28%`**, `Vd = 6.83 L/kg`, and `CL = 55 mL/min/kg`.
- **Human Absorption & Half-Life (`PMC8458252` / PMID `34461742`):** Rapid oral absorption with `Tmax = 0.75–1.1 h` (`Tlag = 0.0–0.08 h`) and terminal **`t1/2 ≈ 22 hours`** (plasma levels declined to 2–3% of peak at Day 5), supporting QD dosing.
- **Peak Plasma `Cmax` (Total & Unbound) and Protein Binding:**
  - Open-access publications (`PMC8458252`, Figure 1) and ClinicalTrials.gov (`hasResults=False` for all 5 registered trials) do not tabulate exact numeric human `Cmax` values by dose cohort.
  - However, `PMC6205901` (PMID `30030415`) reports that **ITI-214 is >99% plasma protein bound (`fu < 0.01`)** and that **pharmacologically active total plasma concentrations of `100–200 ng/mL` (`~197–394 nM` freebase eq.) correspond to unbound plasma concentrations of only `1–2 nM`** (well above PDE1 `Ki = 33–58 pM`, but far below other PDEs).

---

### 3. Blood-Brain Barrier (BBB) Penetration
- **Preclinical (`CHEMBL3770459` / PMID `26789933`):** In C57BL/6 mice (`10 mg/kg` PO), `Plasma Cmax = 965.38 nM` (`AUClast = 826 ng·h/mL`) vs. `Brain Cmax = 762.46 nM` (`AUClast = 588 ng·h/mL`), yielding a **brain-to-plasma `AUC(0–2h)` ratio of `0.7`**.
- **Human CNS Engagement:** Demonstrated centrally in `NCT03489772` (PMID `35488084`), where a single `1.0 mg` oral dose significantly increased inferior frontal gyrus BOLD fMRI signal during a stop-signal task (`Cohen's d = 0.63`).

---

### 4. Exposure vs. Predicted NLRP3 Potency & Safety Margins
- **Predicted NLRP3 Potency (`consensus_kcal = -10.89 kcal/mol`, `STABLE_BINDER`):** Thermodynamic conversion (`ΔG = RT ln Kd`) yields a theoretical best-case **`Kd = 10.4 nM` (298 K) to `21.2 nM` (310 K)**. Because docking scores typically overestimate true biochemical/cellular potency by 1–3 orders of magnitude, plausible NLRP3 `IC50` is expected to be **≥20 nM to low µM**. Consistent with a high concentration requirement for non-PDE1 / anti-inflammatory signaling, suppression of LPS-induced pro-inflammatory cytokines in BV2 microglia required up to **`10 µM` ITI-214** (PMID `31770590` / `PMC7783477`), where off-target PDE4A inhibition (`Ki = 160 nM`) may contribute.
- **Unbound Exposure Deficit:** Clinical unbound plasma exposure (`1–2 nM` at active `100–200 ng/mL` total levels) sits **5–20× below** even the theoretical docking `Kd` (`10.4–21.2 nM`) and **>500–5,000× below** the `1–10 µM` concentrations used in cellular anti-inflammatory/electrophysiology assays (PMIDs `31770590`, `34002387`).
- **Dose-Limiting Hemodynamics Prevent Dose Escalation:** In HFrEF patients (`NCT03387215`, PMID `34461742`), oral doses of `10–90 mg` decreased systolic blood pressure by `3–8 mmHg` (`P < 0.001`), increased heart rate by `5–9 bpm`, and caused mild-to-moderate hypotension/orthostatic hypotension in `5/27` (~19%) treated subjects. Supratherapeutic escalation to drive unbound `Cmax` into the ≥20–100+ nM range is therefore blocked by on-target PDE1 vasodilation/hypotension and off-target PDE4A engagement (`160 nM`).

---

### 5. Age-Related Clinical Trials & Preclinical Aging Evidence
- **ClinicalTrials.gov (5 studies; 0 with posted results):**
  - `NCT03257046` (COMPLETED, Phase 1/2, n=40, ages ≥50 y): `1–90 mg` QD x 7 days in Parkinson's disease.
  - `NCT05766813` (COMPLETED, Phase 2, n=79, ages ≥40 y): `30 mg` QD x 4 weeks in Parkinson's disease motor fluctuations.
  - `NCT03387215` (COMPLETED, Phase 1/2, n=36, ages 18–80 y, mean 54 y): `10, 30, 90 mg` single dose in systolic heart failure.
  - `NCT03489772` (COMPLETED, Phase 1, n=26, ages 18–45 y): `1, 10 mg` CNS pharmaco-fMRI in healthy volunteers.
  - `NCT01900522` (TERMINATED, Phase 1): Multiple-dose safety in healthy adults and schizophrenia.
- **Preclinical Aging Literature:** Chronic lenrispodun reversed vascular aging phenotypes in accelerated-aging `Ercc1Δ/-` mice (`100 mg/kg/day` x 8 weeks, PMID `34099502`) and smooth muscle cell-specific aging mice (PMID `35173613`), but via PDE1/NO-cGMP augmentation rather than direct NLRP3 binding.

---

### 6. Verdict: `PK_LOW_EXPOSURE`
Although ITI-214 (`lenrispodun`) has good BBB penetration (`brain/plasma AUC = 0.7`), a ~22 h human half-life, and acceptable tolerability up to `30 mg` QD in older PD cohorts, **>99% plasma protein binding (`fu < 0.01`) restricts free plasma exposure to ~1–2 nM** at pharmacologically active levels (`100–200 ng/mL`). This unbound `Cmax` is sub-threshold relative to the predicted NLRP3 `Kd` (`10.4–21.2 nM` theoretical; likely ≥100 nM–µM cellular), and dose escalation to achieve micromolar free levels is precluded by PDE1-mediated hypotension (`NCT03387215`) and PDE4A off-target activity (`160 nM`).