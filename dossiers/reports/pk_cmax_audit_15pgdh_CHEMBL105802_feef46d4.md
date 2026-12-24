<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL105802 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL105802` (CHEMBL105802)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `QGOAMMIGXAHGDL-UHFFFAOYSA-N` | **PubChem CID**: `44335244`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `319.41` Da | **ALogP**: `3.13` | **TPSA**: `39.34` A2
- **HBD / HBA / RotB**: `1 / 2 / 3` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.8055`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Mitogen-activated protein kinase 14` (`CHEMBL260`, Homo sapiens): `IC50 = 1540.0 nM`, pChEMBL=5.81 — Inhibition of Mitogen-activated protein kinase p38 alpha (PMID:12941340)
  - `Unchecked` (`CHEMBL612545`, N/A): `IC50 = 4700.0 nM`, pChEMBL=5.33 — Inhibition of p38 MAPK (PMID:18406015)

#### 4. Exposure Assessment & Next Steps
Preclinical (4-benzylpiperazin-1-yl)(1H-indol-4-yl)methanone (`CHEMBL105802`, `CID:44335244`) from `PMID:12941340` (2003) and `PMID:18406015` (2008), with 0 human PK/trials. RDKit descriptors show MW 319.41, ALogP 3.13, TPSA 39.34 A2, HBD 1, HBA 2, RotB 3, Ro5=0, QED 0.8055, and 0 PAINS/Brenk/ChEMBL alerts. ChEMBL records micromolar inhibition of human **p38alpha MAPK (`CHEMBL260`, `IC50 = 1540.0 nM`, `pChEMBL = 5.81`)** and p38 MAPK (`IC50 = 4700.0 nM`, `pChEMBL = 5.33`). While >1 uM on p38alpha, unbound concentrations reaching ~1.5 uM would impair p38-dependent satellite-cell/muscle regeneration signaling; zero human PK or 15-PGDH data exist.

**Recommendation**: Measure human 15-PGDH IC50 to verify >=50-100x selectivity over human p38alpha MAPK (1.54 uM), alongside hERG, HLM CLint, and plasma fu.