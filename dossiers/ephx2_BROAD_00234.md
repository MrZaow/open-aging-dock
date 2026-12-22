# Tier 1 Primary Audit: AGN-195183 (`ephx2_BROAD_00234`) vs. Soluble Epoxide Hydrolase (`EPHX2`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** *(evaluated against `CHRONIC_DAILY_CANDIDATE` vs. `INTERMITTENT_PULSE_ONLY` vs. `REJECTED_CLINICAL_SAFETY`)*
- **Rationale:** Although `AGN-195183` (`CHEMBL107430`) shows favorable *in silico* binding stability to human soluble epoxide hydrolase (`CHEMBL2409`, UniProt `P34913`) and zero prior EPHX2 literature, it is an **unapproved, CYP26-resistant, single-digit nanomolar RARα agonist (`Kd = 3.0 nM`)** (`PMID:12372520`, `PMID:33194741`). Its sole Phase 1 oncology trial (`NCT02749708`) was **`TERMINATED`** and documented retinoid-class toxicities including **Grade 3 hypertriglyceridemia**, fatigue, dyspnea, and edema (`PMID:33194741`). Potent RARα-driven dyslipidemia, teratogenicity, and hematologic perturbation preclude both chronic daily and intermittent geroprotective repurposing for sEH inhibition.

---

## 2. Compound Verification & Commercial Status
| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Primary Name / Aliases** | AGN-195183 (`IRX5183`, `IRX195183`, `NRX195183`, `VTP-195183`) | ChEMBL `CHEMBL107430` |
| **CAS Registry Number** | **`367273-07-2`** | PubChem CID `9867758` |
| **Canonical SMILES** | `CC1(C)CCC(C)(C)c2c1cc(C(=O)Nc1cc(F)c(C(=O)O)c(F)c1)c(O)c2Cl` | ChEMBL `CHEMBL107430` |
| **Physicochemical Profile** | MW `437.87 Da`, XLogP `6.4` (`alogp 5.62`), PSA `86.63 Å²`, QED `0.581`, 1 Ro5 violation | PubChem / ChEMBL |
| **Commercial / OTC Availability** | **Research reagent only** (available via MedChemExpress, TargetMol, InvivoChem); **no FDA/EMA Rx or OTC approval** | Web / ChEMBL (`max_phase = 2.0`, `oral = False` flag in ChEMBL) |

---

## 3. Target Novelty & Computational Binding (`EPHX2` / `CHEMBL2409`)
- **Literature Novelty:** PubMed queries for `AGN-195183` / `IRX5183` / `NRX195183` / `367273-07-2` with `EPHX2` / `sEH` / `epoxide hydrolase` returned **0 publications** (`pubmed_novelty: []`), confirming complete literature novelty for this target.
- **Structural Novelty:** `max_tanimoto = 0.2174` against known `CHEMBL2409` (`P34913`) inhibitors.
- **In Silico Docking & MD:** Consensus docking `-11.253 kcal/mol` (`conf1: -10.89`, `conf2: -11.616 kcal/mol`), `13` contacts (`5` polar) engaging key sEH catalytic pocket residues (`ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU499_A`, `MET339_A`, `MET419_A`, `PHE381_A`, `TRP336_A`, `TRP525_A`). MD trajectory classified as `STABLE_BINDER` (`RMSD mean = 1.488 Å`, interaction energy `-34.23 kcal/mol`).
- **Experimental Gap:** **No biochemical `IC50` or `Ki` against EPHX2 exists**; all sEH activity is purely predicted.

---

