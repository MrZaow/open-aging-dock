<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04681 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: WAY-600 (`BROAD_04681`) -> NLRP3 (`nlrp3_BROAD_04681`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Regulatory & Clinical Status**: Preclinical pyrazolopyrimidine kinase inhibitor (`CHEMBL583194`, PubChem `CID 25229526`, `max_phase=null`, `oral=false`; **OpenFDA = `0`**, **ClinicalTrials.gov = `0`**).
- **Human PK Gaps**: Across `5` PubMed `[tiab]` articles (`87` total EuropePMC hits), **zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** data exist; mouse xenograft studies used **intraperitoneal (`i.p.`)** administration (`PMID:27107695`, `PMID:26381179`). Physicochemical properties: `MW 494.60`, `ALogP 4.04`, `PSA 87.99 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.39`.

## 2. ChEMBL Potencies and Cytotoxic/Antiproliferative Blockers
- **ChEMBL (`CHEMBL583194`)**: **Zero `NLRP3` bioactivity** (docking `-9.768 kcal/mol`, `MARGINAL_BINDER`, `RMSD 3.537 Å`). Potently inhibits **`mTOR` (`CHEMBL2842`, `IC50 = 9.0 nM`, `pChEMBL = 8.05`)**, **`Aurora kinase B` (`CHEMBL2185`, `IC50 = 250.0 nM`, `pChEMBL = 6.60`)**, and `PI3Kα` (`IC50 = 1,962 nM`) (`PMID:19848404`).
- **Cytotoxicity & Pro-Apoptotic Blockers (`PMID:19584280`, `PMID:27107695`, `PMID:26381179`)**: Acutely blocks both mTORC1 (`P-S6K1`) and mTORC2 (`P-AKT S473`), triggering **G1 cell-cycle arrest, repression of global protein synthesis, and caspase-dependent apoptosis** in cancer and primary cells (`PMID:19584280`, `PMID:27107695`), with direct **`Vero-E6` cytotoxicity `CC50 = 9,550.0 nM`** in ChEMBL (`99.1%` Caco-2 assay activity at `10 µM`). Concurrent `250 nM` Aurora B inhibition poses mitotic/aneuploidy toxicity.

## 3. Audit Conclusion
- `9.0 nM` dual mTORC1/2 + `250 nM` Aurora B antiproliferative/pro-apoptotic toxicity (`Vero CC50 9.55 µM`), marginal docking MD (`3.54 Å`), zero human PK, and zero `NLRP3` activity enforce `PK_SAFETY_BLOCK`.