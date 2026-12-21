<!-- task_key=pk_cmax_audit:rock2_CHEMBL4518483 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Danuglipron -> ROCK2 (`rock2_CHEMBL4518483`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Discontinued Phase 2 oral small-molecule **GLP-1R** agonist (`PF-06882961`, `OpenFDA` `404`, `2` FAERS reports; `20` CT.gov trials, `0` aging trials). As documented in `PMID:40539310` (`PMC12326921`), **Pfizer announced discontinuation of clinical development of danuglipron** after an asymptomatic participant experienced potential **drug-induced liver injury (DILI)** in a subsequent study.
- **Human Steady-State Plasma Exposure (`PMID:36433713` / `PMC10107991`, Day 56 BID in Japanese T2DM)**:
  - `40 mg BID`: `Cmax = 136.0 ng/mL` (**`244.8 nM`** at MW `555.61`), `AUC24 = 2,424 ng·h/mL`, `t1/2 = 6.37 h`, `Tmax = 6.0 h`.
  - `80 mg BID`: `Cmax = 245.3 ng/mL` (**`441.5 nM`**), `AUC24 = 4,691 ng·h/mL`, `t1/2 = 5.54 h`.
  - `120 mg BID`: `Cmax = 415.8 ng/mL` (**`748.4 nM`**), `AUC24 = 6,953 ng·h/mL`, `t1/2 = 5.30 h`.
  - FIH SAD (`3–300 mg`, `NCT03309241`, `PMID:35647711` / `PMC9234956`) showed dose-proportional PK (`t1/2 = 4.3–6.1 h`, `Tmax = 2–6 h`, no food effect at `100 mg`). Human `%F` (`NCT04495140`) was not posted in CT.gov results (`rat %F = 11–39%`).
  - **Unbound Exposure**: Cynomolgus IVGTT (`PMC9234956`) reported `3.0 µM` total = `55 nM` unbound (`fu = 1.83%`, `~98.2%` bound), implying human unbound steady-state `Cmax` on the order of `~4.5–13.7 nM` at `40–120 mg BID` (if human `fu` is comparable).
- **BBB Penetration**: `MW 555.61`, `ALogP 4.89`, `PSA 113.50 Å²`, `1` Ro5 violation, carboxylic acid (`logD7.4 = 1.8`); high PSA and protein binding limit passive BBB access; zero human CSF PK reported.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4518483`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.31`, `38` bioactivities.
- **Targets vs. ROCK2**: Picomolar **GLP-1R** (`CHEMBL1784`) agonist (`EC50 = 0.04–0.12 nM`, `pChEMBL = 9.92–10.40`). Moderate **hERG (`CHEMBL240`)** inhibition (`IC50 = 4,300 nM` [`4.3 µM`], geometric mean 95% CI `3.3–4.7 µM`, range `2.6–9.3 µM`, `PMC9234956`, `PMID:40167442`). Zero `ROCK2` experimental bioactivity; docking `-11.184 kcal/mol`.
- **Safety Blockers**:
  1. **Probable DILI & Clinical Discontinuation**: Development terminated following a probable DILI case (`PMC12326921`); 3D primary human liver spheroids independently recapitulated danuglipron hepatotoxicity (`PMID:42418948`).
  2. **Severe GI Intolerance**: In Phase 2b (`NCT04707313`, `N=626`, `40–200 mg BID`, `PMC12326921`), only `39.3%` completed treatment (`~38%` discontinued due to AEs), with `77.4%` GI TEAEs (`51.4%` nausea, `31.3%` vomiting, `17%` diarrhea).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `20` metabolic/PK trials (`NCT04707313`, `NCT04495140`, `NCT03309241`, `NCT03538743`, etc.); `0` aging trials.
- **Conclusion**: Clinical discontinuation for probable DILI, `38%` AE dropout, `4.3 µM` hERG inhibition, low estimated unbound `Cmax` (`~4.5–13.7 nM`), and zero `ROCK2` potency compel `PK_SAFETY_BLOCK`.