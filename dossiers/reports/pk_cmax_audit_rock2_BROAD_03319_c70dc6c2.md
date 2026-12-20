<!-- task_key=pk_cmax_audit:rock2_BROAD_03319 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Perfluorodecalin -> ROCK2 (`rock2_BROAD_03319`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Formulation Route, Bioavailability, and Human Exposure
- **Clinical Use & Route**: Not an oral systemic drug (`oral=False`, `parenteral=False`, `topical=False` in ChEMBL; `OpenFDA` 404). Used clinically as a high-density liquid **intraoperative retinal endotamponade** (`NCT01959568`, PMID:41948107), topical supersaturated oxygen emulsion (PMID:36450767), and experimental enteral ventilation fluid (PMID:41118773).
- **Human Systemic Exposure (`PMID:41118773`, Phase 1 first-in-human, `N = 27`)**: Healthy adult males receiving `25–1,500 mL` intrarectal perfluorodecalin retained for 60 min showed **undetectable blood concentrations (`<1.0 µg/mL`, `<2.16 µM` at MW `462.07`)** with no serious adverse events.
- **PK & BBB Parameters**: Oral `%F`, steady-state plasma `Cmax`, plasma protein binding `%`, and human CSF concentrations are absent (insoluble, unabsorbed perfluorocarbon). `PSA = 0.00 Å²`, `ALogP = 5.51` (`1` Ro5 violation).

## 2. ChEMBL Properties, Target Gap, and Safety
- **ChEMBL (`CHEMBL1371129`, `PERFLUNAFENE`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=False`, `MW 462.07`, `ALogP 5.51`, `PSA 0.00`, `QED 0.42`, `10` total bioactivity records (only `1` weak hit: `TDP1 5,623 nM`, `pChEMBL = 5.25`), `0` mechanisms.
- **Target Gap**: Zero `ROCK2` bioactivity in ChEMBL or EuropePMC; chemically inert perfluorocarbon lacking H-bond donors/acceptors required for kinase hinge binding (`md_verdict: null`).
- **Safety**: Local transient bloating at `1,500 mL` intrarectal dosing (PMID:41118773); broader per- and polyfluoroalkyl substance (PFAS) class raises persistence/endocrine concerns (PMID:42931717, PMID:41833875).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `4` trials (`NCT06063005`, `NCT01959568` retinal detachment, `NCT00592280` pancreas preservation terminated, `NCT03668665` wound healing withdrawn), zero aging endpoints.
- **Conclusion**: Non-oral inert fluorocarbon with undetectable systemic exposure (`<1.0 µg/mL` even at `1.5 L` enteral dosing) and zero plausible ROCK2 engagement confirms `PK_LOW_EXPOSURE`.