<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02129 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: HTH-01-015 (`BROAD_02129`) -> NLRP3 (`nlrp3_BROAD_02129`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Regulatory & Clinical Status**: Preclinical kinase probe (`CHEMBL4303250`, PubChem `CID 78357766`, `max_phase=null`, `oral=false`; **OpenFDA = `0`**, **ClinicalTrials.gov = `0`**).
- **Human PK Gaps**: Across `45` EuropePMC hits (`2` indirect inflammasome/pyroptosis hits via NUAK1/Caspase-6 `PMID:38967580`), **zero human dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** data exist. Physicochemical parameters: `MW 468.57`, `ALogP 4.16`, `PSA 91.21 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.47`.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL4303250`)**: **Zero `NLRP3` bioactivity** (docking `-10.442 kcal/mol`, `md_verdict: null`). Selectively inhibits **`NUAK1` (`ARK5`, `CHEMBL5784`, `IC50 = 100.0 nM`, `pChEMBL = 7.00`)** with >100-fold selectivity over **`NUAK2` (`IC50 = 11,480.0 nM`)** and clean against 139 other kinases (`PMID:24171924` / `PMC3969223`, `PMID:33356242`).
- **Cellular & Biological Effects**: Reduces `U2OS` viability by **`38.6%` at `10 µM`** (MTT, ChEMBL) and impairs MEF/U2OS proliferation/migration (`PMC3969223`). NUAK1 inhibition suppresses NRF2 antioxidant gene expression and drives ROS-mediated immunogenic cell death (`PMID:39824180`), while alleviating myocardial I/R injury (`PMID:42324993`) and hepatic Caspase-6 pyroptosis (`PMID:38967580`).

## 3. Audit Conclusion
- Preclinical `100 nM` NUAK1 chemical tool with zero human PK (`Cmax`, `%F`, `fu`), zero direct `NLRP3` binding data, and unverified systemic tolerability classifies as `PK_LOW_EXPOSURE`.