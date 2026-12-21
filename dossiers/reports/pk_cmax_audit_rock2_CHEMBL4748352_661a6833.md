<!-- task_key=pk_cmax_audit:rock2_CHEMBL4748352 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: LXE-408 -> ROCK2 (`rock2_CHEMBL4748352`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Phase 2 Novartis/DNDi oral anti-parasitic (`LXE408`, `OpenFDA` `404`, `0` FAERS). `5` CT.gov trials: `3` completed (`NCT07809919` Phase 1 SAD/MAD & food effect `n=88`; `NCT05593666` Phase 2 visceral leishmaniasis `n=101`; `NCT05957978` Phase 2 Ethiopia VL `n=52`) and `2` recruiting (`NCT06997159` cutaneous leishmaniasis `n=250`; `NCT06632600` Chagas `n=130`).
- **Clinical Regimen & PK Gaps**: Evaluated exclusively in **short-course `7–28 day` oral QD/BID regimens** (`NCT05593666`, `NCT06997159`, `NCT06632600`). **Zero numeric human dose levels (`mg`), `%F`, total/unbound `Cmax`, `AUC`, `t1/2`, or `fu` values** have been publicly posted on ClinicalTrials.gov (`0/5` trials with `hasResults=True`) or in retrieved EuropePMC abstracts (`PMID:32667203`, `PMID:42875406`, `PMID:40980123`).
- **BBB / CNS Penetration**: `MW 443.44`, `ALogP 4.16`, **`PSA 111.10 Å²`**, `HBD 1`, `0` Ro5 violations, `QED 0.44`. High PSA (`>110 Å²`) disfavors passive BBB penetration; zero human CSF or brain PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4748352`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `3` total bioactivities.
- **Target Selectivity vs. ROCK2**: Selective noncompetitive **kinetoplastid 20S proteasome** inhibitor (`Leishmania donovani` `CHEMBL367` `EC50 = 40.0 nM`, `pChEMBL = 7.40`; mammalian counter-screen `IC50 = 4,250 nM`, `PMID:32667203`). Clean **hERG (`CHEMBL240`) `IC50 > 30,000 nM` (`>30 µM`)** in ChEMBL. Zero experimental `ROCK2` bioactivity; docking `-9.984 kcal/mol`.
- **Safety**: No human safety warnings, discontinuations, or FAERS alerts reported in live APIs, though Phase 1/2 safety/PK datasets remain unpublished.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` parasitic infection trials (`NCT07809919`, `NCT05593666`, `NCT05957978`, `NCT06997159`, `NCT06632600`), `0` aging trials.
- **Conclusion**: Undisclosed human `Cmax`, `%F`, `fu`, and dose strengths across CT.gov and EuropePMC, short-course (`7–28 d`) infectious-disease development, `PSA 111.10 Å²`, and zero `ROCK2` bioactivity establish `PK_LOW_EXPOSURE`.