## 4. Known ChEMBL Pharmacology & Off-Target Liability
- **Primary Target Engagement:** Potent, selective agonist of **Retinoic Acid Receptor alpha (RARα, `CHEMBL2055`)** with **`Kd = 3.0 nM`** and **`EC50 = 200.0 nM`** (`80.0%` efficacy; `PMID:12372520`, `CHEMBL1134943`).
- **Receptor Selectivity:** >300,000-fold binding selectivity over RARβ (`CHEMBL2008`, `Kd = 1,000,000.0 nM`) and RARγ (`CHEMBL2003`, `Kd = 1,000,000.0 nM`; `EC50` ratio `9836.0`, `PMID:29288071`).
- **Cellular Potency:** Inhibits proliferation/drives differentiation in T47D (`CHEMBL614361`, **`IC50 = 1.4 nM`**) and SK-BR-3 (`CHEMBL613834`, **`IC50 = 11.0 nM`**) breast cancer cells (`PMID:12372520`), and inhibits heterotopic ossification (`PMID:19725108`) and pre-leukemic clonogenicity (`PMID:23228968`).
- **CYP Panel:** Weak inhibition across CYP3A4 (`CHEMBL340`), CYP2D6 (`CHEMBL289`), CYP2C19 (`CHEMBL3622`), CYP2C9 (`CHEMBL3397`), and CYP1A2 (`CHEMBL3356`) with **`IC50 = 25,000.0 nM` (`25 µM`)** (`PMID:29288071`, `CHEMBL4184197`), and designed to resist CYP26 clearance (`PMID:33194741`).
- **Off-Target Conflict:** Achieving sub-µM or nM free exposure to inhibit sEH would **completely saturate RARα (`Kd = 3.0 nM`)**, rendering clean sEH modulation pharmacologically impossible.

---

## 5. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax vs. Affinity
- **Oral Exposure:** Pre-clinical design demonstrated oral bioavailability (`PMID:29288071`), and the Phase 1 clinical study (`NCT02749708`, `PMID:33194741`) administered **50 mg/day and 75 mg/day orally** in 28-day cycles to R/R AML and MDS patients.
- **PK Gaps:** Exact human absolute oral bioavailability (`%F`), mass-balance first-pass extraction, plasma protein binding (`PPB`), and quantitative human unbound `Cmax` are **not publicly disclosed** in `PMID:33194741` or ChEMBL (`CHEMBL107430`).
- **PK/PD Inference:** Oral dosing at 50–75 mg/day produced systemic concentrations high enough to induce *ex vivo* NB4 leukemic blast differentiation and systemic lipid perturbations (`PMID:33194741`), confirming biologically active unbound plasma levels in the **low-nanomolar RARα-saturating range** (`Kd = 3.0 nM`). Without an experimental EPHX2 `IC50`/`Ki`, therapeutic index over RARα cannot be established and is expected to be strongly unfavorable (`< 1`).

---

## 6. Clinical Safety Assessment
- **Human Trial Outcome:** `NCT02749708` (Phase 1, *IRX5183 in Relapsed/Refractory AML, MDS, and CMML*) is **`TERMINATED`**. While formal MTD was not reached in initial cohorts, clinical adverse events included **asymptomatic Grade 3 hypertriglyceridemia, fatigue, dyspnea, and edema** (`PMID:33194741`).
- **Class & Mechanistic Hazards:**
  - **Cardiometabolic contradiction:** Retinoid-induced hypertriglyceridemia directly opposes the cardiovascular/anti-inflammatory goals of sEH (`EPHX2`) inhibition.
  - **Teratogenicity & Developmental Toxicity:** Characteristic of potent systemic RARα agonists.
  - **Hematopoietic Perturbation:** Alters myeloid/hematopoietic stem cell differentiation (`PMID:27412076`, `PMID:23228968`).
  - **Uncharacterized Chronic Safety:** No published hERG/QTc margin, long-term non-oncology DILI, or carcinogenicity clearance.

**Conclusion:** Reject for geroprotective repurposing (`REJECTED_CLINICAL_SAFETY`) due to dominant `3.0 nM` RARα agonism, Grade 3 hypertriglyceridemia and retinoid toxicities in `NCT02749708`, unapproved status, and lack of human `%F`/unbound `Cmax` or experimental EPHX2 potency.