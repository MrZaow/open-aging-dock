<!-- task_key=pk_cmax_audit:rock2_CHEMBL4297602 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Miricorilant (`CORT118335`) -> ROCK2 (`rock2_CHEMBL4297602`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and Unbound Plasma Exposure (`PMC12709667`)
- **Clinical Development & Regimen**: Investigational oral selective **glucocorticoid receptor modulator** (`SGRM`, mixed GR agonist/antagonist + modest MR antagonist; `CHEMBL4297602`, `max_phase=2.0`; OpenFDA not found). Evaluated up to `600–900 mg QD` (`PMID:34369902`, `NCT04466215`), `30–150 mg QD` or `100–200 mg` intermittent in Phase 1b MASH (`NCT05117489`, `PMID:42929711`), and `100–200 mg` twice weekly in Phase 2b MONARCH (`NCT06108219`, `n=175`).
- **Human Plasma Cmax & Half-Life (`PMID:41014112`/`PMC12709667`)**:
  - Single-dose SDD suspension (fasted): `100 mg` -> `Cmax = 69.3 ng/mL` (**`161.7 nM`** at MW `428.45`); `300 mg` -> `216 ng/mL` (`504 nM`); `900 mg` fasted -> `571 ng/mL` (`1,333 nM`) vs `900 mg` fed -> **`1,400 ng/mL` (`3,268 nM`)** (food increases `Cmax` `1.75–2.45×`, `AUC` `2.20–3.34×`). Terminal `t1/2 = 18.5–21.6 h`.
  - Multiple-dose Day 14 (fasted): `150 mg QD` -> `169 ng/mL` (`394 nM`); `450 mg QD` -> `469 ng/mL` (`1,095 nM`); `900 mg QD` -> `935 ng/mL` (`2,182 nM`). At `400 mg QD` fed (`ISRCTN10379288`), `Cmax = 895 ng/mL` (`2,089 nM`), `AUC0-24 = 11,400 ng·h/mL`, `t1/2 = 12.25 h`.
- **Unbound `Cmax`, `%F`, and Tissue/BBB**: Human plasma protein binding is **`>99%`** (**`fu < 0.01`** across mouse/rat/monkey/human), capping **unbound `Cmax,u` at `<1.6 nM` (`100 mg`) to `<21.8–32.7 nM` (`900 mg`)**. Absolute `%F` (`NCT03878264`) was not published; `>78%` fecal vs `<5%` urinary `[14C]` recovery (`94%` CYP2C19 metabolism). High tissue/liver radioactivity in mice; central MR/GR CNS activity noted (`PMID:35999226`, `ALogP 5.11`, `PSA 65.72 Å²`).

## 2. ChEMBL Properties, DDI, and Hepatotoxicity Blockers
- **ChEMBL (`CHEMBL4297602`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 428.45`, `ALogP 5.11` (`1` Ro5 violation), `PSA 65.72`, `QED 0.61`. Zero `ROCK2` bioactivity (`2` inactive SARS-CoV-2 records; docking `-10.796 kcal/mol`).
- **Hepatotoxicity & DDI Blockers (`PMID:42929711`, `PMC12709667`)**:
  1. **Aminotransferase Elevations**: In Phase 1b MASH (`NCT05117489`, `n=70`), **`12.9%` (`9/70`) experienced TEAEs requiring interruption and `12.9%` (`9/70`) discontinuation**, primarily **ALT/AST elevations** during rapid liver-fat drop on daily dosing.
  2. **Severe Clinical DDIs**: **Strong clinical CYP2C8 inhibitor** (repaglinide `AUCinf 7.85×`, `Cmax 3.67×`) and **moderate BCRP inhibitor** (rosuvastatin `AUCinf 2.36×`, `Cmax 2.65×`), plus `94%` CYP2C19 victim sensitivity and GR/MR endocrine cross-reactivity.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `13` trials (`NCT06108219`, `NCT05117489`, `NCT04466215`, `NCT03878264`); `0` aging trials.
- **Conclusion**: Phase 1b transaminase elevations (`12.9%` discontinuations), `7.85×` CYP2C8/`2.36×` BCRP DDIs, `>99%` PPB (`Cmax,u < 1.6–21.8 nM`), and zero ROCK2 potency enforce `PK_SAFETY_BLOCK`.