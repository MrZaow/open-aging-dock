# Primary Audit: EZM-0414 (`CHEMBL5095235`) on ROCK2 (`CHEMBL2973` / UniProt `O75116`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (strictly unsuitable as a `CHRONIC_DAILY_CANDIDATE`; carries high off-target epigenetic and safety risk that borders on `REJECTED_CLINICAL_SAFETY` unless selective ROCK2 engagement over SETD2 is demonstrated).
- **Core Finding:** EZM-0414 (`IPN60210`, PubChem `CID 146395245`, CAS `2411748-50-8`) is an investigational, orally bioavailable, first-in-class inhibitor of the histone lysine methyltransferase **SETD2** (`PMID:35859865`; SETD2 biochemical `IC50` ~18 nM, cellular `IC50` ~34 nM). Despite strong *in silico* docking to **ROCK2** (`CHEMBL2973`, UniProt `O75116`; consensus `-10.119 kcal/mol`) and high structural novelty (`max_tanimoto = 0.2234`), there is **zero** experimental evidence of ROCK2 inhibition or aging efficacy, ChEMBL bioactivity retrieval failed (`HTTP 500`), MD validation has not been performed (`md_verdict: null`), and its Phase 1 oncology trial (`NCT05121103`) was terminated early.

---

## 2. Target Novelty & In Silico Docking Assessment
- **PubMed Novelty (`ROCK2` + `EZM-0414`):** `0` publications linking EZM-0414/IPN60210 to ROCK2 (`O75116`) or cellular senescence/aging (`pubmed_novelty: []`). Preclinical literature establishes EZM-0414 exclusively as a selective SETD2 inhibitor (`PMID:34671445`, `PMID:35859865`).
- **Docking & Physicochemical Profile:**
  - Consensus affinity: **`-10.119 kcal/mol`** (`conf1 = -9.912 kcal/mol`, `conf2 = -10.326 kcal/mol`), `14` contacts (`2` polar) engaging ATP-site/hinge-region residues (`ALA119_A`, `ARG100_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `LEU123_A`, `LEU221_A`, `LYS121_A`, `MET172_A`, `PHE103_A`).
  - Drug-likeness: `QED = 0.8326`, MW `400.5` Da, `XLogP = 2.8`, `3` rotatable bonds (`CID 146395245`).
  - **Missing Validation:** ChEMBL endpoint returned `HTTP 500`, leaving kinase panel selectivity and potential ROCK2 `IC50`/`Ki` unverified from ChEMBL records. Literature counterscreens report `IC50 > 2 µM` across broad kinase/safety diversity panels, suggesting low probability of sub-micromolar ROCK2 potency without direct enzymatic confirmation.

---

## 3. Pharmacokinetics, Bioavailability & Exposure vs. Affinity
- **Preclinical PK:** Rodent studies demonstrate near-100% oral bioavailability (`%F`) with plasma `t1/2` of ~1.8 h (mouse) and ~3.8 h (rat) (`PMID:35859865`).
- **Clinical Dosing & Projected Exposure:**
  - In Phase 1/1b trial `NCT05121103` (Epizyme, Inc.), EZM-0414 immediate-release tablets were dosed orally once daily (`QD`) in continuous 28-day cycles at `100 mg` (`n=4`), `200 mg` (`n=3`), and `300 mg` (`n=6`) (protocol planned up to `900 mg`).
  - Projected human efficacious unbound `Cmax` (`Cmax,u`) is **`0.4 µM` (`400 nM`)** at a `120 mg/60 kg` regimen; however, **actual human PK (`Cmax`, `AUC`, `%F`, `t1/2`) from `NCT05121103` was not posted** in the study results.
- **Exposure vs. Target Liability:** At a human `Cmax,u` of `~0.4 µM` (`400 nM`), EZM-0414 exceeds its biochemical SETD2 `IC50` (`18 nM`) by >20-fold and cellular `IC50` (`34 nM`) by >11-fold (and `~57 nM` in A549 cells; `~370 nM` in 14-day KMS-11 proliferation). Any unvalidated micromolar/sub-micromolar ROCK2 repurposing would therefore trigger profound systemic SETD2 H3K36me3 depletion.

---

## 4. Clinical Safety, Off-Targets & Regulatory Status
- **Clinical Trial Status (`NCT05121103`):** Terminated (`n=13` enrolled in relapsed/refractory multiple myeloma or DLBCL) due to a **"Strategic business decision"** by the sponsor rather than dose-limiting toxicities (`0/13` DLTs across `100–300 mg QD`).
- **Observed Human Adverse Events (`NCT05121103`):**
  - Treatment-emergent AEs occurred in `12/13` participants (`3/4` at 100 mg, `3/3` at 200 mg, `6/6` at 300 mg); serious AEs occurred in `2/13` (`1` at 100 mg, `1` at 300 mg: abdominal infection, urosepsis, small intestinal perforation; `0` on-study deaths reported).
  - Hematologic cytopenias were frequent in this oncology cohort: thrombocytopenia (`4/13`), anemia (`4/13`), neutropenia (`2/13`), lymphopenia (`2/13`), plus **ECG QT prolonged (`1/4` at 100 mg)**.
- **Preclinical Cardiovascular & Off-Target Margins:**
  - Dog cardiovascular telemetry flagged mild blood pressure decreases, compensatory heart rate increases, and mild **QTc changes starting at `1.2–2.5×` (`50 mg/kg`) and `3–6.6×` (`200 mg/kg`)** the projected human `Cmax,u` (though ECG changes were not observed in 28-day repeat-dose dog studies).
  - GPCR off-target margins at projected `Cmax,u` were `16–35×` for `DRD2` and `4–9×` for `5-HT1B`.
- **Chronic Dosing Barrier:** Continuous daily inhibition of SETD2—an essential chromatin-remodeling tumor suppressor in multiple tissues—coupled with cytopenia and narrow QTc margins precludes `CHRONIC_DAILY_CANDIDATE` status.

---

## 5. CAS Verification & Commercial Availability
- **CAS Number:** `2411748-50-8` (verified via PubChem `CID 146395245`).
- **Availability:** **Not FDA/EMA-approved and not available OTC.** Available strictly as an investigational/research tool compound from chemical suppliers (e.g., MedChemExpress, Selleckchem, Cayman Chemical).

---

## 6. Recommended Next Steps
1. Run an *in vitro* biochemical kinase assay (`IC50`/`Ki`) of `CHEMBL5095235` against recombinant human ROCK2 (`O75116`) vs. ROCK1 (`Q13464`) and SETD2.
2. Perform molecular dynamics (`MD`) simulation of the docked ROCK2–EZM-0414 complex to verify binding pose stability beyond static docking.
3. If sub-100 nM ROCK2 activity is confirmed, evaluate whether structural analogs can dial out SETD2 (`18 nM`) and hERG/QTc liabilities before any intermittent-pulse geroprotective testing.