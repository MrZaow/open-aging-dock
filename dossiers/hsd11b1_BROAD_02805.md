# Primary Audit: MK-0773 (`BROAD_02805`) vs 11β-HSD1 (`CHEMBL4235`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict**: `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification**: **`REJECTED_CLINICAL_SAFETY`** (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` clinical repurposing)
- **Summary**: MK-0773 (`CHEMBL3221237`, CAS `606101-58-0`, `CID:11950726`) is a discontinued Phase II steroidal 4-azasteroid Selective Androgen Receptor Modulator (SARM) that exhibits strong predicted binding to 11β-HSD1 (`-12.251 kcal/mol`, novel scaffold with max Tanimoto `0.1909`), including contacts at the catalytic residue `SER170_A` and cofactor `NDP501_A`. However, it cannot be safely repurposed clinically due to **reversible liver transaminase elevations (DILI signal)**, **marked HDL-cholesterol suppression**, **blood pressure/hematocrit increases**, **potent nanomolar Androgen Receptor (AR) agonism (`EC50 = 0.65 nM`, `IC50 = 6.6 nM`)**, and **lack of regulatory approval / Phase II discontinuation**.

---

## 2. Structural Docking & Physicochemical Profile
- **Target**: Human 11-beta-hydroxysteroid dehydrogenase 1 (`CHEMBL4235`, UniProt `P28845`)
- **Molecule**: MK-0773 (PF-05314882; `CHEMBL3221237`; `CID:11950726`; CAS `606101-58-0`; `C27H34FN5O2`)
- **Physicochemical Properties**: MW `479.60 g/mol`, ALogP `4.13` (XLogP `4.1`), PSA `90.98 Å²`, HBD `2`, HBA `4`, Rotatable Bonds `3`, Lipinski Ro5 Violations `0`, QED `0.6927`.
- **Docking Metrics**:
  - Consensus affinity: **`-12.251 kcal/mol`** (`conf1`: `-11.23 kcal/mol`; `conf2`: `-13.271 kcal/mol`)
  - Contacts: `14` total, `5` polar
  - Key interacting residues: `SER170_A` (catalytic triad), `NDP501_A` (NADPH cofactor), `THR124_A`, `LEU171_A`, `ALA172_A`, `LEU217_A`, `THR222_A`, `ALA223_A`, `ALA226_A`, `MET233_A`
  - Scaffold novelty: Max Tanimoto `0.1909` (no MD validation performed yet; `md_verdict: null`)

---

## 3. Target Novelty & Off-Target Pharmacology (PubMed & ChEMBL)
- **Novelty for 11β-HSD1 (`CHEMBL4235` / `P28845`)**: **Novel (untested in public bioassays/literature)**. Cross-querying EuropePMC/PubMed and ChEMBL (`CHEMBL3221237`) confirms **0 published studies or ChEMBL bioassays** testing MK-0773 against 11β-HSD1. Docking engagement of a steroidal 4-azasteroid scaffold in the steroid-binding pocket near `SER170_A` and `NDP501_A` is structurally plausible, though experimentally unverified (`IC50`/`Ki` unknown).
- **Primary Off-Target Liability — Androgen Receptor (`CHEMBL1871`)**:
  - MK-0773 was rationally developed by Merck as a partial-agonist 4-azasteroid SARM (`PMID: 20356837`).
  - ChEMBL data for `CHEMBL3221237` on `CHEMBL1871`: functional **`EC50 = 0.65 nM`** (`CHEMBL5126525`) and binding **`IC50 = 6.6 nM`** (`CHEMBL5137058`; also `EC50 = 144.0 nM` and `IC50 = 196.0 nM` in `CHEMBL3217624`).
  - Other ChEMBL screening data show negligible activity against HDAC6 (`CHEMBL1865`, `-0.34%` to `-0.8%` inhibition) and SARS-CoV-2 targets (`CHEMBL4303835`, `10.67%`).
  - Because AR activation occurs at picomolar-to-low-nanomolar concentrations, any systemic exposure intended for 11β-HSD1 modulation would cause profound endocrine SARM pharmacology.

---

## 4. Oral Bioavailability, Clinical PK & Dose Realism
- **Clinical Dosing**: Evaluated orally in humans across three completed trials: Phase I in postmenopausal women (`NCT01011725`), Phase I in healthy older men (`NCT01017458`), and a 6-month Phase IIa RCT in 170 women ≥65 years with sarcopenia at **`50 mg b.i.d.` (100 mg/day)** (`NCT00529659`, `PMID: 23732550`).
- **Oral Bioavailability (`%F`) & Metabolism**: Formulated for oral delivery with favorable Lipinski properties (`0` Ro5 violations), though as a 4-azasteroid it undergoes phase-I hepatic metabolism in human liver microsomes.
- **PK / Affinity Gap**: Exact human `%F`, `t1/2`, `AUC`, and unbound plasma `Cmax` values from Merck's Phase I/II studies remain proprietary/unpublished (`PMID: 23732550` omits numeric PK parameters), and 11β-HSD1 `IC50`/`Ki` is unmeasured. Thus, target engagement ratio (`Cmax,u / IC50`) at the clinical 50 mg b.i.d. dose cannot be quantitatively verified.

---

## 5. Clinical Safety & Regulatory Discontinuation
- **Hepatic Toxicity (DILI Signal)**: In `NCT00529659` (`PMID: 23732550`), more participants receiving MK-0773 (50 mg b.i.d.) experienced **elevated serum liver transaminases (ALT/AST)** vs. placebo; elevations were transient and resolved after discontinuation. Hepatotoxicity (DILI) is a recognized clinical liability across non-approved SARMs (`PMID: 37218811`).
- **Cardiovascular & Endocrine Liabilities**: Clinical development was **discontinued** after Phase II because LBM gains (`p < 0.001`) failed to improve muscle strength (`p = 0.269`) or physical function, and safety monitoring documented **marked HDL-cholesterol reduction**, modest blood pressure elevations, and small hematocrit increases.
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`** — unacceptable risk-benefit ratio for chronic aging/metabolic 11β-HSD1 inhibition due to transaminase elevation, dyslipidemia (HDL suppression), and potent `0.65 nM` AR agonism. (If pursued solely as a medicinal chemistry starting point, structural optimization would be required to abolish AR agonism and hepatotoxicity while confirming biochemical `IC50` against `P28845`.)

---

## 6. Commercial & OTC Availability
- **CAS**: `606101-58-0`
- **Status**: Discontinued investigational drug; **not FDA/EMA-approved**, **not available OTC or as a cheap generic**, and illegal to obtain as an unapproved SARM for personal use (`PMID: 37218811`). Available only in milligram quantities as a research tool compound from specialty chemical suppliers (e.g., MedChemExpress, ProbeChem, BioCrick).