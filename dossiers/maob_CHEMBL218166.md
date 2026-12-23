## Tier 1 Primary Audit: Bifeprunox (`CHEMBL218166`) on MAO-B (`CHEMBL2039`)

### 1. Executive Summary & Verdict
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`**
- **Rationale:** Although bifeprunox exhibits strong predicted docking affinity to Monoamine oxidase B (`CHEMBL2039`, consensus `-12.113 kcal/mol`, `max_tanimoto` `0.2388`) and has no published MAO-B inhibition records, it is a **discontinued, FDA-rejected atypical antipsychotic** with sub-nanomolar potency at dopamine D2 (`Ki = 0.04–2.3 nM`) and serotonin 5-HT1A (`Ki = 9.3 nM`) receptors. Potent CNS dopaminergic/serotonergic off-target pharmacology, >99% plasma protein binding, terminated Phase 3 trials, and unresolved FDA safety/metabolism concerns (including a clinical trial death) preclude any chronic or intermittent geroprotective repurposing.

---

### 2. Target Engagement & PubMed Novelty
- **Computational Docking Profile:** Consensus score `-12.113 kcal/mol` (`conf1`: `-11.019 kcal/mol`; `conf2`: `-13.207 kcal/mol`) with `13` total contacts (`3` polar) engaging MAO-B cavity/gating residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `PRO102_A`, `TYR326_A`). Molecular dynamics validation is pending (`md_verdict: null`).
- **PubMed Novelty:** `0` pre-fetched PubMed hits linking bifeprunox directly to MAO-B inhibition (`pubmed_novelty: []`). Published literature characterizes bifeprunox exclusively as a D2 partial agonist and 5-HT1A agonist investigated for schizophrenia and exploratory Parkinson's disease models (`PMID:24164194`, `PMID:21816144`, `PMID:18597078`). **MAO-B modulation is novel**, but purely computational without experimental enzymatic `IC50`/`Ki` data.

---

### 3. ChEMBL Pharmacology & Off-Target Liability
ChEMBL records (`14` nM-scale activity entries) demonstrate extreme off-target potency at CNS GPCRs that will dominate in vivo pharmacology at sub-nanomolar unbound concentrations:
- **Dopamine D2 Receptor (`CHEMBL217`, `CHEMBL339`):** `Ki = 0.04 nM` (`pChEMBL 10.40`), `0.1 nM` (`pChEMBL 10.00`), `0.6 nM` (`pChEMBL 9.22`), `1.549 nM` (`pChEMBL 8.81`), `2.2–2.3 nM` (`pChEMBL 8.64–8.66`); `IC50 = 2.9 nM` (`pChEMBL 8.54`).
- **Serotonin 5-HT1A Receptor (`CHEMBL214`, `CHEMBL273`):** `Ki = 9.3 nM` (`pChEMBL 8.03`) and `64.57 nM` (`pChEMBL 7.19`); functional `EC50 = 323.59 nM` (`pChEMBL 6.49`).
- **Serotonin 5-HT2A Receptor (`CHEMBL322`):** Weak affinity (`Ki = 3311.31 nM`, `pChEMBL 5.48`).

---

### 4. Oral Bioavailability, PK & Clinical Dose Realism
- **Absorption & Bioavailability:** Relative oral bioavailability is **~54%** (`Tmax` ~`2 h`), with low intrinsic aqueous solubility. Co-administration with a high-fat meal delays `Tmax` by ~`1.5 h` and increases `Cmax` by ~`10%` and `AUC0-24h` by ~`29%`.
- **Distribution, Metabolism & Elimination:** **>99% plasma protein bound** (`fu < 0.01`) across healthy, hepatic, and renal impairment cohorts; eliminated via hepatic **CYP** metabolism with a steady-state half-life (`t1/2`) of **~14.4 h**.
- **Exposure vs. Affinity:** Clinical Phase 2/3 schizophrenia doses of **20–40 mg/day** yield steady-state `AUC0-24h` of **381.5 ng·h/mL** (20 mg/d) and **825.1 ng·h/mL** (40 mg/d), corresponding to average total plasma concentrations of ~`15.9–34.4 ng/mL` (~`41–89 nM` total at MW `385.5 g/mol`). Because **>99% is protein-bound**, **unbound plasma concentrations remain < 1 nM**, which fully engages D2 receptors (`Ki = 0.04–2.3 nM`) and leaves no therapeutic window for unverified MAO-B inhibition without severe antipsychotic side effects.

---

### 5. Clinical Trial History, Safety & Regimen Fit
- **Regulatory Status:** Investigated across 5 registered trials (`NCT00230828`, `NCT00134459`, `NCT00139906`, plus two **TERMINATED** Phase 3 trials `NCT00366327` and `NCT00861497`; `PMID:18597078`). In August 2007, the **FDA issued a "Not Approvable" letter** citing insufficient efficacy, incomplete human metabolism characterization, and an unexplained clinical trial participant death. Development was permanently **discontinued in 2009**.
- **Safety Flags:** Typical atypical antipsychotic adverse effects (akathisia, extrapyramidal symptoms, nausea, insomnia, weight changes), CYP-mediated DDI susceptibility, class-relevant hERG/QT prolongation screening requirements, and unresolved Phase 3 mortality/metabolism questions.
- **Classification:** **`REJECTED_CLINICAL_SAFETY`** — Unacceptable risk-benefit profile for chronic daily or intermittent pulse anti-aging use, especially given safe, approved MAO-B inhibitors already exist.

---

### 6. Chemical Identifiers & Commercial Availability
- **PubChem / CAS:** `CID:208951` | CAS **`350992-10-8`** (free base, MW `385.5 g/mol`, `XLogP 4.2`, `QED 0.5744`) | CAS **`350992-13-1`** (mesylate salt, MW `481.56 g/mol`).
- **Availability:** **Not FDA/EMA-approved, not OTC, and not available as a generic medicine.** Supplied solely as a research reagent by specialty chemical vendors (e.g., Sigma-Aldrich, MedChemExpress, Axon Medchem).