<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL124516 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL124516` (`CHEMBL124516`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `9968278` (`(4-benzylpiperidine-1-yl)-(5,7-dihydroxy-1H-indole-2-yl)-methanone`) | **InChIKey**: `MTTXNYIRSMETRQ-UHFFFAOYSA-N`
- **SMILES**: `O=C(c1cc2cc(O)cc(O)c2[nH]1)N1CCC(Cc2ccccc2)CC1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `350.42` Da | **ALogP**: `3.674` | **TPSA**: `76.56` A^2 | **HBD/HBA**: `3/3` | **RotB**: `3`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.6744` | **Formal charge**: `0`
- **RDKit Alerts**: None (PAINS=0, BRENK=0, NIH=0)

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL124516`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL124516`.
- **EuropePMC (`"CHEMBL124516"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `11` total assay rows (`11` active).
- **ChEMBL Bioactivities (`n=4`)**:
- `CHEMBL2094124` Glutamate [NMDA] receptor (Homo sapiens): `IC50 = 106.0 nM`, pChEMBL=6.97 (CHEMBL1136340, PMID:14552795)
- `CHEMBL1907603` Glutamate NMDA receptor; GRIN1/GRIN2B (Homo sapiens): `IC50 = 52.0 nM`, pChEMBL=7.28 (CHEMBL1136340, PMID:14552795)
- `CHEMBL311` Glutamate receptor ionotropic, NMDA 2B (Rattus norvegicus): `IC50 = 31.0 nM`, pChEMBL=7.51 (CHEMBL1142862, PMID:17290978)
- `CHEMBL311` Glutamate receptor ionotropic, NMDA 2B (Rattus norvegicus): `IC50 = 106.0 nM`, pChEMBL=6.97 (CHEMBL1142862, PMID:17290978)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Potent nanomolar NMDA NR2B antagonist in rat cortical cells (`CHEMBL311`, `IC50 = 31.0 nM`, `pChEMBL = 7.51`, `PMID:17290978`; binding `IC50 = 106.0 nM`) and human `GRIN1/GRIN2B` (`CHEMBL1907603`, `IC50 = 52.0 nM`, `pChEMBL = 7.28`, `PMID:14552795`; binding `IC50 = 106.0 nM`). Resorcinol-indole motif (`TPSA = 76.56`, `HBD = 3`) plus 31-52 nM NMDA receptor blockade trigger a clinical safety block with 0 human PK.
