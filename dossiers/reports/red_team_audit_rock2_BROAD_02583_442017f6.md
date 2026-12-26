<!-- task_key=red_team_audit:rock2_BROAD_02583 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit Summary: Lumacaftor (`BROAD_02583`) on ROCK2

**Audit Verdict:** `DOWNGRADE_RISK` (Challenge to `prior_verdict = UNCERTAIN_NEEDS_DATA`)  
**Recommendation:** **Halt further GPU MD compute and deprioritize from ROCK2 biochemical screening.** While ROCK2 modulation by lumacaftor is computationally novel, unstable MD (`MARGINAL_BINDER`, mean RMSD `3.535 Å`), 99% plasma protein binding (`Cmax,u ≈ 553 nM` only at maximal 800 mg/day CF dosing), strong PXR/CYP3A induction (`AC50 = 200 nM`), DILI risk, clinical blood pressure elevation, and orphan-drug access barriers disqualify it as a chronic geroprotective candidate.

---

### 1. Structural & PubMed/ChEMBL Novelty Challenge
* **Identity Verified:** Lumacaftor (`VX-809`, `CHEMBL2103870`, PubChem CID `16678941`, CAS `936727-05-8`, MW `452.41`, `C24H18F2N2O5`, XLogP `4.4`, PSA `97.75 Å²`, pKa `4.2`).
* **Literature & Bioactivity Novelty:** Zero hits in both pre-fetched `pubmed_novelty` and direct NCBI PubMed query for `(lumacaftor OR VX-809) AND (ROCK2 OR ROCK1 OR "Rho-associated" OR kinome)`. Direct ChEMBL API inspection (`133` bioactivity records for `CHEMBL2103870`) confirms **zero ROCK2/ROCK1 or protein kinase assays**. Verified primary activity is CFTR (`CHEMBL4051`, `EC50 = 80 nM`).
* **Computational Red Flag:** The `-11.008 kcal/mol` consensus docking score is contradicted by `MARGINAL_BINDER` MD behavior (`3.535 Å` mean RMSD). Lumacaftor carries a carboxylic acid (`pKa 4.2`, anionic at physiological pH) and lacks a canonical ATP-hinge kinase-inhibitor pharmacophore, making `-11.008 kcal/mol` likely an electrostatic/induced-fit docking false positive rather than durable hinge binding.

---

### 2. Oral Bioavailability, Delivery & Unbound Plasma Cmax Realism
* **Absorption & Delivery:** Absolute human oral `%F` is undetermined (no IV formulation on FDA Orkambi label); ChEMBL ADMET records report `F = 30–50%`, `Papp = 25 × 10^-6 cm/s`, and aqueous solubility `126 µM`. Taking lumacaftor with fat-containing food roughly doubles systemic exposure (~2×).
* **High Protein Binding vs. Clinical Exposure:** Per FDA prescribing information for Orkambi (`lumacaftor 400 mg q12h / ivacaftor 250 mg q12h`), steady-state total plasma `Cmax` is **`25.0 ± 7.96 µg/mL` (`~55.3 µM`)** (`AUC0-12h = 198 µg·h/mL`, `t1/2 = 25.2 h`, `Tmax ≈ 4 h`). However, lumacaftor is **~99% bound to plasma proteins** (primarily albumin, `fu ≈ 0.01`), yielding an **unbound steady-state `Cmax,u` of only `~0.25 µg/mL` (`~553 nM`)**—and achieving even `~0.55 µM` unbound requires `800 mg/day` chronic dosing.
* **PK vs. Potency Gap:** Any realistic non-CF/lower dose would yield `<100–200 nM` unbound plasma exposure, while lumacaftor's documented off-target interactions in ChEMBL occur mostly in the `5.8–32 µM` range (`CYP2C8 IC50 = 12 µM`, `PDE4D AC50 = 15 µM`, `Adenosine A3 AC50 = 15 µM`, `Alpha-1A AC50 = 25 µM`, `CYP2C9 IC50 = 32 µM`), except potent PXR activation (`CHEMBL3401`, `AC50 = 200 nM` in one assay, `5.8 µM` in another). Furthermore, anionic charge + PSA `97.75 Å²` + 99% albumin binding restrict free CNS/BBB penetration.

---

### 3. Regimen & Clinical Safety Fit
* **Classification:** **`REJECTED_CLINICAL_SAFETY`** for chronic daily anti-aging use (and unsuitable for intermittent pulse dosing).
* **DILI / Hepatotoxicity:** FDA/EMA labels flag transaminase (ALT/AST) and bilirubin elevations plus worsening hepatic function in patients with advanced liver disease, requiring baseline and periodic LFT monitoring (`NCT01888393`, `PMID 42031572`).
* **Severe DDI Liability (PXR / Strong CYP3A Induction):** Lumacaftor is a potent PXR (`NR1I2`, `CHEMBL3401`, `AC50 = 200 nM`) and **strong CYP3A inducer** (confirmed clinically in `NCT01768663`), reducing exposure of hormonal contraceptives, immunosuppressants, and numerous aging/cardiovascular co-medications.
* **Counter-Therapeutic Vascular & Pulmonary Signals:** Clinical Orkambi data report **elevated blood pressure** requiring periodic BP monitoring—directly opposing expected vasodilatory/vascular-protective benefits of ROCK2 inhibition—alongside **initiation-phase respiratory adverse events** (dyspnea, chest discomfort, bronchospasm, especially with reduced baseline lung function).
* **hERG Check:** Clean in ChEMBL (`KCNH2 / CHEMBL240 AC50 > 30,000 nM`), so cardiac liability is driven by BP elevation and DDIs rather than hERG block.

---

### 4. Lab & Commercial Access
* **CAS & Research Vendors:** CAS `936727-05-8` is widely available as a research-grade reagent (`≥98%`) from Sigma-Aldrich, MedChemExpress, and Cayman Chemical.
* **Clinical / OTC Access:** **No OTC or cheap generic access.** Lumacaftor is only approved as a prescription orphan combination (**Orkambi**, Vertex Pharmaceuticals, wholesale cost `>$250,000/year`), with no approved monotherapy or low-cost generic pathway for repurposing.

---

### Final Challenge to `prior_verdict`
Rather than holding in `UNCERTAIN_NEEDS_DATA` for biochemical `IC50` verification or additional GPU MD, lumacaftor should be **downgraded (`DOWNGRADE_RISK`)**: MD instability (`3.535 Å`), `99%` PPB (`Cmax,u ≈ 553 nM` only at `800 mg/day`), `200 nM` PXR/strong CYP3A induction, DILI risk, clinical hypertension, initiation bronchospasm, and `>$250k/yr` combination-only Rx status create an insurmountable translational barrier.