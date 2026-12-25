<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL19590 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL19590` (`CHEMBL19590`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `44272970` (`5-(3-(4-(4-fluorobenzylidene)piperidin-1-yl)prop-1-ynyl)-1H-benzo[d]imidazol-2(3H)-one`) | **InChIKey**: `SBRPTGBTESGCHP-UHFFFAOYSA-N`
- **SMILES**: `Oc1nc2cc(C#CCN3CCC(=Cc4ccc(F)cc4)CC3)ccc2[nH]1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `361.42` Da | **ALogP**: `3.939` | **TPSA**: `52.15` A^2 | **HBD/HBA**: `2/3` | **RotB**: `2`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.68` | **Formal charge**: `0`
- **RDKit Alerts**: BRENK: ['triple_bond'], CHEMBL_Dundee: ['triple bond']

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL19590`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL19590`.
- **EuropePMC (`"CHEMBL19590"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `8` total assay rows (`2` active).
- **ChEMBL Bioactivities (`n=5`)**:
- `CHEMBL2096666` Glutamate NMDA receptor; Grin1/Grin2b (Rattus norvegicus): `IC50 = 142.0 nM`, pChEMBL=6.85 (CHEMBL1147596, PMID:14980668)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `MED value=None` (CHEMBL1147596, PMID:14980668)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `MED value=None` (CHEMBL1147596, PMID:14980668)
- `CHEMBL1907603` Glutamate NMDA receptor; GRIN1/GRIN2B (Homo sapiens): `Ratio IC50 = 2.5` (CHEMBL1221329, PMID:20692832)
- `CHEMBL1907603` Glutamate NMDA receptor; GRIN1/GRIN2B (Homo sapiens): `Ratio IC50 = 0.1` (CHEMBL1221329, PMID:20692832)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Potent human NMDA `GRIN1/GRIN2B` antagonist (`CHEMBL1907603`, `Ratio IC50 = 0.1` vs ifenprodil in oocytes and `2.5` in binding, `PMID:20692832`) and rat `Grin1/Grin2b` (`CHEMBL2096666`, `IC50 = 142.0 nM`, `pChEMBL = 6.85`, `PMID:14980668`), with BBB-permeant `TPSA = 52.15` and `triple_bond` alert (`BRENK: triple_bond`, `CHEMBL_Dundee: triple bond`). Inactive p.o. in rat 6-OHDA/formalin (`CHEMBL376`), 0 human PK, and potent human NMDA CNS off-target liability enforce a safety block.
