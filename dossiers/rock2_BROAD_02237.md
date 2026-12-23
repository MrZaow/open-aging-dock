# OpenAgingLab Tier 1 Primary Audit: Indacaterol (`BROAD_02237`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(for systemic anti-aging/ROCK2 repurposing due to negligible oral bioavailability, ~4,000-fold PK gap, and dose-limiting $\beta_2/\beta_1$-adrenergic agonist toxicity upon systemic dose escalation; note that indacaterol is an FDA-approved chronic once-daily **inhaled** COPD drug with clean thorough-QT safety at approved 75–600 µg inhaled doses, while ROCK2 biochemical inhibition and MD stability remain unverified).*
- **Compound:** Indacaterol (`CHEMBL1095777` free base; `CHEMBL1789842` maleate salt; PubChem `CID 6918554`; CAS `312753-06-3`; MW `392.5` g/mol; XLogP `3.3`; QED `0.5192`; Rotatable bonds `6`).
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **Commercial / Regulatory Status:** Prescription-only (`Rx`, non-OTC) inhaled ultra-long-acting $\beta_2$-agonist (LABA; Arcapta Neohaler / Onbrez Breezhaler; ChEMBL Max Phase `4.0`, `oral: False`).

---

## 2. Docking & Structural Novelty
- **In Silico Pose:** Consensus score `-10.006 kcal/mol` (`conf1: -9.95`, `conf2: -10.063`), `20` total contacts (`3` polar) across `ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, ILE98_A, LEU122_A`.
- **Scaffold Novelty:** `max_tanimoto = 0.1778` relative to known `CHEMBL2973` ligands, indicating a structurally distinct chemotype.
- **MD Validation:** Missing (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).
- **Literature & ChEMBL Novelty:**
  - ChEMBL lists `0` experimental bioactivity records for `CHEMBL1095777` against `CHEMBL2973` (out of `1,278` total activity records).
  - EuropePMC title/abstract queries for `indacaterol` + (`ROCK2` / `Rho kinase` / `Rho-associated`) yield only `1` review (`PMID:24247039`, 2014), which discusses bronchodilator classes separately without testing indacaterol against ROCK2. The ROCK2 repurposing hypothesis is therefore **novel but completely unvalidated biochemically**.

---

## 3. ChEMBL Pharmacology & Off-Target Dominance
Indacaterol exhibits nanomolar potency at adrenergic receptors, which strongly constrains systemic repurposing:
- **Primary Target ($\beta_2$-adrenergic receptor, `CHEMBL210` / `CHEMBL5414`):** `EC50 = 1.5–15.85 nM`, `Ki = 20.6–76.0 nM` (`CHEMBL210`, intrinsic activity `0.9`, efficacy `75–91%`); `IC50 = 7.9 nM` (`CHEMBL5414`).
- **Secondary Off-Targets:** $\beta_1$-adrenergic receptor (`CHEMBL213`, `Ki = 91.0–91.4 nM`, `IC50 = 316.23 nM`) and $D_3$ dopamine receptor (`CHEMBL234`, `Ki = 1048.0 nM`).
- **Clinical Precedent:** All sampled trials (`NCT00396604`, `NCT01682863`, `NCT00624286`, `NCT02634983`, `NCT02552160`) investigate inhaled COPD/airway pharmacology rather than systemic kinase modulation.

---

## 4. Pharmacokinetics: Oral %F, Unbound $C_{max}$ vs. Predicted Affinity
- **Route & Bioavailability:** Indacaterol is formulated exclusively for **oral inhalation** (`oral: False` in ChEMBL). Absolute bioavailability following inhalation is **43–45%** (reflecting rapid pulmonary absorption plus a minor intestinal fraction), whereas **direct oral bioavailability is negligible** due to extensive first-pass metabolism via **UGT1A1** and **CYP3A4** (FDA prescribing information; `PMID:33035700`, `PMID:21184620`).
- **Systemic Exposure & Protein Binding:**
  - At the approved `75 µg` once-daily inhaled dose (steady state, days `12–15`, accumulation `2.9–3.8x`, $T_{max} \approx 15\text{ min}$, $t_{1/2} \approx 40–56\text{ h}$), total plasma $C_{max}$ is **`~100 pg/mL`** ($\approx 0.255\text{ nM}$ at MW `392.5`).
  - Human plasma protein binding is high: `95.1–96.2%` (`CHEMBL613652` PPB `95.1%`, `Fu = 0.043`; albumin binding `95.7%`, `CHEMBL3253`).
  - **Unbound Plasma $C_{max}$:** $0.255\text{ nM} \times 0.043 \approx \mathbf{0.011\text{ nM}}$ (`~11 pM`).
- **Exposure–Affinity Mismatch:** Even assuming the docking score (`-10.006 kcal/mol`) translates to an optimistic $K_d \sim 45\text{ nM}$ (typically weaker in vitro), systemic unbound $C_{max}$ (`~0.011 nM`) is **>4,000-fold below** putative ROCK2 engagement, while already approaching/engaging $\beta_2$-AR (`EC50 = 1.5–15.85 nM`, `Ki = 20.6 nM`) locally and systemically. Escalating systemic doses to reach $\ge 50\text{ nM}$ unbound exposure would trigger severe $\beta_2$/$\beta_1$-adrenergic toxicity (tachycardia, hypokalemia, arrhythmias) before meaningful systemic ROCK2 occupancy is achieved.

---

## 5. Clinical Safety Profile
- **Cardiac / QT Safety:** A dedicated ICH E14 thorough QT/QTc study (`PMID:21615886`) and pooled COPD safety analyses (`PMID:22003293`, `PMID:21227674`, $N = 4,635$) demonstrated no clinically significant QTc prolongation or excess major cardio-/cerebrovascular events at inhaled doses up to `600 µg` once daily.
- **Regulatory Warnings:** ChEMBL records `black_box_warning = 0`; the FDA removed the LABA class Boxed Warning for asthma-related death from Arcapta Neohaler in May 2019, though monotherapy in asthma remains contraindicated/warned against alongside standard $\beta_2$-agonist systemic warnings (hypokalemia, tachycardia, hyperglycemia, paradoxical bronchospasm). A recent FAERS pharmacovigilance analysis also notes drug-related pulmonary fibrosis signals (`PMID:42260802`) requiring cautious context in chronic lung cohorts.

---

## 6. Recommended Next Steps (Go/No-Go)
1. **Do NOT advance for systemic/oral ROCK2 repurposing** (`REJECTED_CLINICAL_SAFETY` for systemic dose escalation; negligible oral %F and `~0.011 nM` unbound $C_{max}$).
2. If local pulmonary/airway ROCK2 co-engagement is of interest, run **100 ns MD simulation** plus a **biochemical human ROCK2 (`O75116`) kinase $IC_{50}/K_i$ assay** (up to `10 µM`) before any further investment.