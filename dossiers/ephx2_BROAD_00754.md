## Executive Summary
**BMS-833923** (**XL139**, CAS `1059734-66-5`, PubChem `CID:57662985`, `CHEMBL3545403`) is an unapproved, discontinued oncology **Smoothened (SMO, `CHEMBL5971`) antagonist** that scores strongly in silico against **Soluble epoxide hydrolase (sEH / `EPHX2`, `CHEMBL2409`, UniProt `P34913`)** (`consensus_kcal = -11.857`, `max_tanimoto = 0.1795`) with zero prior literature linking it to `EPHX2`. Despite true target-novelty, the candidate is **REJECTED_CLINICAL_SAFETY** for aging/geroprotective repurposing due to potent (`5.5 nM`) on-target Hedgehog/SMO pathway blockade (teratogenic, disrupts adult stem-cell maintenance/wound healing), very long systemic persistence (`t1/2 > 7 days`), poor drug-like lipophilicity (`XLogP = 5.7`, `ALogP = 6.32`, `QED = 0.2578`), mammalian cytotoxicity (`CC50 = 3.09 uM` in Vero C1008) with membrane-disruptive activity (`PMID:37328075`), and clinical trial termination (`NCT01357655`) alongside serious GI and renal adverse events (`NCT01218477`).

---

## 1. Target Novelty & In Silico Docking (`EPHX2`)
- **Literature Novelty:** Search of EuropePMC for `("BMS-833923" OR "XL139") AND ("EPHX2" OR "epoxide hydrolase")` returned **0 hits** (out of 281 total `BMS-833923`/`XL139` records). No experimental `EPHX2` binding or enzymatic inhibition data exist in ChEMBL (`CHEMBL3545403`) or PubMed.
- **Structural Docking Profile (`EPHX2`, `CHEMBL2409`, UniProt `P34913`):**
  - Predicted affinity: `consensus_kcal = -11.857` kcal/mol (`conf1_kcal = -12.014`, `conf2_kcal = -11.7`), with high scaffold novelty (`max_tanimoto = 0.1795`).
  - Pocket engagement: `16` total contacts (`3` polar) involving key active-site residues `ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU428_A`, `LEU499_A`, `MET339_A`, `MET419_A`, `PHE267_A`, and `PHE381_A`.

---

## 2. ChEMBL Pharmacology & Off-Target Profile
- **Primary Mechanism (`CHEMBL5971`):** Potent competitive Smoothened (SMO) antagonist (`IC50 = 5.5 nM`, `pChEMBL = 8.26` in mouse NIH3T3 Gli-luciferase reporter assay, `CHEMBL6092204`; literature reports human SMO `IC50 ~ 4.0–21 nM`), blocking Hedgehog (Hh) signaling.
- **Off-Target & Cytotoxicity Data (`CHEMBL3545403`):**
  - **Mammalian Cytotoxicity:** Vero C1008 `CC50 = 3,090 nM` (`3.09 uM`, `pCC50 = 5.51`, `CHEMBL4651402`).
  - **Membrane Disruption:** Identified as a phosphatidylglycerol-selective membrane-disruptive adjuvant against ESKAPE pathogens (`PMID:37328075`), raising non-specific membrane toxicity concerns at micromolar exposures.
  - **Other Assays:** Weak/inactive against *Schistosoma mansoni* (`IC50 = 2.5–3.5 uM`, `CHEMBL4811216`; inactive in vivo at `200 mg/kg` PO), inactive against human HDAC6 (`CHEMBL1865`, `CHEMBL4808148`), and no significant SARS-CoV-2 3CL-Pro inhibition (`CHEMBL4523582`).

---

## 3. Physicochemistry, Human PK & Exposure vs. Affinity
- **Physicochemical Liabilities:** MW `473.6` g/mol (`C30H27N5O`), `XLogP = 5.7` (ChEMBL `ALogP = 6.32`, 1 Lipinski Ro5 violation), `PSA = 78.94` Å², `7` rotatable bonds, `QED = 0.2578`.
- **Human Clinical PK & Dosing:**
  - Evaluated orally across 5 oncology trials (`NCT00670189`, `NCT00927875`, `NCT01218477`, `NCT01357655`, `NCT01413906`) at `50 mg QD`, `100 mg BID/QD`, `200 mg BID/QD` (with dasatinib in `NCT01218477`, RP2D `50 mg`), and monotherapy cohorts up to `360 mg`.
  - Exhibits **oral bioavailability** (quantitative human `%F` and unbound plasma `Cmax` are **not publicly disclosed** in ClinicalTrials.gov results or open peer-reviewed literature) and an exceptionally **prolonged elimination half-life (`t1/2 > 7 days`)**, driving sustained systemic accumulation and non-linear PK/high plasma protein binding consistent with `ALogP = 6.32`.
- **PK-PD Mismatch for `EPHX2`:** Because `t1/2 > 7 days` and primary SMO inhibition occurs at `IC50 = 5.5 nM`, any systemic dose achieving putative `EPHX2` engagement will inevitably saturate SMO signaling for weeks per dose.

---

## 4. Clinical Safety, Trial Outcomes & Commercial Availability
- **Class & On-Target Liabilities:** SMO/Hedgehog inhibition is strictly teratogenic/embryotoxic and impairs physiological adult stem-cell maintenance and wound healing (`PMID:43177446`), alongside hallmark class toxicities (muscle spasms, alopecia, dysgeusia, GI toxicity; `PMID:34661144`).
- **Clinical Trial Safety (`NCT01218477`, `NCT01357655`):**
  - In `NCT01218477` (dasatinib + BMS-833923), serious adverse events (SAEs) occurred in `3/8` patients at `50 mg QD` and `5/14` at `100 mg BID/QD`, including **acute renal failure** (`1/8`), **hemorrhagic gastritis** (`1/14`), *C. difficile* colitis (`1/14`), severe diarrhea (`2/8` at 50 mg; `1/14` at 100 mg), vomiting (`1/8`), mucosal inflammation (`1/14`), and cholecystitis (`1/14`).
  - Phase 2 trial `NCT01357655` (dasatinib ± BMS-833923 in CML) was **TERMINATED** because a recommended Phase 2 dose could not be established in the concurrent trial; development was abandoned without regulatory approval.
- **CAS & Availability:** CAS `1059734-66-5` is supplied **solely as a preclinical research reagent** (e.g., Cayman, Selleckchem, MedChemExpress, ApexBio) and is **not** an approved prescription drug or OTC/nutraceutical agent.

---

## 5. Regimen Fit Classification
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`). Potent `5.5 nM` developmental SMO antagonism, `t1/2 > 7 days` multi-week systemic accumulation, Vero `CC50 = 3.09 uM` / membrane-disruptive liability, abandoned Phase 2 development, and human GI/renal SAEs preclude safe geroprotective repurposing.