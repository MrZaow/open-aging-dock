<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL126228 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL126228` (`CHEMBL126228`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `9902230` (`(4-benzylpiperidin-1-yl)(5-hydroxy-1H-indol-2-yl)methanone`) | **InChIKey**: `PSSKCBVZPHCABL-UHFFFAOYSA-N`
- **SMILES**: `O=C(c1cc2cc(O)ccc2[nH]1)N1CCC(Cc2ccccc2)CC1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `334.42` Da | **ALogP**: `3.968` | **TPSA**: `56.33` A^2 | **HBD/HBA**: `2/2` | **RotB**: `3`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.7613` | **Formal charge**: `0`
- **RDKit Alerts**: None (PAINS=0, BRENK=0, NIH=0)

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL126228`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL126228`.
- **EuropePMC (`"CHEMBL126228"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `31` total assay rows (`20` active).
- **ChEMBL Bioactivities (`n=10`)**:
- `CHEMBL2094124` Glutamate [NMDA] receptor (Homo sapiens): `IC50 = 31.0 nM`, pChEMBL=7.51 (CHEMBL1136340, PMID:14552795)
- `CHEMBL1907603` Glutamate NMDA receptor; GRIN1/GRIN2B (Homo sapiens): `IC50 = 40.0 nM`, pChEMBL=7.40 (CHEMBL1136340, PMID:14552795)
- `CHEMBL2094124` Glutamate [NMDA] receptor (Homo sapiens): `IC50 = 31.0 nM`, pChEMBL=7.51 (CHEMBL1137121, PMID:15225705)
- `CHEMBL1907603` Glutamate NMDA receptor; GRIN1/GRIN2B (Homo sapiens): `IC50 = 42.0 nM`, pChEMBL=7.38 (CHEMBL1137121, PMID:15225705)
- `CHEMBL1907604` Glutamate NMDA receptor; GRIN1/GRIN2A (Homo sapiens): `Inhibition = 18.0 %` (CHEMBL1137121, PMID:15225705)
- `CHEMBL375` Mus musculus (Mus musculus): `ED50 = 1.4 mg.kg-1` (CHEMBL1137121, PMID:15225705)
- `CHEMBL311` Glutamate receptor ionotropic, NMDA 2B (Rattus norvegicus): `IC50 = 25.0 nM`, pChEMBL=7.60 (CHEMBL1142862, PMID:17290978)
- `CHEMBL311` Glutamate receptor ionotropic, NMDA 2B (Rattus norvegicus): `IC50 = 31.0 nM`, pChEMBL=7.51 (CHEMBL1142862, PMID:17290978)
- `CHEMBL1907608` Glutamate NMDA receptor (Rattus norvegicus): `IC50 = 25.0 nM`, pChEMBL=7.60 (CHEMBL1146273, PMID:17074483)
- `CHEMBL612545` Unchecked (N/A): `Inhibition = 17.2 %` (CHEMBL1146273, PMID:17074483)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: Potent, orally active CNS NMDA NR2B antagonist across four papers (`PMID:14552795`, `PMID:15225705`, `PMID:17074483`, `PMID:17290978`): rat `CHEMBL311` `IC50 = 25.0-31.0 nM` (`pChEMBL = 7.60`), human `CHEMBL2094124` `IC50 = 31.0 nM`, human `GRIN1/GRIN2B` `CHEMBL1907603` `IC50 = 40.0-42.0 nM`, and mouse formalin `ED50 = 1.4 mg/kg p.o.` (`CHEMBL375`). Sub-50 nM human NMDA blockade with BBB-permeant `TPSA = 56.33` creates an unacceptable CNS safety block.
