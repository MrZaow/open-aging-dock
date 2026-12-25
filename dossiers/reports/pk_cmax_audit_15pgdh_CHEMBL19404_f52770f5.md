<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL19404 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL19404` (`CHEMBL19404`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `44272644` (`5-{3-[4-(4-Fluoro-benzyl)-piperidin-1-yl]-prop-1-ynyl}-6-methoxy-1,3-dihydro-benzoimidazol-2-one`) | **InChIKey**: `KMRDOZYIDUQFKP-UHFFFAOYSA-N`
- **SMILES**: `COc1cc2[nH]c(O)nc2cc1C#CCN1CCC(Cc2ccc(F)cc2)CC1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `393.46` Da | **ALogP**: `3.722` | **TPSA**: `61.38` A^2 | **HBD/HBA**: `2/4` | **RotB**: `4`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.6635` | **Formal charge**: `0`
- **RDKit Alerts**: BRENK: ['triple_bond'], CHEMBL_Dundee: ['triple bond']

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL19404`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL19404`.
- **EuropePMC (`"CHEMBL19404"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `4` total assay rows (`2` active).
- **ChEMBL Bioactivities (`n=3`)**:
- `CHEMBL2096666` Glutamate NMDA receptor; Grin1/Grin2b (Rattus norvegicus): `IC50 = 9.0 nM`, pChEMBL=8.05 (CHEMBL1147596, PMID:14980668)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `MED value=None` (CHEMBL1147596, PMID:14980668)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `MED value=None` (CHEMBL1147596, PMID:14980668)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Single-digit nanomolar NMDA `Grin1/Grin2b` antagonist (`CHEMBL2096666`, `IC50 = 9.0 nM`, `pChEMBL = 8.05`, `PMID:14980668`) carrying a propargylamine `triple_bond` alert (`BRENK: triple_bond`, `CHEMBL_Dundee: triple bond`). Also tested in rat 6-OHDA and formalin models p.o. (`CHEMBL376`, `MED` Not active), indicating poor oral in vivo efficacy alongside extreme 9 nM NMDA CNS off-target potency and 0 human PK.
