<!-- task_key=pk_cmax_audit:rock2_CHEMBL2104455 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Ciltoprazine -> ROCK2 (`rock2_CHEMBL2104455`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Listed in ChEMBL as Phase 2 (`CHEMBL2104455`, `max_phase=2.0`, `oral=false`, `first_approval=None`), but **completely uncharacterized in public clinical/regulatory APIs**: `OpenFDA` returned `404` (`0` FAERS reports), `ClinicalTrials.gov v2` returned **`0` trials**, and ChEMBL holds `0` clinical indications and `0` documented mechanisms.
- **PK Parameters (%F, Cmax, Unbound Fraction)**: **Zero quantitative or qualitative human PK data** (`dose`, `%F`, `Cmax`, `AUC`, `t1/2`, or `fu`) were found in EuropePMC (`2` hits strictly for `"ciltoprazine"`, neither reporting ciltoprazine PK: `PMID:35081108` is a CYP2C9 ML virtual-screening paper, and the second is a 2007 plant-growth patent).
- **BBB / Physicochemical Profile**: Benzoylurea-piperazine derivative (`MW 444.96`, `ALogP 3.31`, `PSA 73.91 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.64`), consistent with theoretical passive permeability, but zero experimental BBB, CSF, or brain-to-plasma data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2104455`)**: `black_box_warning=0`, `withdrawn_flag=false`, **`0` experimental bioactivity records (`total_pchembl_activities = 0`)**, `0` ChEMBL drug warnings, and `0` ChEMBL documents.
- **Target Gap vs. ROCK2**: Zero experimental `ROCK2` or kinase bioactivity in ChEMBL; only computational docking (`-9.853 kcal/mol`).
- **Safety**: Zero human clinical safety, hERG, or toxicology data retrieved across ChEMBL, OpenFDA, CT.gov, or EuropePMC.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` trials on ClinicalTrials.gov v2.
- **Conclusion**: Complete absence of human dosing, `%F`, total/unbound `Cmax`, CSF/BBB measurements, clinical safety records, and experimental `ROCK2` potency across all four live APIs enforces `PK_LOW_EXPOSURE`.