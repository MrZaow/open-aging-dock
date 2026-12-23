## Tier 1 Primary Audit: Pirtobrutinib (`CHEMBL4650485`) for ROCK2 (`CHEMBL2973`)

**Overall Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity repurposing)*

---

### 1. Compound Identity & Commercial Availability
- **Compound:** Pirtobrutinib (LOXO-305; Jaypirca)
- **Identifiers:** `CHEMBL4650485` | PubChem CID `129269915` | CAS `2101700-15-4` *(verified via PubChem)*
- **Physicochemical Profile:** MW `479.4 g/mol`, XLogP `3.3`, Rotatable Bonds `7`, QED `0.448`.
- **Regulatory & Commercial Status:** **Launched** prescription antineoplastic kinase inhibitor (FDA-approved for hematologic malignancies; Rx-only, **not OTC**). Active clinical trials remain oncology-focused (`NCT07525817`, `NCT07231952`, `NCT06390956`, `NCT07744750`, `NCT06190691`).

---

### 2. PubMed Novelty & ChEMBL Pharmacology vs. ROCK2
- **Aging / Target Novelty:** Pre-fetched PubMed novelty query returned **0 hits** linking pirtobrutinib to ROCK2 or ROCK2-driven aging/senescence.
- **ChEMBL Bioactivity (`CHEMBL4650485`):** All 6 annotated nM-range ChEMBL records map to **Tyrosine-protein kinase BTK (`CHEMBL5251`)** with `IC50` values of `<1.0 nM`, `3.68 nM` (`pChEMBL 8.43`), `7.23 nM` (Unchecked, `CHEMBL612545`), `8.45 nM` (`pChEMBL 8.07`), and `11.73 nM` (`pChEMBL 7.93`). Zero ChEMBL records exist for **ROCK2 (`CHEMBL2973`)**.
- **Empirical Kinome Selectivity:** Preclinical kinome characterization (Gomez et al., *Blood* 2023; `PMID:37071735`) establishes pirtobrutinib as a highly selective, reversible non-covalent BTK inhibitor (`IC50` ~3.7–5.7 nM for WT and C481S BTK) exhibiting **>300-fold selectivity** over >98% of the human kinome and **>100-fold cellular selectivity** over non-BTK kinases, sparing ROCK-family kinases.
- **In Silico Docking Discrepancy:** Docking to ROCK2 yielded `consensus_kcal = -10.058 kcal/mol` (`conf1 = -9.883`, `conf2 = -10.233 kcal/mol`; `21` contacts, `3` polar contacts; `max_tanimoto = 0.2857`), with `md_verdict = null`. Given the empirical >300-fold kinome selectivity against non-BTK kinases (`PMID:37071735`), the predicted ROCK2 binding pose is an unvalidated virtual screening artifact unlikely to represent sub-micromolar target engagement.

---

### 3. Human Oral Bioavailability, PK & Unbound Cmax vs. Affinity
Per the FDA Jaypirca prescribing information at the standard clinical dose of **200 mg once daily (QD)**:
- **Oral Bioavailability (`%F`):** **85.5%** (range `75.9%–90.9%` in healthy subjects), `tmax` ~2 h (0.83–4.15 h).
- **Elimination & Metabolism:** Terminal `t1/2` **~19–20 hours**; cleared primarily via **CYP3A4** oxidation and direct glucuronidation (UGT1A8/UGT1A9), carrying clinically significant CYP3A inhibitor/inducer drug–drug interaction liabilities.
- **Steady-State Plasma Exposure (`Cmax`):** Geometric mean total `Cmax` = **6,460–6,690 ng/mL** (`~13.5–14.0 µM` at MW `479.4 g/mol`).
- **Plasma Protein Binding & Unbound `Cmax,u`:** `96%` bound (`fu = 0.04`, concentration-independent across `0.5–50 µM`), yielding an **unbound `Cmax,u` of ~539–558 nM (`~0.54–0.56 µM`)**.
- **Selectivity Window Failure:** At `Cmax,u` `~540–560 nM`, pirtobrutinib exceeds its primary BTK `IC50` (`~1–11.7 nM`, `CHEMBL5251`) by **~50–500-fold**, driving near-total systemic BTK blockade. Conversely, any hypothetical off-target ROCK2 activity (>1–3 µM based on >100–300-fold kinome selectivity) sits above `Cmax,u` and cannot be separated from profound BTK-mediated immunosuppression.

---

### 4. Clinical Safety & Toxicology Assessment
FDA prescribing information and post-marketing pharmacovigilance (`PMID:43088189`, `PMID:43101504`, `PMID:43106288`, `PMID:43081758`, `PMID:43213044`) document severe, dose-limiting oncology toxicities incompatible with aging repurposing:
- **Serious & Fatal Infections:** Opportunistic and fatal infections driven by sustained B-cell receptor / BTK pathway suppression.
- **Hemorrhage:** Major and fatal bleeding events requiring perioperative treatment interruption.
- **Severe Cytopenias:** Grade 3–4 neutropenia, anemia, and thrombocytopenia mandating regular CBC monitoring.
- **Cardiac Arrhythmias:** Atrial fibrillation and atrial flutter.
- **Second Primary Malignancies:** Increased incidence of non-melanoma skin cancers, melanoma, and solid tumors.
- **Additional Liabilities:** Hepatotoxicity / drug-induced liver injury (DILI; hepatic impairment studied in `NCT06190691`) and embryo-fetal toxicity.

### 5. Conclusion
Although pirtobrutinib (`CHEMBL4650485`) exhibits high oral bioavailability (`%F = 85.5%`) and favorable docking (`-10.058 kcal/mol`), it is a potent (`IC50` <1–11.7 nM) selective BTK inhibitor that spares the kinome (`PMID:37071735`) and carries severe clinical liabilities (fatal infections, hemorrhage, cytopenias, atrial arrhythmias, second primary malignancies, DILI). It is firmly classified as **`REJECTED_CLINICAL_SAFETY`** for ROCK2 aging repurposing.