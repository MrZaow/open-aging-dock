<!-- task_key=pk_cmax_audit:ephx2_BROAD_02538 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lixivaptan -> EPHX2 (`ephx2_BROAD_02538`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory & Clinical Regimen**: Investigational **oral** vasopressin V2 receptor antagonist (`VPA-985`, Phase `3`, **not FDA-approved**; OpenFDA returned `HTTP 404 Not Found`). Clinical trials dosed **`25 mg`, `50 mg`, or `100 mg` orally once daily** in euvolemic hyponatremia (`NCT00876798`, `NCT00578695`) and ADPKD (`NCT03487913` ELiSA, `NCT03717181`).
- **PK Gaps (%F, Cmax, Protein Binding, BBB)**: **Quantitative human oral `%F`, plasma `Cmax`, `t1/2`, plasma protein binding `%`, and human BBB/CSF concentrations were not reported** in OpenFDA (`404`) or retrieved EuropePMC abstracts (`PMID:23874242`, `PMID:42587799`). In vitro renal AQP2 studies used `100 nM` as a clinically relevant nominal exposure (`PMID:31888044`); high lipophilicity (`ALogP 6.05`, `PSA 54.34 Å²`, `MW 473.94`) implies extensive protein binding and single-digit nanomolar free plasma concentrations at clinical V2R-saturating doses.

## 2. ChEMBL Properties, Potency, and On-Target Ceiling
- **ChEMBL (`CHEMBL49429`)**: Phase `3`, `oral=false` (metadata omission; oral capsules dosed in `NCT00876798`), `black_box_warning=0`, `withdrawn_flag=false`, `MW 473.94`, `ALogP 6.05`, `PSA 54.34`, `1` Ro5 violation, `QED 0.39`.
- **Primary Targets vs. EPHX2**: Potent **Vasopressin V2 receptor (`CHEMBL1790`) antagonist** (`IC50 = 0.5 nM` rat, `Ki = 2.3 nM` human, `pChEMBL 8.64–9.30`), **V1aR antagonist (`Ki = 44.0 nM` human)**, and **Oxytocin receptor (`IC50 = 519 nM`)**. **Zero experimental `EPHX2` (`sEH`) bioactivity** in ChEMBL (`2,017` records; `33` at `pChEMBL >= 5`); docking `-11.507 kcal/mol` (`STABLE_BINDER`, RMSD `0.821 Å`).
- **Safety & Dose Ceiling**: Potent `2.3 nM` V2R antagonism induces **obligatory aquaresis, polyuria, volume depletion, and hypernatremia risk** (`PMID:23874242`, `PMID:41385299`), capping safe systemic exposure. While DILIsym (`PMID:31909447`) and T-cell studies (`PMID:36503817`) suggested lower hepatotoxicity than tolvaptan (`PMID:39495155`), clinical DILI monitoring remains necessary for vaptans.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` total trials (`NCT03717181`, `NCT00578695`, `NCT00876798`, `NCT03487913`), `1` matching aging term (`NCT00876798`); zero `EPHX2` trials.
- **Conclusion**: Unapproved Phase 3 status, unquantified human `Cmax`/`%F`/`fu%`, and a strict `2.3 nM` V2R aquaretic dose ceiling block `EPHX2` target engagement (`PK_LOW_EXPOSURE`).