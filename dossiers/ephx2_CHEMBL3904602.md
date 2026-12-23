# Primary Scientific Audit: LEROCICLIB (`CHEMBL3904602`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(evaluated against `CHRONIC_DAILY_CANDIDATE` vs `INTERMITTENT_PULSE_ONLY` vs `REJECTED_CLINICAL_SAFETY`)*
- **Rationale:** Although lerociclib exhibits favorable in silico docking (`-12.018 kcal/mol`) and MD stability (`0.789 Å` RMSD) at the EPHX2 catalytic pocket (`ASP335_A`) with zero prior EPHX2 literature, it is an investigational oncology CDK4/6 inhibitor with sub-nanomolar to low-nanomolar inhibition of cell-cycle, mitotic checkpoint, and autophagy kinases (`Nek10` `Kd = 0.2 nM`, `NUAK2` `Kd = 0.7 nM`, `CDK4/cyclin D1` `IC50 = 1.0 nM`, `CDK2` `IC50 = 1.51 nM`, `TTK` `Kd = 4.2 nM`, `CDK6/cyclin D3` `IC50 = 4.7 nM`, `ULK2` `Kd = 5.5 nM`) and clinically significant myelosuppression (`46.7%` neutropenia, `5.1%` Grade 4 in Phase 3 LEONARDA-1; `PMID:39820749`). This toxicity profile is unacceptable for chronic or pulsed geroprotective EPHX2 inhibition.

---

## 2. Compound Identity & Commercial Availability
- **Name / Synonyms:** Lerociclib (G1T38, GB491)
- **Identifiers:** `CHEMBL3904602` | PubChem `CID 86269224` | CAS `1628256-23-4`
- **Structure & Physicochemical Properties:** `MW = 474.6 g/mol`, `XLogP = 3.4`, `RotatableBondCount = 4`, `QED = 0.598`
- **SMILES:** `CC(C)N1CCN(c2ccc(Nc3ncc4cc5n(c4n3)C3(CCCCC3)CNC5=O)nc2)CC1`
- **Commercial / OTC Status:** Not OTC and not approved for general clinical/consumer prescription; investigational Phase 3 oncology drug (4 trials on ClinicalTrials.gov: `NCT03455829` [Phase 1/2, COMPLETED], `NCT02983071` [Phase 1/2, UNKNOWN], `NCT05085002` [Phase 2, TERMINATED], `NCT05712941` [Phase 3, WITHDRAWN]), available only via clinical supply or research chemical vendors.

---

## 3. Target Novelty & In Silico Structural Fit (`EPHX2` / `CHEMBL2409`)
- **PubMed Novelty:** `0` PubMed hits linking lerociclib (`G1T38`/`CHEMBL3904602`) to `EPHX2` / soluble epoxide hydrolase (`sEH`). Completely novel repurposing hypothesis computationally.
- **Structural Novelty:** `max_tanimoto = 0.1327` against known `CHEMBL2409` actives, indicating a scaffold distinct from classical urea/amide sEH inhibitors.
- **Docking & MD Metrics:**
  - Consensus docking score: `-12.018 kcal/mol` (`conf1: -11.799 kcal/mol`, `conf2: -12.237 kcal/mol`)
  - Binding site contacts: `16` total contacts, `2` polar interactions (`ASP335_A, GLN384_A, ILE363_A, LEU408_A, LEU428_A, MET339_A, MET419_A, MET503_A, PHE267_A, PHE381_A`), engaging the catalytic residue `ASP335_A`.
  - MD trajectory: `STABLE_BINDER`, mean RMSD `0.789 Å`, interaction energy `-56.72 kcal/mol`.
- **Experimental Gap:** No biochemical `IC50` or `Ki` against human `EPHX2` exists in ChEMBL (`36` nM-scale records in ChEMBL are exclusively kinases).

---

## 4. ChEMBL Pharmacology & Off-Target Liability
Lerociclib is a potent multi-kinase inhibitor rather than a clean scaffold:
- **Primary Oncology Targets:**
  - `CDK4/cyclin D1` (`CHEMBL1907601`): `IC50 = 1.0 nM` (`pChEMBL = 9.00`), `1.06 nM` (`pChEMBL = 8.97`)
  - `CDK6/cyclin D3` (`CHEMBL2111448`): `IC50 = 4.7 nM` (`pChEMBL = 8.33`)
