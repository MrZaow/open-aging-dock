<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03804 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Roluperidone (`CHEMBL4297605`, `MIN-101`, `CYR-101`; MW `366.44 g/mol`, `max_phase = 3.0`, `oral = False` in ChEMBL, `black_box_warning = 0`, `withdrawn_flag = False`) is an unapproved oral **5-HT2A (`Ki = 7.5 nM`) / 5-HT1A (`Ki = 7.53 nM`) / sigma-2 (`Ki = 8.19 nM`) antagonist** (`alpha1A` antagonist) developed for negative symptoms of schizophrenia (`OpenFDA 404`). Modified-release (MR) tablets were dosed orally at **32 mg or 64 mg once daily** in Phase 2b/3 (`NCT03397134`; `PMID:35211743`, `PMID:36933291`), with `16–64 mg` MR SAD/MAD (`NCT02232529`) and `4–16 mg` oral solution (`NCT03072056`) evaluated in Phase 1. Quantitative human oral `%F` is not published in retrieved EuropePMC, PubMed, or ChEMBL data.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No quantitative human plasma `Cmax` (`ng/mL`/`nM`), `t1/2`, or `%` PPB (`fu`) values are disclosed in retrieved EuropePMC/PubMed/CT.gov outputs. Given `32–64 mg/day` clinical dosing, systemic free levels suffice for `7.5–8.2 nM` CNS `5-HT2A`/`sigma-2` antagonism, whereas ChEMBL records **zero `15-PGDH` bioactivity** (`-10.355 kcal/mol` docking, `STABLE_BINDER`, `2.202 A` RMSD), leaving peripheral/CNS 15-PGDH target coverage unverified.

### BBB Penetration & Tissue Distribution
Favorable CNS physicochemical properties (`MW = 366.44`, `ALogP = 3.38`, `PSA = 40.62 A^2`, `HBD = 0`) enable central blood-brain barrier penetration as evidenced by clinical antipsychotic/negative-symptom activity (`PMID:35211743`), though quantitative human CSF concentrations are unpublished.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **7 trials** (**0 aging trials**). In Phase 3 **`NCT03397134`** (`N = 515`, 12-week double-blind + 40-week open-label), posted ECG results demonstrate **dose-dependent QTcF prolongation**: **`QTcF >450–480 ms`** occurred in **24/172 (`64 mg`)** vs **10/172 (`32 mg`)** vs **1/171 (`placebo`)**; **`QTcF >480–500 ms`** occurred in **2 (`64 mg`)** vs 0 (`32 mg`/placebo); and **`QTcF >500 ms`** occurred in **2 (`64 mg`)** vs 0 (`32 mg`/placebo). Phase 2b also reported QTc prolongation discontinuation and syncope (`PMC5475605`), and Phase 3 excluded **CYP2D6 poor and intermediate metabolizers** plus baseline `QTcF >430 ms` (males) or `>450 ms` (females) (`PMC9077422`; `NCT03072056`).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Dose-dependent **QTcF prolongation (`>450 ms` in 24/172 and `>500 ms` in 2 at 64 mg in `NCT03397134`), CYP2D6 poor-metabolizer exclusion**, unapproved regulatory status, and unpublished quantitative `Cmax`/`%F`/`fu` block chronic aging repurposing.