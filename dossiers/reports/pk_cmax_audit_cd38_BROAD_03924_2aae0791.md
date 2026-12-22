<!-- task_key=pk_cmax_audit:cd38_BROAD_03924 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SB-431542 (`BROAD_03924`) -> CD38 (`cd38_BROAD_03924`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Solubility/PK Liabilities, and Human PK Gaps
- **Regulatory & Clinical Status**: Canonical preclinical **ALK5/TGF-βR1** tool (`CHEMBL440084`, PubChem `CID 4521392`, `max_phase=null`, `oral=false`; **OpenFDA = `0`**, **ClinicalTrials.gov = `0`**).
- **Human PK & Preclinical Bioavailability Limits**: Despite `13,829` EuropePMC hits (`44` PubMed `[tiab]` PK hits), **zero human dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or human CSF PK** exist. Crucially, `PMID:33089693` documents that free **SB-431542 suffers from poor aqueous solubility and low bioavailability** in mice, requiring liposomal formulation (`SB-Lips`) to improve systemic AUC (`MW 384.40`, `ALogP 3.63`, `PSA 103.12 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.56`).

## 2. ChEMBL Potencies and Off-Target Safety Context
- **ChEMBL (`CHEMBL440084`)**: **Zero `CD38` bioactivity** (docking `-10.72 kcal/mol`, `STABLE_BINDER`, `RMSD 0.666 Å`). Potently inhibits **`TGF-βR1` (`ALK5`, `CHEMBL4439`, `Ki = 17.0 nM`, `IC50 = 66.0 nM`, `Kd = 170 nM`)**, **`TGF-βR2` (`IC50 = 66.0 nM`)**, **`CK1α` (`Ki = 100.0 nM`)**, **`CK1δ/ε` (`147–174 nM`)**, and **`ALK4` (`Kd = 190 nM`)**, plus weak `RSK1` (`1.3 µM`) and `CYP2C19` (`2.51 µM`).
- **Safety Context**: Cytotoxic to human embryo lung fibroblasts (`55%` at `30 µM`, ChEMBL); systemic chronic `17 nM` TGF-β/ALK4/5/7 blockade risks immune dysregulation (`PMID:43102048`) and class-associated valvulopathy.

## 3. Audit Conclusion
- Poor solubility/low bioavailability (`PMID:33089693`), zero human PK, zero `CD38` activity, and `17 nM` ALK5 off-target potency enforce `PK_LOW_EXPOSURE`.