<!-- task_key=pk_cmax_audit:cd38_BROAD_01654 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ER-50891 -> CD38 (`cd38_BROAD_01654`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status and PK Data Availability
- **Identity & Status**: Unapproved preclinical quinoline-pyrrole `RARalpha` antagonist (`BROAD_01654`, PubChem `CID 10094345`, `LSGNKLDHMQVTEK-UHFFFAOYSA-N`, `CHEMBL20066`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **PK Gaps**: Zero human or quantitative animal PK (`Cmax`, oral `%F`, `fu`/PPB, `t1/2`, `CL`, BBB/CSF) exists across ChEMBL, OpenFDA, and EuropePMC. `PMID:37154197` reported only that `ER-50891` was stable in male mouse liver microsomes and tested for male contraception, without publishing plasma `Cmax` or `%F`.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL20066`)**: `MW 432.52`, **`ALogP 7.39`** (`1` Ro5 violation; extreme lipophilicity predicting poor aqueous solubility and high PPB), `PSA 65.98 Å²`, `HBD 2`, `QED 0.30`, `23` bioactivities (`2` with `pChEMBL`).
- **Primary Targets vs. CD38**: Zero experimental `CD38` activity (`-10.854 kcal/mol`, `STABLE_BINDER`, `2.167 Å` RMSD). Potently and selectively antagonizes **`RARalpha` (`IC50 = 31.2 nM`, `pChEMBL = 7.51`; `HL-60` differentiation `IC50 = 6.4 nM`, `PMID:11354380`)**, with `>95×` selectivity over `RARbeta/gamma` (`IC50 > 3,000 nM`). Rescues BMP-2 osteoblastogenesis from ATRA suppression (`PMID:32158187`).
- **Safety Notes**: Non-cytotoxic in Vero-E6 (`CC50 > 33,000 nM`, `CHEMBL4495565`) and `0` `hERG` alerts, though chronic `RARalpha` blockade caused transient spermatogenesis suppression in male mice (`PMID:37154197`).

## 3. Conclusion
- Extreme lipophilicity (`ALogP 7.39`), complete absence of human and quantitative plasma PK (`Cmax`, `%F`, `fu`), `6.4–31.2 nM` `RARalpha` off-target potency, and zero `CD38` evidence establish `PK_LOW_EXPOSURE`.