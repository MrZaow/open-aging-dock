<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02538 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lixivaptan -> NLRP3 (`nlrp3_BROAD_02538`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability, and Human Plasma Exposure
- **Clinical Dosing Regimen**: Investigational oral non-peptide vaptan dosed at `25–100 mg QD` in Phase 3 hyponatremia (`NCT00876798`, `NCT00578695`, PMID:22932122, PMID:22932119) and `100–200 mg BID` in Phase 3 ADPKD (`NCT04064346`). Not FDA-approved (`OpenFDA` 404).
- **Human Oral Cmax (`NCT03487913` ELiSA Phase 2 ADPKD, `N = 31`)**:
  - Low dose: Day 1 `156.9–211.5 ng/mL` (`331–446 nM` at MW `473.94`), **Day 7 steady-state `Cmax = 258.8–339.5 ng/mL` (`546–716 nM`)** (`RCmax = 1.69–1.77`).
  - High dose: Day 1 `656.8–1,007 ng/mL` (`1.39–2.12 µM`), **Day 7 steady-state `Cmax = 1,211–1,582 ng/mL` (`2.56–3.34 µM`)** (`RCmax = 2.09–2.29`).
- **%F, PPB, & BBB**: Quantitative human `%F`, plasma protein binding `%` (likely high given `ALogP 6.05`), and CSF concentrations were not reported in retrieved records (`PSA 54.34 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL49429`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=False`, `MW 473.94`, **`ALogP 6.05` (`1` Ro5 violation)**, `PSA 54.34`, `QED 0.39`.
- **Targets vs. NLRP3**: Ultra-potent **Vasopressin V2 receptor** (`CHEMBL1790`, `Ki = 2.3 nM`, `pChEMBL = 8.64`; rat V2R `IC50 = 0.5 nM`) and **V1a receptor** (`CHEMBL1889`, `Ki = 44.0 nM`) antagonist; weak oxytocin receptor binding (`IC50 = 519 nM`). Zero experimental `NLRP3` bioactivity in ChEMBL (`2,017` records) or EuropePMC.
- **Safety & Regulatory Blockers**:
  1. **On-Target Aquaretic & Electrolyte Toxicity**: Induces `1.8–3.9 L/24h` solute-free diuresis (`PMID:16630999`), driving dehydration, hypernatremia, and rapid sodium-correction neurotoxicity (PMID:22932119); vaptans increase AEs `3.97-fold` in cirrhosis (PMID:22908905).
  2. **Vaptan DILI Surveillance & Trial Termination**: Idiosyncratic DILI class risk (PMID:39495155, PMID:31888044) required dedicated `ALT >3×/5× ULN` monitoring in `NCT04064346` and `NCT05208866`; Phase 3 `NCT04064346` was **TERMINATED** and `NCT03717181` is `NO_LONGER_AVAILABLE`.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` total trials (`0` in aging search; `NCT00876798` included elderly outpatients).
- **Conclusion**: Micromolar total `Cmax` (`0.55–3.34 µM`) maximally blocks `AVPR2` (`2.3 nM`) and `AVPR1A` (`44 nM`), causing intense aquaresis, hypernatremia risk, and vaptan DILI liability with unapproved/terminated Phase 3 status (`PK_SAFETY_BLOCK`).