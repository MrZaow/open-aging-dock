# Tier 1 Primary Audit: Dalpiciclib (`CHEMBL4802161`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` geroprotective regimens).
- **Rationale:** Although dalpiciclib exhibits favorable *in silico* binding metrics on human soluble epoxide hydrolase (sEH / `EPHX2`, UniProt `P34913` / `HYES_HUMAN`), it is a potent, systemically cytotoxic/cytostatic **CDK4/6 inhibitor** (`IC50 = 10.0–12.0 nM`) approved in oncology for HR+/HER2- advanced breast cancer. In Phase 3 clinical trials (DAWNA-2, `NCT03966898`, `PMID:37182538`), dalpiciclib caused **Grade 3/4 neutropenia in 86% (259/302)** and **Grade 3/4 leukopenia in 67% (201/302)** of patients, alongside **12% serious adverse events** and **2 treatment-related deaths**. Severe on-target myelosuppression at therapeutic exposures precludes repurposing for healthy-aging or preventive use.

---

## 2. Compound Identity, CAS & Commercial Availability
- **Compound:** Dalpiciclib (`SHR6390`, `CHEMBL4802161`, `PubChem CID:86279927`)
- **CAS Number:** `1637781-04-4` (verified via PubChem)
- **Physicochemical Properties:** MW `446.5 g/mol`, `XLogP = 2.5`, 5 rotatable bonds, `QED = 0.5708`
- **SMILES:** `CC(=O)c1c(C)c2cnc(Nc3ccc(C4CCNCC4)cn3)nc2n(C2CCCC2)c1=O`
- **Commercial / Regulatory Status:** Prescription-only oncology therapeutic (approved by China NMPA on 31 Dec 2021 as dalpiciclib isethionate tablets, `PMID:37063263`; evaluated across Phase 1–3 oncology trials including `NCT05512416`, `NCT06167694`, `NCT05586841`, `NCT05721443`). **Not available OTC** and not a dietary/geroprotective supplement.

---

## 3. Target Novelty & *In Silico* Structural Assessment
- **Target:** Human Soluble Epoxide Hydrolase (`EPHX2` / sEH, `CHEMBL2409`, UniProt `P34913`)
- **PubMed Novelty:** **Novel / Unvalidated (`0` co-citations).** Pre-fetched PubMed novelty query returned `0` results, and literature search confirmed no published biochemical, structural, or pharmacological link between dalpiciclib (`SHR6390`) and `EPHX2`/sEH.
- **Computational Docking & MD Summary:**
  - Consensus docking score: `-12.234 kcal/mol` (`conf1: -12.125 kcal/mol`, `conf2: -12.343 kcal/mol`)
  - Structural novelty vs. known EPHX2 ligands: `max_tanimoto = 0.1818`
  - MD simulation: `STABLE_BINDER` with mean ligand RMSD `0.919 Å` and interaction energy `-45.51 kcal/mol`
  - Binding site footprint: `16` contacts (`3` polar) engaging `ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU428_A`, `LEU499_A`, `MET339_A`, `MET419_A`, `PHE267_A`, and `PHE387_A` (including catalytic triad residues Asp335/Asp496).

---

## 4. ChEMBL Pharmacology & Off-Target Selectivity Risk
Pre-fetched ChEMBL v37 bioactivity data (`4` nM records) confirm extreme primary potency against cell-cycle kinases rather than EPHX2:
- **CDK6 (`CHEMBL2508`):** `IC50 = 10.0 nM` (`pChEMBL = 8.00`)
- **CDK4 (`CHEMBL331`):** `IC50 = 12.0 nM` (`pChEMBL = 7.92`)
- **Unchecked cell/assay records (`CHEMBL612545`):** `IC50 = 13.0 nM` (`pChEMBL = 7.89`) and `IC50 = 18.0 nM` (`pChEMBL = 7.75`)

Because CDK4/6 inhibition at `10–12 nM` directly arrests G1/S cell-cycle progression in rapidly dividing hematopoietic progenitors, any systemic exposure sufficient to engage a secondary target (with unverified experimental `Ki`/`IC50` on `EPHX2`) will unavoidably trigger potent CDK4/6-mediated myelosuppression.

---

## 5. Human Pharmacokinetics, Oral Bioavailability & Exposure
- **Clinical Dosing Regimen:** `150 mg` oral once daily (fasted label, 3 weeks on / 1 week off in 28-day cycles; Phase 1 tested `25–175 mg/day`, `PMID:33845905`, `PMID:35635717`, `PMID:37182538`).
- **Absorption & Bioavailability (`%F`):** Exact human absolute oral bioavailability (`%F`) and plasma protein binding / unbound `Cmax` are **not disclosed** in open PubMed abstracts. However, oral absorption is clinically sufficient to achieve dose-proportional exposure across `50–175 mg` (`PMID:33845905`), with median `Tmax = 3.00 h` (`PMID:37063263`). A high-fat meal increases `Cmax` by `56.9%` and `AUC0-∞` by `37.5%` relative to fasting (`PMID:35635717`).
- **Distribution, Metabolism & Elimination (`PMID:37063263`, `PMID:39050802`):**
  - Terminal plasma `t1/2 ≈ 17.50 h`; blood-to-plasma `AUC0-t` ratio `1.81` (preferential partitioning into blood cells).
  - Primarily cleared hepatically via **CYP3A4** metabolism (`13` metabolites identified) and fecal excretion (`71.93%` in feces, `22.69%` in urine over `312 h`; total recovery `94.63%`).
  - Vulnerable to CYP3A4 drug–drug interactions (both rifampicin and efavirenz reduce exposure, `PMID:39050802`).
- **Unbound `Cmax` vs. Affinity Assessment:** Because neither unbound human plasma `Cmax` nor an experimental `EPHX2` `IC50`/`Ki` is established, target coverage cannot be confirmed, while parent exposure at `150 mg` clearly exceeds the `10–12 nM` CDK4/6 threshold driving Grade 3/4 neutropenia.

---

## 6. Clinical Safety & Toxicity Profile
- **Myelosuppression (Dose-Limiting Class Toxicity):**
  - **Phase 3 DAWNA-2 (`PMID:37182538`, `NCT03966898`):** Grade 3/4 AEs in `90%` (`271/302`) vs. `12%` (`18/153`) placebo; **Grade 3/4 neutropenia `86%` (`259/302`)**, **Grade 3/4 leukopenia `67%` (`201/302`)**, serious AEs `12%` (`36/302`), and **2 treatment-related deaths**.
  - **Phase 3 DAWNA-1 (`PMID:34737452`, `NCT03927456`):** Confirmed significant hematologic toxicity consistent with the CDK4/6 class.
  - **Phase 1 (`PMID:33845905`, `NCT02684266`):** Grade 3/4 AEs in `55.0%` (`22/40`) of patients (neutropenia `52.5%`, leukopenia `35.0%`, thrombocytopenia `5.0%`, hypertension `2.5%`).
- **Hepatic & Cardiac Safety:** Mild/asymptomatic QTc prolongation and transaminase elevations occur (Grade ≥3 AST/ALT elevation `<2%` in DAWNA-2), requiring baseline ECG and liver/HBV screening in clinical practice, alongside standard CDK4/6 reproductive/embryo-fetal toxicity contraindications.

**Conclusion:** Reject dalpiciclib (`CHEMBL4802161`) from EPHX2 aging repurposing prioritization (`REJECTED_CLINICAL_SAFETY`).