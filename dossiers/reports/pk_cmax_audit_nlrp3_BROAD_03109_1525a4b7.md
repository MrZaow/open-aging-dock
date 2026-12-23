<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03109 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: NVP-ADW742 -> NLRP3 (`nlrp3_BROAD_03109`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical Novartis pyrrolopyrimidine kinase inhibitor (`max_phase=null`; `0` CT.gov trials; OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or quantitative BBB PK data** are published in EuropePMC, ChEMBL, or CT.gov. Oral dietary administration in 13-month-old C57BL/6 mice improved healthspan by 93 days (`p=0.02`, 2026 study) and oral/xenograft dosing suppressed multiple myeloma (`PMID:15050914`), without published `Cmax` or `%F` values in retrieved abstracts. High lipophilicity (`ALogP 5.31`, `1` Ro5 violation; `MW 453.59`, `PSA 69.20 A^2`, `HBD 1`) implies extensive plasma protein binding and low unbound fraction.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1988370`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `1` Ro5 violation (`ALogP 5.31 > 5`), `QED 0.41`, `0` hERG records.
- **Targets vs. NLRP3**: Broad-spectrum tyrosine/serine-threonine kinase inhibitor (`30` potent ChEMBL records): **`FLT3` (`Ki = 25.12 nM`)**, **insulin receptor `INSR` (`Ki = 39.81 nM`)**, **`LCK` (`199.5 nM`)**, **`BLK` (`199.5 nM`)**, **`IGF1R` (`Ki = 199.5 nM`)**, **`RPS6KB1` (`251.2 nM`)**, **`LYN` (`316.2 nM`)**, **`FLT1`/`VEGFR1` (`398.1 nM`)**, and `KIT`/`CSF1R`/`PLK4`/`CSNK1D` (`1,000 nM`). Zero experimental `NLRP3` bioactivity; docking `-9.479 kcal/mol` (`STABLE_BINDER`, `1.94 A` RMSD).
- **Safety / Off-Target Liability**: Inhibits proliferation and induces apoptosis in SCLC (`IC50 = 0.1–0.5 uM`, `PMID:15141010`), Ewing sarcoma (`IC50 = 0.55–1.4 uM`, `PMID:16740780`), and multiple myeloma (`PMID:15050914`), impairs fin tissue regeneration (`PMID:20179093`), and carries `39.8 nM` `INSR` metabolic/dysglycemic and `25.1 nM` `FLT3` hematologic off-target liabilities.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Absence of human PK (`Cmax`/`%F`/`fu`), `ALogP 5.31` Ro5 violation, and `25–200 nM` `FLT3/INSR/IGF1R` polypharmacology with `0.1–1.4 uM` cellular cytotoxicity yield `PK_LOW_EXPOSURE`.