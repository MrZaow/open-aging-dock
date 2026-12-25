<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL124717 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL124717` (`CHEMBL124717`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `44348541` (`(E)-3-{3-[(Methyl-phenethyl-carbamoyl)-methyl]-phenyl}-acrylic acid`) | **InChIKey**: `INYZHNXCHJHYNF-ZHACJKMWSA-N`
- **SMILES**: `CN(CCc1ccccc1)C(=O)Cc1cccc(/C=C/C(=O)O)c1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `323.39` Da | **ALogP**: `3.028` | **TPSA**: `57.61` A^2 | **HBD/HBA**: `1/2` | **RotB**: `7`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.7969` | **Formal charge**: `0`
- **RDKit Alerts**: BRENK: ['Michael_acceptor_1'], CHEMBL_Dundee: ['Michael acceptor'], CHEMBL_MLSMR: ['vinyl michael acceptor1']

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL124717`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL124717`.
- **EuropePMC (`"CHEMBL124717"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `3` total assay rows (`3` active).
- **ChEMBL Bioactivities (`n=2`)**:
- `CHEMBL2095160` Leukotriene B4 receptor (Homo sapiens): `IC50 = 5.3 nM`, pChEMBL=8.28 (CHEMBL1129645, PMID:8809163)
- `CHEMBL3911` Leukotriene B4 receptor 1 (Homo sapiens): `IC50 = 50.0 nM`, pChEMBL=7.30 (CHEMBL1129645, PMID:8809163)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Potent nanomolar leukotriene B4 receptor antagonist (`CHEMBL2095160`, `IC50 = 5.3 nM`, `pChEMBL = 8.28`; human PMN `CHEMBL3911`, `IC50 = 50.0 nM`, `pChEMBL = 7.30`, `PMID:8809163`) AND carries a reactive cinnamic acid Michael acceptor structural alert (`BRENK: Michael_acceptor_1`, `CHEMBL_Dundee: Michael acceptor`, `CHEMBL_MLSMR: vinyl michael acceptor1`). Dual potent eicosanoid GPCR off-target and electrophilic reactivity block advancement.
