<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL26527 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL26527` (`CHEMBL26527`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 / Catalog | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `CITKJEQFKGAKJI-UHFFFAOYSA-N` | **PubChem CID**: `9998563` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `359.41` Da | **ALogP**: `3.2` | **TPSA**: `101.3` A2 | **HBD/HBA**: `2/5` | **RotB**: `4`
- **Ro5 Violations**: `0` | **QED**: `0.7447` | **Fsp3**: `0.176` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Endothelin-1 receptor` (Rattus norvegicus): `IC50 = 3400.0 nM` (CHEMBL1128243, PMID:7861414) — Inhibition of [125I]endothelin-l binding to endothelin A receptor of rat thoracic aorta smooth muscle cells
  - `Endothelin-1 receptor` (Rattus norvegicus): `IC50 = 3400.0 nM` (CHEMBL1128709, PMID:7731020) — Antagonism of [125 I]ET-1 binding to the rat endothelin receptor in vascular smooth muscle VSM-A10 cells.

#### 4. PK/Exposure & Safety Assessment
ChEMBL (CHEMBL1128243 / PMID:7861414 and CHEMBL1128709 / PMID:7731020) records only micromolar antagonism/binding at the rat Endothelin-1 (ETA) receptor (IC50 = 3400.0 nM). There are 0 human bioactivities, 0 clinical trials, 0 OpenFDA records, 0 human PK parameters (Cmax, fu, %F, t1/2 N/A), and 0 RDKit PAINS/Brenk alerts (TPSA 101.30 A2, MW 359.41, ALogP 3.20, Ro5=0).