- **Potent Off-Target Kinases (Severe Polypharmacology Risk):**
  - `Nek10` (`CHEMBL3108655`): `Kd = 0.2 nM` (`pChEMBL = 9.70`) — 5-fold more potent than CDK4
  - `NUAK2` (`CHEMBL5698`): `Kd = 0.7 nM` (`pChEMBL = 9.15`)
  - `CDK2` (`CHEMBL301`): `IC50 = 1.51–3.58 nM` (`pChEMBL = 8.45–8.82`; `1510–3580 nM` in alternate assay format); `CDK2/cyclin E1` (`CHEMBL1907605`) `EC50 < 100 nM`
  - `TTK` / Mps1 (`CHEMBL3983`): `Kd = 4.2 nM` (`pChEMBL = 8.38`) — mitotic spindle assembly checkpoint kinase; inhibition risks chromosomal instability/aneuploidy
  - `ULK2` (`CHEMBL5435`): `Kd = 5.5 nM` (`pChEMBL = 8.26`) — core autophagy-initiating kinase; inhibition counteracts longevity/autophagy pathways
  - `FLT3` (`CHEMBL1974`): `Kd = 6.5–22.0 nM` (`pChEMBL = 7.66–8.19`) — hematopoietic signaling kinase
  - `CDK9/Cyclin-H` (`CHEMBL4523632`): `IC50 = 280.0 nM` (`pChEMBL = 6.55`)

---

## 5. Human Pharmacokinetics & Unbound Cmax vs. Affinity
- **Oral Bioavailability & Absorption:** Orally active in humans (`Tmax = 2–6 h`, detectable within `0.25–0.5 h`, minimal food effect with `~13%` `Cmax` shift and no significant `AUC` change). Metabolized predominantly hepatically via `CYP3A4` (drug-drug interaction liability). Terminal elimination `t1/2 = 13.8–17.2 h`, supporting BID dosing (`150 mg BID` in Phase 3 LEONARDA-1, `PMID:39820749`; preclinical models in `PMID:32130619`; meta-analysis in `PMID:41703509`).
- **PK Data Gaps:** Exact human absolute oral bioavailability (`%F`), absolute human plasma `Cmax` (ng/mL or µM) at `150 mg BID`, and human plasma protein binding (`fu`) / unbound `Cmax` are not disclosed in the available public records.
- **Exposure-Window Mismatch:** Any clinically relevant systemic exposure engages `Nek10`, `NUAK2`, `CDK4/6`, `CDK2`, `TTK`, `ULK2`, and `FLT3` in the `0.2–6.5 nM` range. No therapeutic window exists to selectively inhibit `EPHX2` without triggering cytostatic and hematopoietic kinase blockade.

---

## 6. Clinical Safety & Longevity Suitability
- **Myelosuppression / Cytotoxicity:** In the Phase 3 LEONARDA-1 trial (`PMID:39820749`, `150 mg BID` + fulvestrant), neutropenia occurred in `46.7%` of patients, with Grade 4 neutropenia in `5.1%` (`0%` febrile neutropenia), requiring clinical dose interruptions/modifications.
- **Mechanism-Based Chronic & Pulse Contraindications:**
  - **Why not `CHRONIC_DAILY_CANDIDATE`:** Chronic daily CDK4/6/2 + FLT3 inhibition causes bone marrow suppression and impairs tissue stem/progenitor cell proliferation, while `ULK2` (`5.5 nM`) and `TTK` (`4.2 nM`) inhibition jeopardize autophagy and mitotic fidelity.
  - **Why not `INTERMITTENT_PULSE_ONLY`:** Unlike senolytic pulsing, `EPHX2` (sEH) inhibition requires sustained enzyme occupancy to maintain anti-inflammatory epoxyeicosatrienoic acid (EET) tone, and pulsing a `4.2 nM` `TTK` mitotic-checkpoint inhibitor with no proven `EPHX2` biochemical potency offers no defensible risk-benefit ratio when selective, well-tolerated sEH inhibitors already exist.