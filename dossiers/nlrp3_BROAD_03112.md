# Scientific Audit Dossier: nlrp3_BROAD_03112 (`NVP-BEZ235` / `dactolisib`)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `NVP-BEZ235` (`dactolisib`, `RTB101`, `BROAD_03112` -> parent `CHEMBL1879463` / tosylate salt `CHEMBL3039506`) | Phase: `Phase 3` (`BroadHub`)  
**SMILES:** `Cn1c(=O)n(-c2ccc(C(C)(C)C#N)cc2)c2c3cc(-c4cnc5ccccc5c4)ccc3ncc21` | **InChIKey (parent):** `JOGKUKXHTYWRGZ-UHFFFAOYSA-N` | **PubChem CID:** `11977753` (salt `49803145`)  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`NVP-BEZ235` (`dactolisib`, `CHEMBL1879463`, `max_phase = 3.0`) beats the NLRP3 Vina cutoff (`-9.24 kcal/mol`) at **`-11.14 kcal/mol`** (`7ALV`: **`-11.612`**, `7PZC`: **`-10.668`**, `9` contacts / `3` polar; `MD = null`). However, literature and ChEMBL audit show **zero direct NLRP3 binding or ATPase inhibition data** (`1,399` ChEMBL records). Instead, dactolisib is a **picomolar-to-low-nanomolar pan-Class I PI3K / mTOR / DNA-PK / ATM / ATR oncology kinase inhibitor** (`DNA-PK IC50 = 0.8–2.0 nM`, `PI3Kalpha 4.0 nM`, `mTOR 5.0–21.0 nM`, `ATM 7.0 nM`, `ATR 21.0 nM`) with **`2.5–10 nM` pan-cancer cytotoxicity**, poor solubility (`19 µM`), high lipophilicity (`ALogP = 5.89`, `LogD = 6.44`), and **multiple oncology Phase 1/2 clinical trial terminations due to severe toxicities** (`NCT01453595`, `NCT01495247`). Even though ultra-low-dose `RTB101` (`10 mg` QD) was tolerated for 16 weeks in elderly RTI trials (`PMID 29997249`, `33977284`), it missed its Phase 3 primary endpoint (`NCT04668352`, `OR = 1.07, p = 0.65`) and acts via TORC1 rather than direct NLRP3 inhibition. **REJECTED_CLINICAL_SAFETY** is assigned due to unacceptable DNA-repair/PI3K/cytotoxic liabilities for direct NLRP3 chronic anti-aging dosing.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL1879463` parent; `CHEMBL3039506` tosylate carries `2` sulfonic-acid salt alerts):
- **Formula / MW:** `C30H23N5O` / `469.55 Da` (`36` heavy atoms; `max_tanimoto = 0.1765` vs. known NLRP3 actives).
- **Drug-Likeness & Polarity:** `QED = 0.3236` (`0.32` ChEMBL weighted), `ALogP = 5.89` (`1` Ro5 violation), `PSA = 76.50 Å²`, `HBD = 0`, `HBA = 6`, `RTB = 3`, `6` aromatic rings, `0` alerts on parent free base.
- **PK & Solubility (`CHEMBL3286093`, `CHEMBL4390691`):** `LogD = 6.44`, aqueous solubility `19,000 nM` (`19 µM`, `11.3 µg/mL` in `PMID 21882832`), `T1/2 = 1.88 h`, high clearance (`CL = 72.5 mL/min/kg`), `F = 37.82%`.

---

## 3. ChEMBL, ClinicalTrials.gov & Literature Evidence
- **Potent Pan-PIKK / PI3K / mTOR Pharmacology (`CHEMBL1879463`, `1,399` rows):**
  - `DNA-PK` (`CHEMBL3142`): `IC50 = 0.8–2.0 nM` (`PMID 37438997`, `39007759`); `ATM` (`CHEMBL3797`): `IC50 = 7.0 nM` (`PMID 26632965`, `37438997`); `ATR` (`CHEMBL5024`): `IC50 = 21.0 nM` (`PMID 37438997`).
  - `mTOR` (`CHEMBL2842`): `IC50 = 5.0–89.0 nM` (`<10 nM`, `PMID 23063403`).
  - `PI3Kalpha` (`CHEMBL4005`): `IC50 = 4.0–54.0 nM`; `PI3Kgamma` (`CHEMBL3267`): `5.0–100.0 nM`; `PI3Kdelta` (`CHEMBL3130`): `5.0–164.0 nM`; `PI3Kbeta` (`CHEMBL3145`): `<10–399 nM` (`PMID 23063403`, `26321603`, `35500094`).
  - **Potent Cytotoxicity:** `GI50 = 2.45–13.49 nM` (`MCF7 6.92 nM`, `MDA-MB-231 8.13 nM`, `PMID 22336246`), `NCI-H720 IC50 = 3.57 nM`, `HN 5.96 nM`, `TYK-nu 9.94 nM`, `U2OS 29.5 nM` (`CHEMBL1201861`), `HepG2 100 nM` (`CHEMBL5303711`).
  - **0 direct NLRP3 records** in ChEMBL (`0/2,135` active PubChem assays).
- **ClinicalTrials.gov (`27` trials for `dactolisib`, `4` for `RTB101`):**
  - **Oncology Terminations / Toxicity:** `NCT01453595` **TERMINATED** (*"number of toxicities seen and difficulty with patient retention"*), `NCT01495247` **TERMINATED** (failed to establish MTD/RP2D), `NCT01628913` **TERMINATED** (no PFS gain vs. everolimus), `NCT01856101` **TERMINATED** (Novartis halted marketing), `NCT01508104` **TERMINATED**, `NCT01288092` & `NCT01690871` **WITHDRAWN**.
  - **Elderly `RTB101` Trials:** `NCT03373903` (Phase 2b) and `NCT04668352` (Phase 3, `n = 1,024`, `PMID 33977284`) showed low-dose (`10 mg` QD) TORC1 safety over 16 weeks but failed the Phase 3 primary endpoint (`OR = 1.07, p = 0.65`); `NCT04409327` **TERMINATED** and `NCT04139915` **WITHDRAWN**.

---

## 4. NLRP3 Pocket Engagement & Geriatric Safety Verdict
- **Docking:** Consensus **`-11.14 kcal/mol`** (`9` contacts / `3` polar: `ALA227_A`, `ALA228_A`, `ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`, `GLY226_A`, `ILE411_A`, `LEU628_A`, `PHE410_A`; `MD = null`).
- **Safety Verdict:** **REJECTED_CLINICAL_SAFETY.** Single-digit nanomolar inhibition of `DNA-PK` (`0.8 nM`), `ATM` (`7 nM`), `ATR` (`21 nM`), `PI3Kalpha/gamma/delta` (`4–5 nM`), and `mTOR` (`5 nM`) plus `2.5–10 nM` cytotoxicity, `LogD = 6.44`, and clinical oncology dose-limiting toxicities (`NCT01453595`) disqualify `NVP-BEZ235` as a safe direct NLRP3 geroprotective lead.