<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04391 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tiplaxtinin (PAI-039) -> 15-PGDH (`15pgdh_BROAD_04391`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and PK Data Gaps
- **Clinical Development**: **Zero** ClinicalTrials.gov studies and **zero** OpenFDA records (`CHEMBL325441` lists `max_phase=2.0`, `oral=false`, though `PMID:15214776` noted advancement toward clinical trials; replaced clinically by newer PAI-1 inhibitors such as `TM5614` per `PMID:42193949`).
- **Human PK Gaps**: **Zero** published human `Cmax`, `AUC`, `%F`, `t1/2`, `fu`, or CSF/BBB measurements were retrieved in EuropePMC.
- **Preclinical PK (`CHEMBL325441`)**: In rat, `1 mg/kg IV` gave `t1/2 = 2.95 h`, `Cmax = 11,265.62 nM`, and `AUC0-∞ = 2,450 ng·h/mL`; repeated `1 mg/kg PO` gave **`Cmax = 523.45 nM`**. Oral efficacy in rat/dog thrombosis models occurred at `1–3 mg/kg` (`PMID:15214776`). Lipophilic acid (`MW 439.39`, **`ALogP 5.52`**, `PSA 68.53 Å²`, `HBD 1`, **`1` Ro5 violation**).

## 2. ChEMBL Properties, Potency, and Off-Target Risks
- **ChEMBL (`CHEMBL325441`)**: `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.32`.
- **Targets vs. 15-PGDH**: Reversible **PAI-1 (`SERPINE1`)** inhibitor (**human `IC50 = 2.7–14.8 µM`**, rat `Kd = 480 nM`; blocks free PAI-1 via substrate conversion, inactive against vitronectin-bound PAI-1 per `PMID:17276980`, with serum protein binding interfering across assays per `PMID:15982877`). Zero `15-PGDH` bioactivity (`12` ChEMBL records); docking `-10.078 kcal/mol` (`STABLE_BINDER`, `RMSD 1.166 Å`).
- **Safety Notes**: PAI-1 inhibition carries potential bleeding/fibrinolytic considerations and showed sex-divergent effects on cerebral artery endothelial/smooth muscle cell death under acute `H2O2` stress (`PMID:39338372`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered studies.
- **Conclusion**: Absence of human PK (`Cmax`, `%F`, `t1/2`, `fu`), `0` CT.gov trials, high lipophilicity/serum binding (`ALogP 5.52`), and modest `523 nM` rat oral `Cmax` warrant `PK_LOW_EXPOSURE`.