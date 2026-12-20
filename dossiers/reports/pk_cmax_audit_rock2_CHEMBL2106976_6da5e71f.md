<!-- task_key=pk_cmax_audit:rock2_CHEMBL2106976 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Milenperone -> ROCK2 (`rock2_CHEMBL2106976`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human PK Gaps
- **Clinical Status & Regimen**: Unapproved legacy 1980s Janssen butyrophenone-class neuroleptic (`R 34,009`, `CHEMBL2106976`, `max_phase=2.0`, `oral=false`, OpenFDA not found, `0` CT.gov trials). Administered orally in small 1980s European pilot studies (`n=20–34`) at **`5 mg BID` (`10 mg/day`) to `10 mg BID` (`20 mg/day`)** for aggressive behavior in psychogeriatric, oligophrenic, epileptic, and alcoholic patients (`PMID:2863777`, `PMID:3900796`, `PMID:6146246`).
- **Human PK Gaps**: **Zero numerical human `Cmax`, oral `%F`, `fu`/protein binding, `t1/2`, or CSF PK values** exist across EuropePMC or ChEMBL (`MW 415.90`, `ALogP 4.11`, `PSA 58.10 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.62`).
- **BBB Profile**: Canine neuroendocrine data (`PMID:3090584`) and central antiaggressive activity indicate peripheral/central dopamine receptor blockade (`PMID:9342550`), though human CNS exposure is unquantified.

## 2. ChEMBL Properties, Pharmacology, and Safety Blockers
- **ChEMBL (`CHEMBL2106976`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `6` bioactivity records (all inactive SARS-CoV-2 `IC50 > 100 µM`; Vero C1008 cytotoxicity `CC50 = 32.4 µM`), **zero `ROCK2` bioactivity** (docking `-9.95 kcal/mol`, `md_verdict: null`).
- **Safety Blockers**: Conformational modeling confirms milenperone shares the classic **butyrophenone dopamine D2 antagonist pharmacophore** with spiperone and haloperidol (`PMID:9342550`). In conscious dogs, milenperone caused rapid, long-lasting plasma cortisol elevation (`PMID:3090584`). As an unapproved first-generation butyrophenone neuroleptic, it carries class liabilities for **elderly dementia mortality, cerebrovascular events, extrapyramidal symptoms, tardive dyskinesia, and QT/cardiac toxicity** (`PMID:15266428`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Unapproved butyrophenone D2 neuroleptic with class elderly mortality/EPS/endocrine liabilities and zero human PK (`Cmax`, `%F`, `fu`, `t1/2`) forces `PK_SAFETY_BLOCK`.