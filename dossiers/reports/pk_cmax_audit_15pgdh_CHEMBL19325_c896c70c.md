<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL19325 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL19325` (`CHEMBL19325`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `13972332` (`2-[3-methyl-4-[(E)-2-naphthalen-1-ylethenyl]pyridin-1-ium-1-yl]acetamide`) | **InChIKey**: `UWAIEWBPAPCNJN-MDZDMXLPSA-O`
- **SMILES**: `Cc1c[n+](CC(N)=O)ccc1/C=C/c1cccc2ccccc12`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `303.39` Da | **ALogP**: `3.091` | **TPSA**: `46.97` A^2 | **HBD/HBA**: `1/1` | **RotB**: `4`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.7397` | **Formal charge**: `1`
- **RDKit Alerts**: BRENK: ['quaternary_nitrogen_1'], CHEMBL_Dundee: ['quaternary nitrogen'], CHEMBL_MLSMR: ['Dye 25'], CHEMBL_Glaxo: ['R16 beta carbonyl quaternary Nitrogen']

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL19325`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL19325`.
- **EuropePMC (`"CHEMBL19325"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `0` total assay rows (`0` active).
- **ChEMBL Bioactivities (`n=3`)**:
- `CHEMBL3945` Choline O-acetyltransferase (Rattus norvegicus): `IC50 = 340.0 nM`, pChEMBL=6.47 (CHEMBL1124246, PMID:3336013)
- `CHEMBL3199` Acetylcholinesterase (Rattus norvegicus): `IC50 = 45000.0 nM`, pChEMBL=4.35 (CHEMBL1124246, PMID:3336013)
- `CHEMBL612545` Unchecked (N/A): `Ratio = 132.0` (CHEMBL1124246, PMID:3336013)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Permanently charged quaternary styrylpyridinium cation (`formal_charge = +1`, MPP+-like core) inhibiting choline O-acetyltransferase (`CHEMBL3945`, `IC50 = 340.0 nM`, `pChEMBL = 6.47`, `PMID:3336013`; `AChE IC50 = 45000.0 nM`). Triggers `BRENK: quaternary_nitrogen_1`, `CHEMBL_Dundee: quaternary nitrogen`, `CHEMBL_Glaxo: R16 beta carbonyl quaternary Nitrogen`, and `CHEMBL_MLSMR: Dye 25`. Sub-micromolar ChAT off-target plus quaternary MPP+-like alerts enforce a safety block (and block passive cytosolic entry).
