<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123283 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL123283` (`CHEMBL123283`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `15617880` (`2-Benzyl-5,7-dimethylnaphthalen-1-ol`) | **InChIKey**: `YRFBTYHHTFUJCZ-UHFFFAOYSA-N`
- **SMILES**: `Cc1cc(C)c2ccc(Cc3ccccc3)c(O)c2c1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `262.35` Da | **ALogP**: `4.753` | **TPSA**: `20.23` A^2 | **HBD/HBA**: `1/1` | **RotB**: `2`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.7061` | **Formal charge**: `0`
- **RDKit Alerts**: None (PAINS=0, BRENK=0, NIH=0)

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL123283`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL123283`.
- **EuropePMC (`"CHEMBL123283"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `3` total assay rows (`2` active).
- **ChEMBL Bioactivities (`n=3`)**:
- `CHEMBL312` Polyunsaturated fatty acid 5-lipoxygenase (Rattus norvegicus): `IC50 = 62.0 nM`, pChEMBL=7.21 (CHEMBL1124955, PMID:2104936)
- `CHEMBL375` Mus musculus (Mus musculus): `Inhibition = 44.0 %` (CHEMBL1124955, PMID:2104936)
- `CHEMBL312` Polyunsaturated fatty acid 5-lipoxygenase (Rattus norvegicus): `IC50 = 62.0 nM`, pChEMBL=7.21 (CHEMBL3044746, DOI:10.1007/s00044-013-0499-2)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Potent nanomolar inhibition of polyunsaturated fatty acid 5-lipoxygenase (`CHEMBL312`, `IC50 = 62.0 nM`, `pChEMBL = 7.21`, `PMID:2104936`) on the same arachidonic acid/eicosanoid cascade as 15-PGDH, plus topical in vivo activity (`44.0%` inhibition in mouse arachidonic acid ear edema, `CHEMBL375`). With `0` systemic human PK studies (series prototype DuP 654 was topical only) and potent 62 nM off-target activity, systemic exposure is unsafe and pharmacologically confounded.
