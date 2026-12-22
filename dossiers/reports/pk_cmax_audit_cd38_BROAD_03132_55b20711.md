<!-- task_key=pk_cmax_audit:cd38_BROAD_03132 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Ocaperidone (R-79598) -> CD38 (`cd38_BROAD_03132`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Exposure Gaps
- **Clinical Status**: Discontinued atypical antipsychotic (`R-79598`; `CHEMBL2104619`, ChEMBL `max_phase=2.0`, `oral=false`, `0` drug indications, `0` ClinicalTrials.gov records, OpenFDA `404`; listed as `Preclinical` in batch metadata). Patent formulations (`WO` 2006–2012) noted poor aqueous solubility requiring water-soluble polymer/salt solubilization.
- **Human PK & BBB Parameters**: **Zero quantitative human clinical doses (`mg`), oral `%F`, plasma `Cmax`, `t1/2`, or human `fu`** values are published in EuropePMC, PubMed, ChEMBL, or CT.gov. A blinded Quantitative Systems Pharmacology (QSP) schizophrenia evaluation (`PMID:23251349`) modeled `ocaperidone` from internal clinical/PET datasets without disclosing `Cmax`, `%F`, or dose levels. Physicochemically (`MW 420.49`, `ALogP 4.01`, `PSA 63.64 A^2`, `HBD 0`, `0` Ro5, `QED 0.50`), it is CNS-penetrant.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2104619`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` potent (`pChEMBL >= 5.0`) records (`5` screening rows: `SARS-CoV-2` `IC50 > 19.95 uM`, `3CL-Pro` `22.2%` at `20 uM`). Zero experimental `CD38` bioactivity; docking `-10.787 kcal/mol` (`STABLE_BINDER`, `2.41 A`).
- **Literature Pharmacology & Dose-Limiting EPS**: Characterized as a **very high-affinity dopamine `D2` receptor antagonist** with extrapyramidal symptom (EPS) liability compared with olanzapine (`PMID:23251349`). Also acts as a partial agonist at **`h5-HT1A`** (`74%` MAPK stimulation `PMID:12110994`; `[35S]GTPgammaS` agonist `PMID:11755134`), an inverse agonist at **`h5-HT1B` and `h5-HT1D`** (~10-fold lower affinity than `D2`, `PMID:11522469`), and a putative **`sigma-1`** antiviral hit (`PMID:42856001`).

## 3. Audit Rationale
- **Conclusion**: Halted clinical program (`max_phase=2.0`, `0` CT.gov trials) with zero published human `Cmax`, `%F`, `fu`, or clinical dose parameters—plus high-affinity `D2`/serotonergic CNS saturation and EPS risk (`PMID:23251349`)—confirms `PK_LOW_EXPOSURE`.