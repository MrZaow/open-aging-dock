<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095249 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: LUT-014 -> ROCK2 (`rock2_CHEMBL5095249`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Topical Route, Dosing, and Systemic Exposure Absence
- **Clinical Route & Regimen (`CTGov`, `PMID:33910927`, `38405632`, `32720072`)**: Investigated exclusively as a **topical gel applied once daily for 28 days** to skin lesions across `3` trials: `NCT03876106` (Phase 1 `n=10`, EGFRi-induced acneiform rash on face/neck/chest), `NCT04261387` (Phase 1/2 `n=28`, breast radiation dermatitis), and `NCT04759664` (Phase 2 `n=117`, EGFRI acneiform lesions). **OpenFDA returned 404**.
- **Design for Non-Systemic Exposure**: Formulated specifically to induce paradoxical MAPK activation in skin keratinocytes **"while minimizing systemic risks"** (`PMID:32720072`, `PMID:33910927`).
- **Systemic PK & BBB**: **Zero systemic (oral/IV) dosing, zero published human plasma `Cmax`, `%F`, `fu`, `t1/2`, or CSF/BBB measurements** were retrieved across EuropePMC or ClinicalTrials.gov (`hasResults=False` for all `3` NCTs). Physicochemical properties (`MW 528.50`, **`ALogP 6.66`**, `PSA 113.53 Å²`, `HBA 8`, `HBD 3`, **`2` Ro5 violations**, `QED 0.22`) further disfavor oral absorption and BBB penetration.

## 2. ChEMBL Properties, Potency, and Safety
- **ChEMBL (`CHEMBL5095249`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`. Zero ChEMBL bioactivity records (`total_acts = 0`), zero `ROCK2` potency data, and zero `hERG` data; docking `-10.582 kcal/mol`. Mechanistically a BRAF inhibitor (`PMID:33910927`, `38405632`).
- **Clinical Tolerability**: Topical application was well tolerated locally with **`0` DLTs** in `NCT03876106` (`n=10`, `PMID:33910927`) and **`0` serious adverse events** in `NCT04261387` (`n=28`, `PMID:38405632`), though systemic BRAF/MAPK exposure was intentionally avoided.

## 3. Audit Conclusion
- Non-systemic topical gel designed to minimize systemic absorption, poor oral/CNS drug-likeness (`ALogP 6.66`, `MW 528.5`, `2` Ro5 violations), and absent systemic PK mandate `PK_LOW_EXPOSURE`.