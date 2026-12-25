<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123937 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL123937` (`CHEMBL123937`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `10316192` (`1''-(2-Naphthylmethyl)spiro[1,2,3,4-tetrahydronaphthalene-2,4''-(hexahydropyridine)]-1-one;malate`) | **InChIKey**: `ZYQPFSVYWPFCAH-UHFFFAOYSA-N`
- **SMILES**: `O=C1c2ccccc2CCC12CCN(Cc1ccc3ccccc3c1)CC2`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `355.48` Da | **ALogP**: `5.251` | **TPSA**: `20.31` A^2 | **HBD/HBA**: `0/2` | **RotB**: `2`
- **Lipinski Ro5 violations**: `1` | **QED**: `0.6255` | **Formal charge**: `0`
- **RDKit Alerts**: CHEMBL_MLSMR: ['Ketone']

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL123937`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL123937`.
- **EuropePMC (`"CHEMBL123937"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `0` total assay rows (`0` active).
- **ChEMBL Bioactivities (`n=4`)**:
- `CHEMBL287` Sigma non-opioid intracellular receptor 1 (Homo sapiens): `Ki = 11.0 nM`, pChEMBL=7.96 (CHEMBL1127316, PMID:7905926)
- `CHEMBL217` D(2) dopamine receptor (Homo sapiens): `Ki > 10000.0 nM` (CHEMBL1127316, PMID:7905926)
- `CHEMBL2095200` Serotonin 2 (5-HT2) receptor (Homo sapiens): `Ki = 1969.0 nM`, pChEMBL=5.71 (CHEMBL1127316, PMID:7905926)
- `CHEMBL375` Mus musculus (Mus musculus): `ED50 > 10.0 mg.kg-1` (CHEMBL1127316, PMID:7905926)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Potent nanomolar sigma-1 receptor ligand (`CHEMBL287`, `Ki = 11.0 nM`, `pChEMBL = 7.96`, `PMID:7905926`; weak `5-HT2` `Ki = 1969.0 nM`, `D2 Ki > 10000.0 nM`), with very low `TPSA = 20.31` and `ALogP = 5.251` (1 Lipinski violation, CNS-penetrant; `CHEMBL_MLSMR: Ketone`). No human PK/Cmax/fu/%F data exist (`max_phase = null`, 0 CT.gov/OpenFDA hits), and 11 nM CNS sigma-1 off-target potency constitutes a safety block.
