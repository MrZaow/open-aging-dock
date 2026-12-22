## Executive Summary & Verdict
- **Target:** Soluble epoxide hydrolase (sEH / `EPHX2`, `CHEMBL2409`, `UniProt: P34913`)
- **Candidate:** **Capeserod** (`SL65.0155` / `SL650155`, `CHEMBL2027925`, PubChem CID `9805719`, CAS `769901-96-4`)
- **Verdict:** **`UNCERTAIN_NEEDS_DATA`**
- **Provisional Regimen Fit:** **`CHRONIC_DAILY_CANDIDATE`** *(provisional only — contingent on experimental EPHX2 `IC50`/`Ki`, human oral `%F` / unbound `Cmax` disclosure, and 5-HT4 / cardiac safety margin validation)*

Capeserod is an investigational Phase 2 small-molecule `5-HT4` receptor partial agonist (`CHEMBL1875`) originally developed by Sanofi-Aventis for cognitive impairment/Alzheimer's disease and urinary incontinence, and later licensed (2023) for gastrointestinal motility disorders. Docking predicts strong binding to the EPHX2 hydrolase pocket (`-11.252 kcal/mol`), and literature searches confirm complete novelty against `EPHX2`. However, zero experimental `EPHX2` bioactivity data exist, MD validation has not been run, and human oral bioavailability (`%F`), clinical dosing, and unbound plasma `Cmax` remain undisclosed in public databases.

---

## 1. Target Novelty & Structural / Docking Profile
- **Literature Novelty:** Querying EuropePMC (`(capeserod OR SL65.0155 OR SL650155) AND (EPHX2 OR "epoxide hydrolase" OR sEH)`) returned **0 hits** (out of 27 total Capeserod/SL65.0155 publications), confirming high novelty for EPHX2 repurposing.
- **Computational Binding Pose:**
  - **Consensus Score:** `-11.252 kcal/mol` (Conf1: `-10.775 kcal/mol`, Conf2: `-11.728 kcal/mol`)
  - **Scaffold Novelty vs Known sEH Ligands:** `max_tanimoto = 0.2289`
  - **Pocket Engagement:** `12` contacts (`2` polar) involving `ASP335_A, LEU408_A, LYS495_A, MET339_A, MET419_A, PHE497_A, SER412_A, TRP336_A, TRP525_A, TYR383_A` (overlapping the canonical EPHX2 C-terminal epoxide hydrolase catalytic pocket including `ASP335` and `TYR383`).
  - **MD Status:** Pending (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).

---

## 2. ChEMBL Pharmacology & Off-Target Liability
- **EPHX2 Bioactivity:** `0` nM/uM records for `CHEMBL2027925` (or related salt record `CHEMBL2022742`) against `CHEMBL2409` in ChEMBL.
- **Primary Known Mechanism:** Potent, selective **serotonin 5-HT4 receptor partial agonist** (`CHEMBL1875`):
  - Human `5-HT4` binding affinity: **`Ki = 0.6 nM`** with `>100-fold` selectivity over other tested receptors (`PMID:12130738`).
  - Functional activity: `40–50%` maximal cAMP stimulation relative to serotonin at human `5-HT4(b)` and `5-HT4(e)` splice variants; acts as a `5-HT4` antagonist (`pKb = 8.81`) in rat esophagus (`PMID:12130738`).
  - Preclinical CNS pharmacology: Oral (`p.o.`) and `i.p.` cognitive enhancement in rodents at `0.001–0.1 mg/kg` (`PMID:12130738`), `0.01 mg/kg` (`PMID:18485752`), and `0.1–1 mg/kg` (`PMID:18765258`, `PMID:19596038`), plus reference memory improvement in aged rats (`PMID:21745655`).
- **Off-Target Translation Risk:** Because Capeserod engages `5-HT4` at `Ki = 0.6 nM`, any EPHX2 repurposing dose yielding low-nanomolar or higher unbound plasma/brain concentrations will strongly activate central and peripheral `5-HT4` receptors unless EPHX2 potency is sub-nanomolar or isoform/tissue-selective.

---

## 3. Pharmacokinetics (Oral %F, Cmax) & Physicochemical Properties
- **Physicochemical Profile (PubChem CID `9805719`):**
  - `MW = 456.9 Da`, `XLogP = 3.8`, `RotatableBondCount = 5`, `QED = 0.5876` (drug-like, CNS-penetrant oral small-molecule space).
- **Preclinical Absorption:** Preclinical studies demonstrated oral activity (`p.o.` at `0.001–0.1 mg/kg`, `PMID:12130738`) and brain penetration sufficient for hippocampal `5-HT4` activation.
- **Human PK / Exposure Gap:**
  - `ClinicalTrials.gov` records: **`0`** (`clinical_trials_count = 0` under `capeserod`, `SL65.0155`, and `SL650155`).
  - **Missing Critical Parameters:** Human absolute oral bioavailability (`%F`), first-pass hepatic extraction, plasma protein binding (`fu`), steady-state unbound plasma `Cmax`, and Phase 2 clinical dose schedules are **not published** in peer-reviewed literature or ChEMBL. Consequently, an unbound `Cmax / EPHX2 IC50` therapeutic exposure ratio cannot be calculated.

---

## 4. Clinical Safety, CAS Verification & Availability
- **Clinical Development & Safety Signals:**
  - Reached **Phase 2** (`max_phase = 2` in ChEMBL) in Sanofi-Aventis trials (CNS/dementia and urinary incontinence) and was later out-licensed (2023) to First Wave BioPharma / Entero Therapeutics for GI motility disorders, citing prior clinical safety data in `>600` patients.
  - No public FDA black-box warnings, confirmed DILI, carcinogenicity, or clinical hERG/TdP termination reports were identified; however, older `5-HT4` agonists (e.g., cisapride) carry class-level cardiac repolarization/arrhythmia scrutiny, and detailed Phase 1/2 ECG/QTc, hERG `IC50`, and GI adverse event data for Capeserod remain proprietary/unpublished.
- **CAS & Commercial / OTC Status:**
  - **Verified CAS:** `769901-96-4` (PubChem CID `9805719`).
  - **Availability:** **Not OTC and not an approved marketed drug.** Available solely as an investigational/preclinical research chemical reagent (e.g., MedChemExpress, Selleck) for laboratory use.

---

## 5. Regimen Fit & Next-Step Requirements
- **Regimen Fit Classification:** **Provisional `CHRONIC_DAILY_CANDIDATE`** (not `REJECTED_CLINICAL_SAFETY` and not an acute cytotoxic `INTERMITTENT_PULSE_ONLY` agent, given its oral Phase 2 CNS/GI small-molecule profile), **pending mandatory de-risking**:
  1. Run MD stability simulation (`md_verdict`) on the `CHEMBL2027925`–`P34913` complex.
  2. Measure experimental human recombinant `EPHX2` hydrolase `IC50`/`Ki` (`nM`/`uM`).
  3. Obtain human `%F`, `Cmax`, `fu`, and hERG/QTc safety margins to verify whether EPHX2 inhibition occurs below `5-HT4`-saturating (`Ki = 0.6 nM`) and cardiac-liability thresholds.