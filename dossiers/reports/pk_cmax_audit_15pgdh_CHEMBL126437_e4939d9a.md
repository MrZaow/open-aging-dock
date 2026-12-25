<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL126437 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL126437` (`CHEMBL126437`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `14970535` (`1-(4-Fluoro-phenyl)-3-[4-(4-fluoro-phenyl)-3,6-dihydro-2H-pyridin-1-yl]-propan-1-one`) | **InChIKey**: `SDTHWAALASORTP-UHFFFAOYSA-N`
- **SMILES**: `O=C(CCN1CC=C(c2ccc(F)cc2)CC1)c1ccc(F)cc1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `327.37` Da | **ALogP**: `4.327` | **TPSA**: `20.31` A^2 | **HBD/HBA**: `0/2` | **RotB**: `5`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.7621` | **Formal charge**: `0`
- **RDKit Alerts**: CHEMBL_MLSMR: ['Ketone']

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL126437`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL126437`.
- **EuropePMC (`"CHEMBL126437"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `2` total assay rows (`1` active).
- **ChEMBL Bioactivities (`n=2`)**:
- `CHEMBL287` Sigma non-opioid intracellular receptor 1 (Homo sapiens): `IC50 = 23.0 nM`, pChEMBL=7.64 (CHEMBL1126928, PMID:7902869)
- `CHEMBL3998` D(2) dopamine receptor (Bos taurus): `IC50 > 10000.0 nM` (CHEMBL1126928, PMID:7902869)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Potent nanomolar sigma-1 ligand (`CHEMBL287`, `IC50 = 23.0 nM`, `pChEMBL = 7.64`, `PMID:7902869`; `D2 IC50 > 10000 nM`) with BBB-permeant `TPSA = 20.31` and `ALogP = 4.327` (`CHEMBL_MLSMR: Ketone`). RDKit SMARTS (`a-C1=CCNCC1`) confirms a 4-aryl-1,2,3,6-tetrahydropyridine scaffold (MPTP-like core with MAO-B neurotoxic pyridinium bioactivation liability). Combined 23 nM sigma-1 off-target and neurotoxic motif require a safety block.
