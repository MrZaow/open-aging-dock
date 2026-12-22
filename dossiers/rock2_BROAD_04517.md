## 1. Executive Summary & Regimen Classification
- **Candidate**: **Tucidinostat** (chidamide, HBI-8000; `CHEMBL3621988`, PubChem `CID:12136798`, CAS `743438-44-0` / `1616493-44-7`)
- **Target**: **Rho-associated protein kinase 2 (ROCK2)** (`CHEMBL2973`, UniProt `O75116`)
- **Audit Verdict**: **`REJECTED_CLINICAL_SAFETY`**
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging intervention due to oncology-grade myelosuppression, QTc prolongation, and potent class I HDAC1/2/3 off-target epigenetic toxicity).

---

## 2. Structural & Computational Profile (ROCK2)
- **Physicochemical Properties**: MW `390.4`, XLogP `2.3`, Rotatable Bonds `6`, QED `0.444`, canonical SMILES `Nc1cc(F)ccc1NC(=O)c1ccc(CNC(=O)/C=C/c2cccnc2)cc1`.
- **Docking & Novelty**: Consensus score `-9.913 kcal/mol` (`conf1: -10.261 kcal/mol`, `conf2: -9.566 kcal/mol`), `14` contacts (`3` polar) engaging `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA119_A`, `LYS121_A`, `GLU170_A`, `ASP218_A`, `LEU221_A`, and `ASP232_A`. `max_tanimoto = 0.2593` against known ROCK2 inhibitors indicates a distinct benzamide scaffold (`md_verdict: null` — no MD validation yet).
- **PubMed Novelty vs ROCK2**: A PubMed search for `(chidamide OR tucidinostat) AND (ROCK2 OR Rho-associated)` returned only 1 incidental record (`PMID:37926762`, Hu et al., *Daru* 2024, studying m6A/GNAS-AS1 and glycolysis in AML rather than ROCK2 inhibition), and `CHEMBL3621988` has no recorded ROCK2 bioactivity. Potential ROCK2 engagement is therefore **novel and experimentally unvalidated**.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Primary Mechanism**: Tucidinostat is a clinically approved, subtype-selective benzamide **histone deacetylase (HDAC) inhibitor** (`CHEMBL3621988`, max clinical phase `3.0` in ChEMBL; approved in Asia for PTCL, HR+/HER2- breast cancer, and DLBCL).
- **Confirmed ChEMBL Potency**:
  - **HDAC1 (`CHEMBL325`)**: `IC50 = 112.0–130.0 nM`
  - **HDAC2 (`CHEMBL1937`)**: `IC50 = 110.0 nM`
  - **HDAC3 / NCoR2 (`CHEMBL2111363`)**: `IC50 = 330.0 nM`
- **Selectivity Hazard**: Any putative ROCK2 binding would occur alongside nanomolar epigenetic suppression of class I HDACs (HDAC1/2/3) and HDAC10, driving widespread chromatin remodeling, cell-cycle arrest, and marrow suppression rather than clean ROCK2 modulation.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax
- **Clinical Oncology Regimen**: **30 mg or 40 mg orally twice weekly (BIW)** (spaced 3–4 days apart).
- **Oral Bioavailability (`%F`) & Absorption**: Absolute `%F` is formally **unknown** in regulatory labeling, though orally bioavailable with **non-linear (saturable) absorption** across 25–50 mg and a major **food effect** (~140% increase in `AUC0-last` after a ~600 kcal meal vs fasted). Metabolized hepatically via CYP3A4 and amide hydrolysis; excreted mainly in urine (~67.6%) and feces (~12.6%).
- **Plasma Exposure at 30 mg Oral Dose**:
  - **Total `Cmax`**: **~199–210 ng/mL** (`~510–538 nM` at MW `390.4`), `Tmax ~2 h` (range 1–5 h), terminal `t1/2 ~15–18 h` (range 11–21 h), ~1.8-fold trough accumulation by the 8th BIW dose.
  - **Plasma Protein Binding (PPB)**: **89.1%–99.3%** (`fu = 0.007–0.109`).
  - **Unbound `Cmax`**: **~3.6–58.6 nM**. Even at the upper unbound `Cmax` (~59 nM), systemic exposure approaches HDAC1/2 `IC50` (`110–130 nM`) and produces dose-limiting clinical toxicity, leaving no safe therapeutic window for chronic or pulse ROCK2 geroprotection.

---

## 5. Clinical Safety & Regulatory / Commercial Status
- **Hematologic Toxicity (Dose-Limiting)**: Monotherapy and combination trials (`NCT05438706`, `NCT05572983`, `NCT05586841`, `NCT06739395`, `NCT02733380`) consistently report severe bone marrow suppression:
  - **Thrombocytopenia**: all-grade `26%–>50%`, **Grade ≥3 in `22%–55%`** of monotherapy patients.
  - **Neutropenia / Leukopenia**: all-grade `30%–60%`, **Grade ≥3 in `11%–38%`**.
  - **Anemia**: all-grade `25%–50%`.
- **Cardiac & Systemic Toxicity**:
  - **QTc interval prolongation**: observed in **~13%** of clinical trial patients, requiring baseline and periodic ECG monitoring.
  - **Other AEs**: fatigue/asthenia (up to `~35%`), GI toxicity (nausea, vomiting, diarrhea, anorexia), and transient liver aminotransferase elevations.
- **CAS & Commercial Availability**: CAS **`743438-44-0`** (free base) / **`1616493-44-7`**. **Prescription-only antineoplastic agent** (not OTC, not a dietary supplement). Disqualified for non-oncology aging repurposing.