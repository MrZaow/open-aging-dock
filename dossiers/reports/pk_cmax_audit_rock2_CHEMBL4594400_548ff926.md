<!-- task_key=pk_cmax_audit:rock2_CHEMBL4594400 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Gumarontinib -> ROCK2 (`rock2_CHEMBL4594400`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, Food Effect, and CNS Penetration
- **Clinical Dosing & Status (`PMID:42059212`, `41132955`, `NCT04270591`)**: Oral selective c-MET inhibitor (`SCC244`, `glumetinib`) approved in China (NMPA) and Japan (PMDA) for `METex14` NSCLC at **`300 mg PO QD`** (`300–400 mg` tested in `NCT04338243`; `14` CTGov trials). **OpenFDA returned 404** (not FDA/EMA approved).
- **Food Effect & PK (`PMID:36925997`, `NCT05507294`)**: In `18` healthy male subjects given `300 mg` orally, high-fat and low-fat meals increased **`Cmax` to `194.8%` (`90% CI 174.3–217.7%`)** and **`194.6%`** of fasted values, and **`AUC0-inf` to `235.9%` and `218.3%`**, with unchanged `Tmax` and `t1/2`. Absolute numeric `Cmax`, `%F`, `t1/2`, and `PPB` values were not printed in retrieved abstracts.
- **BBB Penetration**: Despite `PSA = 117.79 Å²` (`MW 459.50`, `ALogP 2.12`, `1` Ro5 violation `HBA=11`), patients with NSCLC brain metastases in GLORY (`NCT04270591`, `300 mg/day`) achieved an **`85%` intracranial ORR** (`PMID:42059212`), indicating meaningful clinical CNS penetration.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4594400`)**: `max_phase = 2.0` (approved in CN/JP), `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.40`. Picomolar **c-MET (`CHEMBL3717`) inhibitor (`IC50 = 0.5 nM`, `pChEMBL = 9.30`)** with `EBC-1` cytotoxicity `IC50 = 5.0 nM` (`2` records). Zero `ROCK2` bioactivity and zero `hERG` data; docking `-10.041 kcal/mol`.
- **Safety Blockers (`PMID:41132955`, `39091606`, `42059212`, `43175263`, `41542718`)**:
  - In GLORY (`n=84`, `300 mg QD`, `PMID:41132955`), **Grade ≥3 TRAEs occurred in `53.6%` (`45/84`)** (`54%` in `PMID:42059212`), with `8.3%` permanent discontinuations, **`79.8%` (`67/84`) peripheral edema**, and **`38.1%` hypoalbuminemia** (`59.4%` edema, `40.6%` hypoalbuminemia, `31.3%` ALT increase in `PMID:39091606`).
  - Clinical case reports document permanent discontinuation due to **hepatotoxicity and severe interstitial lung disease (ILD)** (`PMID:43175263`, `PMID:41542718`).

## 3. Audit Conclusion
- High Grade ≥3 TRAE incidence (`53.6–54%`), pervasive edema (`79.8%`), hypoalbuminemia, hepatotoxicity/ILD risks, and `0.5 nM` c-MET oncology inhibition enforce `PK_SAFETY_BLOCK`.