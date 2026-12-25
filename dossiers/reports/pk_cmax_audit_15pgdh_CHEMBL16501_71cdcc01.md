<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL16501 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL16501` (`CHEMBL16501`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `21829464` (`(2,4-dioxo-1H-quinazolin-3-yl) benzenesulfonate`) | **InChIKey**: `ZCTGEHUPKUFNOH-UHFFFAOYSA-N`
- **SMILES**: `O=c1[nH]c2ccccc2c(=O)n1OS(=O)(=O)c1ccccc1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `318.31` Da | **ALogP**: `0.507` | **TPSA**: `98.23` A^2 | **HBD/HBA**: `1/5` | **RotB**: `3`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.7584` | **Formal charge**: `0`
- **RDKit Alerts**: NIH: ['sulfonyl_heteroatom'], CHEMBL_MLSMR: ['Heteroaryl sulfonate', 'Hetero_hetero']

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL16501`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL16501`.
- **EuropePMC (`"CHEMBL16501"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `1` total assay rows (`0` active).
- **ChEMBL Bioactivities (`n=1`)**:
- `CHEMBL248` Neutrophil elastase (Homo sapiens): `K obs / 1 value=None` (CHEMBL1126498, DOI:10.1016/S0960-894X(00)80307-8)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Triggers multiple RDKit reactive/electrophilic structural alerts (`NIH: sulfonyl_heteroatom`, `CHEMBL_MLSMR: Heteroaryl sulfonate, Hetero_hetero`; SMARTS `nOS(=O)(=O)` confirmed). Its sole ChEMBL entry is a covalent inactivation rate assay (`K obs / 1`, value null) on human neutrophil elastase (`CHEMBL248`, `CHEMBL1126498`, `DOI:10.1016/S0960-894X(00)80307-8`). Reactive N-O sulfonate ester liability blocks systemic use; 0 human PK data exist.
