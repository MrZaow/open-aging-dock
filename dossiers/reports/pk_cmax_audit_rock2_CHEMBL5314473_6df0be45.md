<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314473 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Nimucitinib -> ROCK2 (`rock2_CHEMBL5314473`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Assigned `max_phase=2.0` (`oral=false`) in ChEMBL (`CHEMBL5314473`, INN list `128`, USAN class `tyrosine kinase inhibitors; janus kinase inhibitors`), but **completely absent from public clinical and literature registries**: `ClinicalTrials.gov v2` returned **`0` trials**, `EuropePMC` returned **`0` hits** for `"nimucitinib"`, and `OpenFDA` returned `404` (`0` FAERS reports).
- **PK Parameters (%F, Cmax, Unbound Fraction)**: **Zero human dose, `%F`, total/unbound `Cmax`, `AUC`, `t1/2`, or plasma protein binding data** exist across any of the four live APIs.
- **BBB / Physicochemical Profile**: `MW 480.52`, `ALogP 3.75`, **`PSA 121.17 Å²`**, **`HBD 5`**, `0` Ro5 violations, `QED 0.33`. High polar surface area (`>120 Å²`) and `5` hydrogen-bond donors strongly disfavor passive BBB penetration; zero CSF/brain PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5314473`)**: `black_box_warning=0`, `withdrawn_flag=false`, `first_approval=None`, **`0` experimental bioactivities (`total_pchembl_activities = 0`)**, `0` mechanisms, `0` drug indications, `0` drug warnings, and `0` ChEMBL documents.
- **Target Gap vs. ROCK2**: Zero experimental `ROCK2` or kinase bioactivity in ChEMBL; docking `-11.029 kcal/mol` is purely computational.
- **Safety**: No human clinical safety, hERG, or toxicology data retrieved across any live API.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` CT.gov trials for `"nimucitinib"`.
- **Conclusion**: Total lack of public human PK (`%F`, `Cmax`, `fu`, dose), clinical trial data, literature evidence, and experimental `ROCK2` potency—alongside unfavorable CNS descriptors (`PSA 121.17 Å²`, `HBD 5`)—requires `PK_LOW_EXPOSURE`.