## Tier 1 Primary Audit: BMS-754807 (`rock2_BROAD_00748`)

- **Compound:** BMS-754807 (`CHEMBL575448`, PubChem CID `24785538`, CAS `1001350-96-4`, MW 461.5 Da, XLogP 2.9, QED 0.3758)
- **Evaluated Target:** Rho-associated protein kinase 2 / ROCK2 (`CHEMBL2973`, `UniProt:O75116`)
- **In Silico Docking / MD Score:** Consensus `-10.191 kcal/mol` (`conf1`: `-10.256`, `conf2`: `-10.126`); MD `STABLE_BINDER` (`RMSD = 1.216 A`, interaction `-36.94 kcal/mol`); max Tanimoto `0.215`.
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY`

---

### 1. Target Validation & PubMed Novelty (ROCK2 Disproven Experimentally)
Although in silico docking and MD predict stable binding to ROCK2 (`CHEMBL2973`, `UniProt:O75116`), **BMS-754807 has already been experimentally profiled against ROCK2 and is completely inactive**:
- **Klaeger et al. kinome profiling (`PMID:29191878`, `CHEMBL3991601`):** `ROCK2` (`CHEMBL2973`) `Kd > 30,000 nM` (`> 30 uM`) and `ROCK1` (`CHEMBL3231`) `Kd > 30,000 nM`.
- **Kinase selectivity screen (`PMID:23935097`, `CHEMBL5653615`):** `ROCK2` inhibition = `-10.79%` and `ROCK1` inhibition = `-13.08%`.
- **Aging / Longevity Literature:** No PubMed evidence links BMS-754807 to direct ROCK2 modulation in aging (`pubmed_novelty = 0`). Recent preclinical work focuses on its primary **INSR/IGF-1R** activity, e.g., neuroinflammation/Alzheimer's mouse models (`PMID:42163277`), oncology combinations (dasatinib in lung cancer `PMID:37097369`; CDK4/6 inhibitors `PMID:24986516`), and PET ligand imaging (`PMID:28094184`).

---

### 2. ChEMBL Pharmacology & Off-Target Liability
BMS-754807 is an oncology-grade, ATP-competitive dual **IGF-1R / Insulin Receptor (IR)** inhibitor (`PMID:19778024`, `PMID:19996272`) with multiple potent nanomolar off-targets:
- **Primary On-Targets:** `IGF-1R` (`CHEMBL1957`) `IC50 = 1.8–2.0 nM`; `INSR` (`CHEMBL1981`) `IC50 = 1.7 nM`, `Kd = 20 nM` (`CHEMBL3991601`, `CHEMBL5678800`).
- **Low-nM Kinase Off-Targets:** `c-Met` (`CHEMBL3717`) `IC50 = 5.6 nM`, `Kd = 14 nM`; `TrkA` (`CHEMBL2815`) `IC50 = 7.0–7.4 nM`; `AKT1` (`CHEMBL5859`) `IC50 = 22 nM`; `Aurora A` (`CHEMBL4722`) `Kd = 32.7–76 nM`; `Aurora B` (`CHEMBL2185`) `IC50 = 25 nM`, `Kd = 154 nM`.
- **Broad Cytotoxicity & hERG:** Potent antiproliferative activity across tumor cell lines (e.g., `ES1` `IC50 = 15.9 nM` in `CHEMBL1201861`). hERG (`CHEMBL240`) `IC50 > 10,000 nM`; CYP3A4 (`CHEMBL340`) `IC50 = 7,000 nM` to `>40,000 nM`; CYP2C19 `IC50 = 11,000 nM` (`CHEMBL1154171`).

---

### 3. Pharmacokinetics (%F, PPB, Unbound Cmax vs Affinity)
- **Oral Bioavailability (%F) & Clearance:** Preclinical oral `%F` is low to moderate with species variability (`PMID:19778024`, `CHEMBL1154171`): **6%** in mouse (`CL = 113 mL/min/kg`), **8%** in rhesus monkey (`CL = 41 mL/min/kg`), **30%** in rat (`CL = 20 mL/min/kg`), and **59%** in dog (`CL = 3.5 mL/min/kg`).
- **Plasma Protein Binding (PPB):** Very high in humans, **`PPB = 95.9%–98.5%`** (`fu = 0.015–0.041`, `CHEMBL1154171`), severely restricting unbound free fraction.
- **Human PK & Target Coverage:** In Phase 1 escalation (`NCT00569036`, oral 4–100+ mg QD), median `Tmax` is 2–6 h and `t1/2` is ~4–17 h. Unbound plasma `Cmax` at tolerated clinical oncology doses saturates `IGF-1R`/`INSR` (`~2 nM`), `TrkA` (`7 nM`), and `Met` (`6–14 nM`), but remains **>1,000-fold below** the experimental `ROCK2` `Kd` (`> 30,000 nM`), making selective ROCK2 engagement in vivo impossible.

---

### 4. Clinical Safety, Regulatory & Commercial Availability
- **Clinical Trials (5 total; max Phase 2, none approved):** `NCT00569036` (Phase 1, completed), `NCT00898716` (Phase 1, completed), `NCT00788333` (Phase 1/2, completed), while both `NCT01225172` (Phase 2 breast cancer) and `NCT00908024` (Phase 1/2 + cetuximab) were **TERMINATED**.
- **Endocrine & Systemic Toxicity:** On-target `INSR` blockade causes dose-limiting **hyperglycemia**, hyperinsulinemia, elevated C-peptide, and reactive hypoglycemia (requiring metformin mitigation in clinical protocols). Concurrent inhibition of mitotic (`Aurora A/B`), neurotrophic (`TrkA`), and `Met` kinases introduces unacceptable chronic cytotoxicity, mitotic/teratogenic risk, and endocrine disruption for any non-oncology aging indication.
- **CAS & Availability:** CAS `1001350-96-4` is an unapproved, discontinued clinical oncology candidate available strictly as a research reagent (no OTC or approved prescription status).

---

### Audit Conclusion
**REJECTED_CLINICAL_SAFETY.** BMS-754807 is an experimental false-positive docking hit against ROCK2 (`Kd > 30,000 nM`, `-10.79%` inhibition) and an unapproved multi-kinase oncology agent whose potent `INSR`/`IGF-1R` (`~1.7–2 nM`), `TrkA`, `Met`, and `Aurora A/B` inhibition drives clinical hyperglycemia and cytotoxicity far below any plausible ROCK2-engaging exposure.