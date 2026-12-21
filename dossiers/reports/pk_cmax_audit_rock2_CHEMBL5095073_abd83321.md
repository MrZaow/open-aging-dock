<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095073 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Motugivatrep -> ROCK2 (`rock2_CHEMBL5095073`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Route, and Measured Human Plasma Cmax
- **Clinical Route & Regimen**: Developed exclusively as a **topical ophthalmic suspension** (`SJP-0132`, `0.1%`, `0.3%`, or `1.0%`, `1 drop/eye` four times daily for dry eye disease up to `52 weeks`; `NCT04139122`, `NCT06717152`, `PMID:41352685`, `PMID:42824517`, `PMID:42936767`). No oral or systemic human formulation exists (OpenFDA `404`).
- **Verified Systemic Plasma Cmax (`NCT04139122` Results; `PMID:41554419`)**:
  - Across the 4 Phase 1/2 ocular dose cohorts (`OG000–OG003`), mean plasma **`Cmax` was `0.03773 ng/mL` (`0.094 nM`), `0.1294 ng/mL` (`0.321 nM`), `0.1023 ng/mL` (`0.254 nM`), and `0.6928 ng/mL` (`1.72 nM` at MW `403.40`)**.
  - Human `%F`, `fu`, and CSF/BBB PK are uncharacterized for systemic dosing (`ALogP 4.36`, `PSA 58.56 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5095073`)**: `max_phase=2.0`, `MW 403.40`, `ALogP 4.36`, `PSA 58.56`, `0` Ro5 violations, `QED 0.73`, `0` ChEMBL bioactivity records (zero ROCK2 data; docking `-9.861 kcal/mol`).
- **On-Target Potency**: Potent selective **TRPV1** antagonist (`IC50 = 0.46–2.1 nM`; DRG `IC50 = 2.8 nM`, `PMID:42749621`).
- **Safety Context**: Ophthalmic `0.3%` QID was well tolerated over 52 weeks (`14.8%` TRAEs, most common nonocular TRAE `feeling cold` `7.4%`, `PMID:42936767`), with negative Tg-rasH2 dermal carcinogenicity (`PMID:42422506`). However, systemic TRPV1 blockade is class-associated with impaired thermoregulation and thermal burn risk (`PMID:41899483`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` CT.gov ophthalmic DED trials (`NCT04139122` Phase 1/2 `n=89` `hasRes=True`; `NCT06717152` Phase 3 `n=427`); `0` aging trials.
- **Conclusion**: Topical ocular dosing restricts human plasma `Cmax` to `0.094–1.72 nM` total (sub-nM unbound), enforcing `PK_LOW_EXPOSURE`.