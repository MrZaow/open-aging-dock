<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL14751 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL14751` (`CHEMBL14751`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 / Catalog | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `WTBSHZPSBBMFFV-UHFFFAOYSA-N` | **PubChem CID**: `54681274` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `338.43` Da | **ALogP**: `4.92` | **TPSA**: `50.44` A2 | **HBD/HBA**: `1/4` | **RotB**: `4`
- **Ro5 Violations**: `0` | **QED**: `0.686` | **Fsp3**: `0.15` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Human immunodeficiency virus type 1 protease` (Human immunodeficiency virus 1): `IC50 = 260.0 nM` (CHEMBL1149949, no PMID) — In vitro inhibitory activity against HIV-1 protease(PR).

#### 4. PK/Exposure & Safety Assessment
ChEMBL (CHEMBL1149949) documents potent sub-micromolar inhibition of HIV-1 protease (IC50 = 260.0 nM) for this 3-(benzylthio)-4-hydroxy-2H-pyran-2-one derivative, alongside high lipophilicity (ALogP 4.92) and 0 human PK/ADME data. Sub-micromolar protease off-target potency without selectivity profiling triggers a preclinical safety/off-target block.
