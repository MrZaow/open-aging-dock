<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123908 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL123908` (`CHEMBL123908`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `16110280` (`(4-benzylpiperidin-1-yl)(7-hydroxy-1H-indol-2-yl)methanone`) | **InChIKey**: `IWBBGNZPEIAVFV-UHFFFAOYSA-N`
- **SMILES**: `O=C(c1cc2cccc(O)c2[nH]1)N1CCC(Cc2ccccc2)CC1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `334.42` Da | **ALogP**: `3.968` | **TPSA**: `56.33` A^2 | **HBD/HBA**: `2/2` | **RotB**: `3`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.7613` | **Formal charge**: `0`
- **RDKit Alerts**: None (PAINS=0, BRENK=0, NIH=0)

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL123908`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL123908`.
- **EuropePMC (`"CHEMBL123908"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `11` total assay rows (`11` active).
- **ChEMBL Bioactivities (`n=4`)**:
- `CHEMBL2094124` Glutamate [NMDA] receptor (Homo sapiens): `IC50 = 380.0 nM`, pChEMBL=6.42 (CHEMBL1136340, PMID:14552795)
- `CHEMBL1907603` Glutamate NMDA receptor; GRIN1/GRIN2B (Homo sapiens): `IC50 = 77.0 nM`, pChEMBL=7.11 (CHEMBL1136340, PMID:14552795)
- `CHEMBL311` Glutamate receptor ionotropic, NMDA 2B (Rattus norvegicus): `IC50 = 165.0 nM`, pChEMBL=6.78 (CHEMBL1142862, PMID:17290978)
- `CHEMBL311` Glutamate receptor ionotropic, NMDA 2B (Rattus norvegicus): `IC50 = 380.0 nM`, pChEMBL=6.42 (CHEMBL1142862, PMID:17290978)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Potent nanomolar antagonist of human NMDA receptor `GRIN1/GRIN2B` (`CHEMBL1907603`, `IC50 = 77.0 nM`, `pChEMBL = 7.11`, `PMID:14552795`) and `[3H]Ro-256981` binding (`CHEMBL2094124`, `IC50 = 380.0 nM`), confirmed in rat `CHEMBL311` (`IC50 = 165.0 nM` and `380.0 nM`, `PMID:17290978`). Lipophilic, BBB-compatible properties (`ALogP = 3.968`, `TPSA = 56.33`) combined with sub-100 nM human CNS NMDA blockade trigger a safety block despite 0 human PK data.
