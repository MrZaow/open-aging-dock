<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL19337 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL19337` (`CHEMBL19337`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `13972329` (`3-[3-methyl-4-[(E)-2-naphthalen-1-ylethenyl]pyridin-1-ium-1-yl]propanoic acid`) | **InChIKey**: `SZWQETPEJQKAPG-MDZDMXLPSA-O`
- **SMILES**: `Cc1c[n+](CCC(=O)O)ccc1/C=C/c1cccc2ccccc12`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `318.4` Da | **ALogP**: `4.081` | **TPSA**: `41.18` A^2 | **HBD/HBA**: `1/1` | **RotB**: `5`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.7202` | **Formal charge**: `1`
- **RDKit Alerts**: BRENK: ['quaternary_nitrogen_1'], CHEMBL_Dundee: ['quaternary nitrogen'], CHEMBL_MLSMR: ['b-carbonyl quaternary nitrogen', 'Dye 25']

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL19337`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL19337`.
- **EuropePMC (`"CHEMBL19337"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `0` total assay rows (`0` active).
- **ChEMBL Bioactivities (`n=3`)**:
- `CHEMBL3945` Choline O-acetyltransferase (Rattus norvegicus): `IC50 = 45000.0 nM`, pChEMBL=4.35 (CHEMBL1124246, PMID:3336013)
- `CHEMBL3199` Acetylcholinesterase (Rattus norvegicus): `IC50 = 750000.0 nM` (CHEMBL1124246, PMID:3336013)
- `CHEMBL612545` Unchecked (N/A): `Ratio = 17.0` (CHEMBL1124246, PMID:3336013)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_LOW_EXPOSURE`)**: Permanently charged quaternary 4-styrylpyridinium propanoic acid zwitterion (`formal_charge = +1`; RDKit flags `BRENK: quaternary_nitrogen_1`, `CHEMBL_Dundee: quaternary nitrogen`, `CHEMBL_MLSMR: b-carbonyl quaternary nitrogen, Dye 25`). ChEMBL records only weak rat ChAT (`CHEMBL3945`, `IC50 = 45000.0 nM`, `pChEMBL = 4.35`, `PMID:3336013`) and AChE (`CHEMBL3199`, `IC50 = 750000.0 nM`) inhibition. With 0 human PK/Cmax/fu/%F and permanent cationic charge preventing passive oral absorption and cytosolic 15-PGDH access, classify as `PK_LOW_EXPOSURE`.
