<!-- task_key=pk_cmax_audit:rock2_CHEMBL2107767 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Paliroden -> ROCK2 (`rock2_CHEMBL2107767`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Routes, and Human PK Gaps
- **Clinical Development & Regimen**: Unapproved Phase 2 candidate (`SR57667B`, `CIL001`, `CHEMBL2107767`, `max_phase=2.0`, OpenFDA not found). Evaluated orally at **`4 mg/day`** in completed Sanofi Phase 2 trials for early Parkinson's disease (`NCT00220272` `n=183`, `NCT00228150`) and Alzheimer's disease (`NCT00285025` `n=500`, `NCT00285077`) without regulatory progression. Recently repurposed as a **one-time unilateral `0.4 mL` transtympanic middle-ear injection (`CIL001`)** for cochlear synaptopathy/tinnitus (`NCT07826507`, `NCT07472907`).
- **Human PK & Physicochemical Liabilities**: Although `NCT00220272` and `NCT00285025` listed plasma concentration monitoring as secondary objectives and `NCT07826507` will measure bloodstream levels post-ear injection, **zero numerical human `Cmax`, oral `%F`, `fu`/PPB, `t1/2`, or CSF values** are published in EuropePMC (`PMID:16472201` has no abstract). Extremely high lipophilicity (**`ALogP = 6.70`**, `MW 407.48`, `PSA 3.24 Å²`, `HBD 0`, `1` Ro5 violation, `QED 0.45`) and tiny `4 mg/day` oral dosing (or local intratympanic delivery) severely restrict free aqueous plasma levels.
- **BBB Access**: Preclinical neurogenesis effects (`PMID:16472201`) and CNS indications imply brain entry, but quantitative human CSF/brain PK is absent.

## 2. ChEMBL Properties and Target Profile
- **ChEMBL (`CHEMBL2107767`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, **`0` bioactivity records**, `0` mechanism records, `0` drug warnings.
- **ROCK2 Evidence**: Zero experimental `ROCK2` bioactivity; docking `-10.911 kcal/mol` only (`md_verdict: null`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `6` total trials (`4` completed Sanofi oral `SR57667B` Phase 2 AD/PD trials; `2` not-yet-recruiting transtympanic `CIL001` Phase 1/2 trials).
- **Conclusion**: Tiny `4 mg/day` historical oral dose (now local ear injection), extreme lipophilicity (`ALogP 6.70`), zero published human PK, and zero ROCK2 data dictate `PK_LOW_EXPOSURE`.