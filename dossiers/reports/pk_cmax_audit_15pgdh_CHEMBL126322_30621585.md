<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL126322 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL126322` (`CHEMBL126322`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `10497674` (`1-(2-chlorophenyl)-4-[[(1S,2S)-2-(4-fluorophenyl)cyclopropyl]methyl]piperazine`) | **InChIKey**: `QMFFGHVNSGLLRV-SJLPKXTDSA-N`
- **SMILES**: `Fc1ccc([C@H]2C[C@@H]2CN2CCN(c3ccccc3Cl)CC2)cc1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `344.86` Da | **ALogP**: `4.405` | **TPSA**: `6.48` A^2 | **HBD/HBA**: `0/2` | **RotB**: `4`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.8105` | **Formal charge**: `0`
- **RDKit Alerts**: None (PAINS=0, BRENK=0, NIH=0)

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL126322`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL126322`.
- **EuropePMC (`"CHEMBL126322"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `0` total assay rows (`0` active).
- **ChEMBL Bioactivities (`n=3`)**:
- `CHEMBL217` D(2) dopamine receptor (Homo sapiens): `IC50 = 13.0 nM`, pChEMBL=7.89 (CHEMBL1133592, PMID:11052797) [via CHEMBL1202219]
- `CHEMBL219` D(4) dopamine receptor (Homo sapiens): `IC50 = 10.0 nM`, pChEMBL=8.00 (CHEMBL1133592, PMID:11052797) [via CHEMBL1202219]
- `CHEMBL1907610` Adrenergic receptor alpha-1 (Rattus norvegicus): `IC50 = 9.0 nM`, pChEMBL=8.05 (CHEMBL1133592, PMID:11052797) [via CHEMBL1202219]

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Via salt form `CHEMBL1202219` (`PMID:11052797`), exhibits single/low-nanomolar off-target binding to rat alpha-1 adrenergic receptor (`CHEMBL1907610`, `IC50 = 9.0 nM`, `pChEMBL = 8.05`), human dopamine D4 (`CHEMBL219`, `IC50 = 10.0 nM`, `pChEMBL = 8.00`), and human dopamine D2 (`CHEMBL217`, `IC50 = 13.0 nM`, `pChEMBL = 7.89`). Ultra-low `TPSA = 6.48` and `ALogP = 4.405` confer high CNS penetration and severe cardiovascular/extrapyramidal off-target risk.
