<!-- task_key=pk_cmax_audit:rock2_CHEMBL5283463 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: KW-2450 -> ROCK2 (`rock2_CHEMBL5283463`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Trial Termination, and PK Gaps
- **Clinical Dosing Regimen (`PMID:26850678`, `30083253`, `NCT00921336`, `NCT01199367`)**: Oral multikinase TKI (`2` Phase 1 trials, **OpenFDA 404**). Monotherapy **`MTD = 37.5 mg PO QD`** continuously (`NCT00921336`, `n=13`); combination RP2D with lapatinib `1,250 mg/d` + letrozole `2.5 mg/d` was `25 mg/day` (`NCT01199367`, `n=11`). **`NCT01199367` was terminated in Phase 1** ("did not identify a well-tolerated dose that would permit further study in Phase 2"), and clinical development was terminated (`PMID:30083253`).
- **Human PK & BBB**: Quantitative human `Cmax`, `%F`, `fu`, `t1/2`, and CSF/BBB metrics were absent from retrieved EuropePMC abstracts (`MW 515.64`, `ALogP 3.99`, `PSA 101.56 Å²`, `HBD 3`, `1` Ro5 violation).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5283463`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.35`. Annotated as **IGF-1R (`CHEMBL1957`, `IC50 = 2.0–7.39 nM`)** and **Insulin Receptor (`CHEMBL1981`, `IC50 = 5.64 nM`)** inhibitor (`PMID:26850678`), plus potent mitotic **Aurora B (`CHEMBL2185`, `IC50 = 66.0 nM`, `pChEMBL = 7.18`)** and **Aurora A (`CHEMBL4722`, `IC50 = 215.0 nM`)** inhibition (`PMID:26443806`). Zero `ROCK2` or `hERG` bioactivity; docking `-10.18 kcal/mol`.
- **Safety Blockers (`PMID:26850678`, `30083253`, `26443806`)**:
  - **Metabolic & Cutaneous DLTs**: At `50 mg/day` monotherapy, `2/6` patients had **Grade 3 hyperglycemia** DLTs (direct consequence of `5.64 nM` insulin-receptor blockade); at `37.5 mg/day`, `1/7` had **Grade 3 rash** (`PMID:26850678`). In combination at `25 mg/day` (+ lapatinib `1,500 mg`), `2/3` experienced Grade 3 rash and Grade 3 hyperglycemia DLTs (`PMID:30083253`).
  - **Mitotic Polyploidy**: Aurora A/B inhibition induces tetraploid and octaploid (`8N`) cell accumulation and apoptosis (`PMID:26443806`).

## 3. Audit Conclusion
- Low MTD (`37.5 mg QD`), Phase 1 termination (`NCT01199367`), Grade 3 hyperglycemia via `5.6 nM` IR blockade, and `66 nM` Aurora B genotoxicity dictate `PK_SAFETY_BLOCK`.