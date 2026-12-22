<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01979 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GNF-2 (`BROAD_01979`) -> 15-PGDH (`15pgdh_BROAD_01979`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Regulatory & Clinical Status**: First-generation preclinical allosteric **Bcr-Abl** myristoyl-pocket probe (`CHEMBL483847`, PubChem `CID 5311510`, `max_phase=null`, `oral=false`; **OpenFDA = `0`**, **ClinicalTrials.gov = `0`**). Superseded in clinical oncology by GNF-5 and FDA-approved asciminib (`PMID:32606014`, `PMID:39467980`).
- **Human PK Gaps**: Across `474` EuropePMC hits (`9` focused `[tiab]` PK/tox PubMed hits), **zero human dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** data exist. Physicochemical profile (`MW 374.32`, `ALogP 3.88`, `PSA 90.13 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.71`) is drug-like, though systemic human exposure was never established.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL483847`)**: **Zero `15-PGDH` bioactivity** (`docking -10.624 kcal/mol`, **`MARGINAL_BINDER`, `RMSD = 3.863 Å`**). Potently binds **Bcr-Abl fusion protein (`CHEMBL2096618`)**: **`Kd = 92.0 nM`** (`pChEMBL = 7.04`), **`EC50 = 140.0 nM`**, **`IC50 = 267.0 nM`**, with weak off-target mouse `ROR-γ` (`5.62 µM`) (`PMID:16415863`, `PMID:20828158`).
- **Cellular & Off-Target Profile**: Drives potent on-target antiproliferation in Bcr-Abl-transformed leukemia cells (`32D-p210 IC50 = 138 nM`, `Ba/F3-p210 IC50 = 138 nM`, `SUP-B15 IC50 = 268 nM`, `K562 IC50 = 273 nM`), whereas non-Bcr-Abl lines are >10–50× less sensitive (`3.25–8.04 µM`). Spares human ovarian follicles (`PMID:30237472`) and ex vivo human platelets (`PMID:39893011`), though suppresses osteoclast proliferation/bone resorption and induces osteoclast apoptosis via M-CSFR/NF-κB (`PMID:24130113`).

## 3. Audit Conclusion
- Preclinical tool compound lacking human clinical PK (`Cmax`, `%F`, `fu`), marginal MD stability (`3.86 Å`), zero `15-PGDH` potency, and `92–140 nM` Bcr-Abl off-target activity warrant `PK_LOW_EXPOSURE`.