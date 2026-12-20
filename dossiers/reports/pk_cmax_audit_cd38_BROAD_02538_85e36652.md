<!-- task_key=pk_cmax_audit:cd38_BROAD_02538 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lixivaptan -> CD38 (`cd38_BROAD_02538`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory & Clinical Regimen**: Investigational **oral** vasopressin V2 receptor antagonist (`VPA-985`, Phase `3`, **not FDA-approved**; OpenFDA drug label query returned `HTTP 404 Not Found`). Clinical trials evaluated **`25 mg`, `50 mg`, or `100 mg` orally once daily** in euvolemic hyponatremia (`NCT00876798`, `NCT00578695`) and low/high-dose regimens in ADPKD (`NCT03487913` ELiSA, `NCT03717181`).
- **PK Gaps (%F, Cmax, Protein Binding, BBB)**: **Quantitative human oral `%F`, plasma `Cmax`, `t1/2`, plasma protein binding `%`, and human BBB/CSF concentrations were absent** from OpenFDA (`404`) and all retrieved EuropePMC abstracts (`PMID:23874242`, `PMID:42587799`). In renal collecting duct cells (`PMID:31888044`), `100 nM` lixivaptan was tested as a clinically relevant nominal concentration; given high lipophilicity (`ALogP 6.05`, `PSA 54.34 Å²`, `MW 473.94`), unbound human plasma exposure is expected to be single-digit nanomolar at therapeutic V2R doses.

## 2. ChEMBL Properties, Potency, and On-Target Ceiling
- **ChEMBL (`CHEMBL49429`)**: Phase `3`, `oral=false` (metadata gap; oral capsules used in `NCT00876798`), `black_box_warning=0`, `withdrawn_flag=false`, `MW 473.94`, `ALogP 6.05`, `PSA 54.34`, `1` Ro5 violation, `QED 0.39`.
- **Primary Targets vs. CD38**: Potent **Vasopressin V2 receptor (`CHEMBL1790`) antagonist** (`IC50 = 0.5 nM` rat, `Ki = 2.3 nM` human, `pChEMBL 8.64–9.30`), **V1aR antagonist (`Ki = 44.0 nM` human)**, and **Oxytocin receptor antagonist (`IC50 = 519 nM`)**. **Zero experimental `CD38` bioactivity** in ChEMBL (`2,017` records; `33` at `pChEMBL >= 5`); docking `-11.037 kcal/mol` (`STABLE_BINDER`, RMSD `1.816 Å`).
- **Safety & Dose Ceiling**: Potent `2.3 nM` V2R blockade produces **obligatory aquaresis, polyuria, thirst, dehydration, and hypernatremia/rapid Na+ correction risks** (`PMID:23874242`, `PMID:41385299`), preventing supratherapeutic dosing. Although DILIsym modeling (`PMID:31909447`) and T-cell assays (`PMID:36503817`) predicted lower DILI risk than tolvaptan (which carries a DILI BBW, PMID:39495155), class-wide hepatic vigilance remains.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` total trials (`NCT03717181`, `NCT00578695`, `NCT00876798`, `NCT03487913`), `1` matching aging term (`NCT00876798` hyponatremia); zero `CD38` or aging trials.
- **Conclusion**: Unapproved regulatory status, unverified human `Cmax`/`%F`/`fu%`, and a strict `2.3 nM` V2R aquaretic dose ceiling leave no validated free exposure window for `CD38` (`PK_LOW_EXPOSURE`).