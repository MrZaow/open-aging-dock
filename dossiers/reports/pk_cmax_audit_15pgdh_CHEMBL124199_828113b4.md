<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL124199 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL124199` (`CHEMBL124199`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `18973764` (`4-(3-(2-Benzyloxyphenyl)propyl]benzoic acid`) | **InChIKey**: `FHQODQOFYNUYNU-UHFFFAOYSA-N`
- **SMILES**: `O=C(O)c1ccc(CCCc2ccccc2OCc2ccccc2)cc1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `346.43` Da | **ALogP**: `5.139` | **TPSA**: `46.53` A^2 | **HBD/HBA**: `1/2` | **RotB**: `8`
- **Lipinski Ro5 violations**: `1` | **QED**: `0.6142` | **Formal charge**: `0`
- **RDKit Alerts**: None (PAINS=0, BRENK=0, NIH=0)

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL124199`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL124199`.
- **EuropePMC (`"CHEMBL124199"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `4` total assay rows (`4` active).
- **ChEMBL Bioactivities (`n=4`)**:
- `CHEMBL1811` Prostaglandin E2 receptor EP1 subtype (Homo sapiens): `Ki = 230.0 nM`, pChEMBL=6.64 (CHEMBL1136332, PMID:14552786)
- `CHEMBL1881` Prostaglandin E2 receptor EP2 subtype (Homo sapiens): `Ki = 150.0 nM`, pChEMBL=6.82 (CHEMBL1136332, PMID:14552786)
- `CHEMBL3710` Prostaglandin E2 receptor EP3 subtype (Homo sapiens): `Ki = 2300.0 nM`, pChEMBL=5.64 (CHEMBL1136332, PMID:14552786)
- `CHEMBL1836` Prostaglandin E2 receptor EP4 subtype (Homo sapiens): `Ki = 440.0 nM`, pChEMBL=6.36 (CHEMBL1136332, PMID:14552786)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Sub-micromolar antagonist across human PGE2 prostanoid receptors (`PMID:14552786`): `CHEMBL1881` EP2 (`Ki = 150.0 nM`, `pChEMBL = 6.82`), `CHEMBL1811` EP1 (`Ki = 230.0 nM`), `CHEMBL1836` EP4 (`Ki = 440.0 nM`), and `CHEMBL3710` EP3 (`Ki = 2300.0 nM`), plus `ALogP = 5.139` (1 Ro5 violation). Directly antagonizing EP2/EP1/EP4 negates 15-PGDH inhibition pharmacology and introduces broad human GPCR off-target liability with 0 human PK data.
