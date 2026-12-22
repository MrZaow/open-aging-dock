<!-- task_key=pk_cmax_audit:cd38_BROAD_02129 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: HTH-01-015 (`BROAD_02129`) -> CD38 (`cd38_BROAD_02129`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Regulatory & Clinical Status**: Preclinical kinase probe (`CHEMBL4303250`, PubChem `CID 78357766`, `max_phase=null`, `oral=false`; **OpenFDA = `0`**, **ClinicalTrials.gov = `0`**).
- **Human PK Gaps**: Across `43–45` EuropePMC hits (`0` CD38-linked hits), **zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** exist. Physicochemical profile: `MW 468.57`, `ALogP 4.16`, `PSA 91.21 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.47`.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL4303250`)**: **Zero `CD38` bioactivity** (docking `-11.106 kcal/mol`, `STABLE_BINDER`, `RMSD 1.26 Å`). Characterized (`PMID:24171924` / `PMC3969223`) as a selective **`NUAK1` (`ARK5`, `CHEMBL5784`) inhibitor (`IC50 = 100.0 nM`, `pChEMBL = 7.00`)** with >100-fold selectivity over **`NUAK2` (`IC50 = 11,480.0 nM`, `pChEMBL = 4.94`)** and minimal inhibition across 139 other kinases (`PMID:33356242`).
- **Cellular & Biological Effects**: Reduces `U2OS` viability by **`38.6%` at `10 µM`** (MTT, ChEMBL) and inhibits MEF/U2OS proliferation and migration phenocopying `NUAK1` loss (`PMC3969223`). Recent studies show NUAK1 blockade downregulates NRF2 antioxidant defenses and provokes ROS-dependent cell death (`PMID:39824180`), while protecting against myocardial I/R injury (`PMID:42324993`).

## 3. Audit Conclusion
- Preclinical `100 nM` NUAK1 chemical tool with zero human PK (`Cmax`, `%F`, `fu`), zero `CD38` potency, and anti-proliferative/NRF2-suppressing off-target effects classifies as `PK_LOW_EXPOSURE`.