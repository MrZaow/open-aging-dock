<!-- task_key=pk_cmax_audit:rock2_CHEMBL57241 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Flutroline -> ROCK2 (`rock2_CHEMBL57241`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Discontinued 1980s Pfizer γ-carboline antipsychotic (`CP-36,584`, `OpenFDA` `404`, `1` FAERS event listing rhabdomyolysis/AKI/platelet count decreased; `0` CT.gov trials).
- **Clinical Dosing & PK (`PMID:7021452`, `PMID:6129266`, `PMID:6141186`, `PMID:6110218`, `PMID:6150732`)**:
  - Administered orally at `1, 5, 10, 20, and 100 mg/day` QD in 4-week double-blind schizophrenia RCTs (`n=25` in `PMID:7021452`; `n=48` in `PMID:6129266`).
  - A capillary GC-MS plasma assay (`PMID:6150732`) was linear across **`3–60 ng/mL` (`6.7–133 nM` at MW `450.50`)** to characterize human PK and bioavailability, while pharmaco-EEG and prolactin pharmacodynamics peaked at **`4–5 h`** post-dose (`PMID:6110218`). Exact numeric human `%F`, mean `Cmax`, and `fu` were not printed in retrieved abstracts.
- **BBB Penetration**: Strongly CNS-penetrant (`MW 450.50`, **`ALogP 5.92`**, **`PSA 28.40 Å²`**, `HBD 1`, `1` Ro5 violation `ALogP > 5`), evidenced directly by central human EEG changes, antipsychotic efficacy, extrapyramidal signs, and prolactin elevation (`PMID:6110218`, `PMID:7021452`). Extreme lipophilicity (`ALogP 5.92`) also predicts high plasma/brain nonspecific binding (low `fu`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL57241`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.40`, `4` bioactivities.
- **On-Target Potency vs. ROCK2**: Potent **Dopamine receptor** (`CHEMBL2093868`) D2 antagonist (`IC50 = 12.0–14.0 nM`, `pChEMBL = 7.85–7.92`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-9.905 kcal/mol`.
- **Safety Blockers**:
  1. **Extrapyramidal Motor Toxicity**: Human clinical **extrapyramidal signs (EPS)** occurred at therapeutic `20 mg/day` and `100 mg/day` doses (`PMID:7021452`).
  2. **Endocrine Disruption**: Significant human **hyperprolactinemia** at `100 mg/day` (`PMID:7021452`, `PMID:6141186`).
  3. **Elderly Neuroleptic Risk**: Typical D2 antagonists carry severe geriatric risks of parkinsonism, tardive dyskinesia, sedation, falls, and mortality (`PMID:29920656`), plus discontinued development without modern safety/PK data.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` CT.gov trials (historical pre-registry development).
- **Conclusion**: Potent (`12 nM`) CNS dopamine D2 blockade causing human EPS (`≥20 mg/day`) and hyperprolactinemia (`100 mg/day`), extreme lipophilicity (`ALogP 5.92`), unquantified `%F`/`fu`, and zero `ROCK2` potency enforce `PK_SAFETY_BLOCK`.