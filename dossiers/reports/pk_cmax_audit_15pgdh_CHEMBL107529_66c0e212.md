<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL107529 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL107529` (CHEMBL107529)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `ASGPPKHUWWRTLM-UHFFFAOYSA-N` | **PubChem CID**: `9995378`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `307.4` Da | **ALogP**: `3.98` | **TPSA**: `34.2` A2
- **HBD / HBA / RotB**: `0 / 3 / 4` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7309`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `D(1A) dopamine receptor` (`CHEMBL2967`, Bos taurus): `Ki = 39000.0 nM`, pChEMBL=4.41 — Displacement of [3H]SCH-23390 from bovine striatal membrane Dopamine receptor D1 (PMID:10560741)
  - `D(2) dopamine receptor` (`CHEMBL217`, Homo sapiens): `Ki = 3400.0 nM`, pChEMBL=5.47 — Displacement of [3H]spiperone from human Dopamine receptor D2L expressed in CHO cells (PMID:10560741)
  - `D(2) dopamine receptor` (`CHEMBL217`, Homo sapiens): `Ki = 3200.0 nM`, pChEMBL=5.50 — Displacement of [3H]spiperone from human Dopamine receptor D2S expressed in CHO cells (PMID:10560741)
  - `D(3) dopamine receptor` (`CHEMBL234`, Homo sapiens): `Ki = 6800.0 nM`, pChEMBL=5.17 — Displacement of [3H]spiperone from human Dopamine receptor D3 expressed in CHO cells (PMID:10560741)
  - `D(4) dopamine receptor` (`CHEMBL219`, Homo sapiens): `Ki = 130.0 nM`, pChEMBL=6.89 — Displacement of [3H]spiperone from human Dopamine receptor D4.4 expressed in CHO cells (PMID:10560741)

#### 4. Exposure Assessment & Next Steps
Preclinical N-benzylpiperidinylpyrrole catalog compound (`CHEMBL107529`, `CID:9995378`, `PD179523`) from `PMID:10560741` (1999) with 0 human PK/trials. Although RDKit/ChEMBL structural alerts are 0 (MW 307.40, ALogP 3.98, TPSA 34.20 A2, Ro5=0, QED 0.7309), ChEMBL documents potent sub-micromolar human CNS GPCR off-target affinity at Dopamine D4.4 receptor (`CHEMBL219`, `[3H]spiperone` displacement `Ki = 130.0 nM`, `pChEMBL = 6.89`), alongside lower affinity at human D2S (`Ki = 3200.0 nM`), D2L (`Ki = 3400.0 nM`), D3 (`Ki = 6800.0 nM`), and bovine D1A (`Ki = 39000.0 nM`). Low TPSA (34.20 A2) and basic N-benzylpiperidine strongly favor BBB penetration and unscreened hERG/AChE risk.

**Recommendation**: **Safety block** (`PK_SAFETY_BLOCK`) — CNS dopaminergic D4 off-target potency (130 nM) and unscreened hERG/AChE liabilities on a brain-penetrant N-benzylpiperidine block chronic systemic advancement.