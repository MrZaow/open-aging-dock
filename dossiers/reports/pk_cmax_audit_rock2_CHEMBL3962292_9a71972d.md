<!-- task_key=pk_cmax_audit:rock2_CHEMBL3962292 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Labuxtinib -> ROCK2 (`rock2_CHEMBL3962292`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Listed in ChEMBL as Phase 2 (`CHEMBL3962292`, `max_phase=2.0`, `oral=false`, `first_approval=None`, INN `129`), but **no human clinical data are publicly accessible**: `OpenFDA` returned `404` (`0` FAERS), `ClinicalTrials.gov v2` returned **`0` trials**, and ChEMBL lists `0` drug indications.
- **PK Parameters (%F, Cmax, Unbound Fraction)**: **Zero human dosing, `%F`, `Cmax`, `AUC`, `t1/2`, or `fu` data** exist in EuropePMC. Strictly searching `"labuxtinib"` yields only `2` articles (`PMID:42636923`, a 2026 SPR/LiP-MS/MD structural characterization on inactive c-KIT; `PMID:42582698`, a 2026 fluoroalkyl chemistry review).
- **BBB / Physicochemical Profile**: `MW 377.38`, `ALogP 3.77`, `PSA 85.32 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.59`. Zero experimental BBB, CSF, or brain PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3962292`)**: `black_box_warning=0`, `withdrawn_flag=false`, `4` bioactivities (all on **c-KIT**, `CHEMBL1936`, from `CHEMBL3886388`).
- **On-Target Potency vs. ROCK2**: Potent Type II **Mast/stem cell growth factor receptor Kit (`CHEMBL1936`)** inhibitor (`IC50 = 20.0–58.0 nM`, `pChEMBL = 7.24–7.70`; `PMID:42636923`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.018 kcal/mol`.
- **Safety**: Zero clinical safety, hERG, or human tolerability data are available in any of the four queried APIs; chronic c-KIT inhibition carries known hematologic/melanocyte class liabilities if dosed systemically.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` CT.gov trials.
- **Conclusion**: Complete absence of human clinical dosing, `%F`, total/unbound `Cmax`, CSF/BBB measurements, and experimental `ROCK2` potency across all four APIs enforces `PK_LOW_EXPOSURE`.