<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04208 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: TAK-593 -> 15-PGDH (`15pgdh_BROAD_04208`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status, Oral PK, and Exposure Profile
- **Development & Trials**: Unapproved, discontinued Phase 1 oral imidazo[1,2-b]pyridazine TKI (OpenFDA not found). Evaluated in `1` Phase 1 oral oncology safety/MTD trial (`NCT00773929`, `n=60`, COMPLETED, `hasResults=False`), with `0` aging trials and no subsequent Phase 2 advancement (recently reformulated only as topical ophthalmic eye drops for AMD in rodents, `PMID:37164692`, citing poor aqueous solubility).
- **PK Gaps & Slow-Dissociation Pharmacology**: **Zero quantitative human `Cmax`, `AUC`, `%F`, `t1/2`, `fu`, or CSF PK parameters** are published from `NCT00773929`. Preclinically (`PMID:23305239`), oral TAK-593 exhibited *"a low level of plasma exposure"*, yet **even after blood and tissue concentrations fell below the detectable limit, phospho-VEGFR2 remained almost completely suppressed** due to its two-step slow-binding kinetics (`dissociation t1/2 > 17 h`, `PMID:21182308`).

## 2. ChEMBL Properties, Picomolar VEGFR Potency, and Safety Risk
- **ChEMBL (`CHEMBL2180604`)**: `max_phase=1.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 445.48`, `ALogP 3.47`, `PSA 115.44 Å²` (poor passive BBB profile), `HBD 2`, `0` Ro5 violations, `QED 0.47`.
- **Picomolar Off-Target VEGFR/PDGFR Blockade vs. 15-PGDH**: Inhibits **VEGFR2 (`IC50 = 0.093–1.1 nM`, equilibrium `Ki* < 25 pM`)**, **HUVEC proliferation (`IC50 = 0.3 nM`)**, **VEGFR3 (`1.1 nM`)**, **VEGFR1 (`3.2 nM`)**, **PDGFRα (`4.3 nM`)**, **CSF1R (`10.0 nM`)**, and **RET (`Kd = 10.0 nM`)**. Zero `hERG` data and zero `15-PGDH` bioactivity (`25` ChEMBL records; docking `-10.011 kcal/mol`, `RMSD 2.713 Å`).

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `1` oncology trial (`NCT00773929`), `0` aging trials.
- **Conclusion**: Picomolar (`Ki* < 25 pM`, `>17 h` off-rate) pan-VEGFR/PDGFR/RET/CSF1R anti-angiogenic suppression—active even below detectable plasma levels—coupled with unquantified human PK and discontinued Phase 1 status enforces `PK_SAFETY_BLOCK`.