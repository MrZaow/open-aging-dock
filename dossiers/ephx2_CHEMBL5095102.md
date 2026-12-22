# Tier 1 Primary Audit: Inixaciclib (`CHEMBL5095102`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (Ineligible for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)
- **Primary Rationale:** Inixaciclib (NUV-422; `CAS 2370913-42-9`) is a discontinued, FDA clinical-hold oncology drug candidate terminated in Phase 1 (`NCT04541225`) due to unpredictable **uveitis**, alongside potent `1–73 nM` pan-CDK (CDK6/4/2/5/9/1) cell-cycle and transcriptional cytotoxicity.

---

## 2. Compound Identity & Commercial / Regulatory Status
- **Name / Synonyms:** Inixaciclib (INN), NUV-422
- **ChEMBL ID:** `CHEMBL5095102` | **PubChem CID:** `139390026` | **CAS:** `2370913-42-9`
- **Physicochemical Properties:** `MW = 480.6 g/mol`, `XLogP = 4.5`, Rotatable Bonds = `5`, `QED = 0.5527`
- **SMILES:** `CC(C)N1CCOc2c(F)cc(-c3nc(Nc4ccc(C5CCN(C)CC5)cn4)ncc3F)cc21`
- **Commercial / OTC Availability:** **Not approved, not OTC.** Discontinued investigational oncology agent (Nuvation Bio); available strictly as a preclinical research reagent (e.g., SelleckChem, MedChemExpress).

---

## 3. Target & Novelty Assessment (`EPHX2` / `UniProt:P34913`)
- **Target:** Human soluble epoxide hydrolase (`EPHX2`, `CHEMBL2409`, `UniProt:P34913` / `HYES_HUMAN`).
- **Docking & Structural Metrics:** Consensus score `-11.835 kcal/mol` (`conf1 = -11.72`, `conf2 = -11.951 kcal/mol`), `17` contacts (`4` polar) spanning `ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU499_A`, `LYS495_A`, `MET419_A`, `MET503_A`, `PHE381_A`, `PHE497_A`. `max_tanimoto = 0.1579` (chemically distant from known sEH ligands); `md_verdict = null`.
- **PubMed Novelty:** Querying PubMed (`NUV-422 OR inixaciclib` and `(EPHX2 OR "soluble epoxide hydrolase") AND (inixaciclib OR NUV-422)`) returned **0 PMIDs** (novel in silico docking hit with zero experimental validation against `EPHX2` or aging).

---

## 4. ChEMBL Pharmacology & Off-Target Cytotoxicity
Pre-fetched ChEMBL biochemical assays (`9` records) demonstrate high-affinity, multi-CDK inhibition incompatible with selective sEH modulation:
- **CDK6 (`CHEMBL2508`):** `IC50 = 1.0 nM` (`pChEMBL = 9.00`)
- **CDK4 (`CHEMBL331`):** `IC50 = 2.0 nM` (`pChEMBL = 8.70`)
- **CDK2/Cyclin A2 (`CHEMBL3038469`):** `IC50 = 7.0 nM` (`pChEMBL = 8.15`)
- **CDK5/CDK5R1 (`CHEMBL1907600`):** `IC50 = 27.0 nM` (`pChEMBL = 7.57`)
- **CDK9/Cyclin K (`CHEMBL3038475`):** `IC50 = 41.0 nM` (`pChEMBL = 7.39`)
- **CDK1/Cyclin B (`CHEMBL6066545`):** `IC50 = 73.0 nM` (`pChEMBL = 7.14`)
- **CSF1R (`CHEMBL1844`):** `IC50 = 353.0 nM` (`pChEMBL = 6.45`)
- **PI3K delta (`CHEMBL3130`):** `IC50 > 50,000 nM`

Inhibition of CDK2/4/6 at `1–7 nM` arrests G1/S progression in proliferating normal tissues (hematopoietic/mucosal), while `41 nM` CDK9 and `73 nM` CDK1 inhibition introduces transcriptional and mitotic toxicity risks.

---

## 5. Human Pharmacokinetics & Clinical Safety
- **PK / Oral Bioavailability (`%F` & `Cmax`):** Developed as an oral, BBB-penetrant small molecule, but quantitative human `%F`, first-pass metabolism, and unbound plasma `Cmax` were never published because clinical trials terminated prematurely during Phase 1 dose escalation. Regardless, any systemic exposure achieving putative sEH occupancy would far exceed the `1–7 nM` CDK4/6/2 `IC50` window.
- **Clinical Trials & Safety Termination:**
  - `NCT04541225` (Phase 1 dose-escalation in high-grade gliomas/solid tumors, actual enrollment `n = 74`): **TERMINATED** (`whyStopped: "Sponsor decision"`).
  - `NCT05191004` (combination with fulvestrant in HR+/HER2- breast cancer): **WITHDRAWN**.
  - `NCT05191017` (combination with enzalutamide in mCRPC): **WITHDRAWN**.
  - **Safety Signal:** In August 2022, following U.S. FDA partial and full clinical holds, Nuvation Bio discontinued the entire NUV-422 program after **uveitis** emerged in multiple patients with an unpredictable, poorly understood etiology that precluded safe mitigation.

---

## 6. Final Determination
Despite a strong in silico docking score (`-11.835 kcal/mol`) against `EPHX2` (`UniProt:P34913`), **inixaciclib (`CHEMBL5095102`)** is **rejected for clinical safety** (`REJECTED_CLINICAL_SAFETY`): it has no validated sEH activity, carries `1–73 nM` pan-CDK cytostatic/cytotoxic off-targets, lacks published human PK/bioavailability data, and was terminated under FDA clinical hold due to unexplained clinical uveitis.