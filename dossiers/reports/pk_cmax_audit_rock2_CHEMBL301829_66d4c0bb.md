<!-- task_key=pk_cmax_audit:rock2_CHEMBL301829 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CP-195543 -> ROCK2 (`rock2_CHEMBL301829`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Clinical Status, and Human PK Profile
- **Clinical Development & Regimen**: Discontinued oral **leukotriene B4 (`LTB4`) receptor antagonist** (`CHEMBL301829`, `max_phase=2.0`; OpenFDA returned not found). Evaluated at **`400 mg` orally twice daily** (with celecoxib `200 mg BID` + background methotrexate) in Phase II rheumatoid arthritis (`NCT00424294`, `n=70`).
- **PK & Metabolism Gaps**: Investigated in regional GI intubation studies for controlled-release feasibility (`PMID:19740391`/`PMC2766473`). Metabolized predominantly by **CYP3A4** via benzylic and aromatic oxidation (`Km = 34–44 µM` in human liver microsomes, `PMID:14742142`) and acyl/ether glucuronidation with primarily fecal excretion in rats/monkeys (`PMID:10598747`). **Quantitative human `Cmax`, oral `%F`, plasma `fu`, `t1/2`, and CSF/BBB PK were not published** (`MW 428.41`, `ALogP 5.36`, `PSA 66.76 Å²`, `HBD 2`, `1` Ro5 violation). Preclinical murine CIA efficacy required plasma concentrations of `0.4–0.5 µg/mL` (`~934–1,167 nM`, `PMID:9618393`).

## 2. ChEMBL Properties, Off-Target Potency, and Safety Blockers
- **ChEMBL (`CHEMBL301829`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 428.41`, `ALogP 5.36`, `PSA 66.76`, `1` Ro5 violation (`ALogP > 5`), `QED 0.59`.
- **On-Target LTB4 Potency vs. ROCK2**: Zero `ROCK2` bioactivity in ChEMBL (docking `-10.143 kcal/mol`). Potently inhibits human **LTB4 receptor (`CHEMBL2095160`)**: neutrophil chemotaxis **`IC50 = 2.0–2.4 nM`** (`pChEMBL = 8.62–8.70`), receptor binding **`IC50 = 6.8 nM`** (`Ki = 4.9 nM`, `PMID:9618393`), and CD11b upregulation (`IC50 = 280 nM` isolated neutrophils vs `660 nM` whole blood, indicating substantial plasma protein binding shift).
- **Safety & Tolerability Termination (`NCT00424294`)**: Enrollment was **prematurely discontinued on December 3, 2007** because *"an interim efficacy and safety analysis demonstrated an overall poor tolerability profile and high discontinuation rate"* (`ACR20` at Week 12: `35.29%` vs `31.43%` placebo+celecoxib). Among `34` treated patients, `31` (`91.2%`) experienced non-serious AEs (GI abdominal pain/distension, colitis, diarrhea, eyelid edema) and `2` (`5.9%`) had SAEs (coronary artery disease, acute pancreatitis, acute renal failure, viral gastroenteritis).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` total trial (`NCT00424294`, Phase 2 RA, `TERMINATED`).
- **Conclusion**: Premature Phase 2 termination for poor tolerability/high discontinuations, `2 nM` LTB4 neutrophil blockade, high lipophilicity (`ALogP 5.36`), and missing human PK mandate `PK_SAFETY_BLOCK`.