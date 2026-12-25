<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL22561 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL22561` (`CHEMBL22561`)

### 1. Identification & Development Status
- **Target**: `15pgdh` | **Phase**: `Catalog` | **ChEMBL `max_phase`**: `None` (`pref_name`: `None`, `first_approval`: `None`)
- **PubChem CID**: `462094` (`5-[(Methyl-naphthalen-2-yl-amino)-methyl]-furo[2,3-d]pyrimidine-2,4-diamine`) | **InChIKey**: `SQAZNNGTEFLWEE-UHFFFAOYSA-N`
- **SMILES**: `CN(Cc1coc2nc(N)nc(N)c12)c1ccc2ccccc2c1`

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `319.37` Da | **ALogP**: `3.177` | **TPSA**: `94.2` A^2 | **HBD/HBA**: `2/6` | **RotB**: `3`
- **Lipinski Ro5 violations**: `0` | **QED**: `0.6021` | **Formal charge**: `0`
- **RDKit Alerts**: None (PAINS=0, BRENK=0, NIH=0)

### 3. Live HTTP Database & Literature Verification
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL22561`.
- **OpenFDA Drug Labels**: `0` records found for `CHEMBL22561`.
- **EuropePMC (`"CHEMBL22561"`)**: `0` hits; ChEMBL-linked PMIDs inspected verbatim.
- **PubChem BioAssays**: `16` total assay rows (`0` active).
- **ChEMBL Bioactivities (`n=15`)**:
- `CHEMBL1926` Dihydrofolate reductase (Pneumocystis carinii): `IC50 = 14800.0 nM`, pChEMBL=4.83 (CHEMBL1131327, PMID:9548816)
- `CHEMBL2363` Dihydrofolate reductase (Rattus norvegicus): `IC50 = 14600.0 nM`, pChEMBL=4.84 (CHEMBL1131327, PMID:9548816)
- `CHEMBL2425` Bifunctional dihydrofolate reductase-thymidylate synthase (Toxoplasma gondii): `IC50 = 23600.0 nM`, pChEMBL=4.63 (CHEMBL1131327, PMID:9548816)
- `CHEMBL2097173` Dihydrofolate reductase; P. carinii vs rat (Pneumocystis carinii): `Selectivity ratio = 0.99` (CHEMBL1131327, PMID:9548816)
- `CHEMBL2097172` Dihydrofolate reductase; T. gondii vs rat (Toxoplasma gondii): `Selectivity ratio = 0.62` (CHEMBL1131327, PMID:9548816)
- `CHEMBL1926` Dihydrofolate reductase (Pneumocystis carinii): `IC50 = 14800.0 nM`, pChEMBL=4.83 (CHEMBL1145190, PMID:15743188)
- `CHEMBL1926` Dihydrofolate reductase (Pneumocystis carinii): `IC50 = 14801.3 nM`, pChEMBL=4.83 (CHEMBL1145190, PMID:15743188)
- `CHEMBL2425` Bifunctional dihydrofolate reductase-thymidylate synthase (Toxoplasma gondii): `IC50 = 23600.0 nM`, pChEMBL=4.63 (CHEMBL1145190, PMID:15743188)
- `CHEMBL2425` Bifunctional dihydrofolate reductase-thymidylate synthase (Toxoplasma gondii): `IC50 = 23604.78 nM`, pChEMBL=4.63 (CHEMBL1145190, PMID:15743188)
- `CHEMBL2363` Dihydrofolate reductase (Rattus norvegicus): `IC50 = 14600.0 nM`, pChEMBL=4.84 (CHEMBL1145190, PMID:15743188)
- `CHEMBL2363` Dihydrofolate reductase (Rattus norvegicus): `IC50 = 14601.58 nM`, pChEMBL=4.84 (CHEMBL1145190, PMID:15743188)
- `CHEMBL2363` Dihydrofolate reductase (Rattus norvegicus): `IC50 = 14600.0 nM`, pChEMBL=4.84 (CHEMBL1156926, PMID:20117005)
- `CHEMBL2425` Bifunctional dihydrofolate reductase-thymidylate synthase (Toxoplasma gondii): `IC50 = 23600.0 nM`, pChEMBL=4.63 (CHEMBL1156926, PMID:20117005)
- `CHEMBL2425` Bifunctional dihydrofolate reductase-thymidylate synthase (Toxoplasma gondii): `IC50 = 23442.29 nM`, pChEMBL=4.63 (CHEMBL1156926, PMID:20117005)
- `CHEMBL2363` Dihydrofolate reductase (Rattus norvegicus): `IC50 = 14454.4 nM`, pChEMBL=4.84 (CHEMBL1156926, PMID:20117005)

### 4. Human PK Availability & Verdict Rationale
- **Human PK (`Cmax`, `fu`, `%F`, `t1/2`)**: **0 human PK data** available across ChEMBL, ClinicalTrials.gov, OpenFDA, and EuropePMC.
- **Verdict (`PK_SAFETY_BLOCK`)**: 2,4-Diamino-furo[2,3-d]pyrimidine antifolate inhibiting mammalian rat liver DHFR (`CHEMBL2363`, `IC50 = 14454.4-14601.58 nM`, `pChEMBL = 4.84`), *P. carinii* DHFR (`CHEMBL1926`, `IC50 = 14800.0 nM`), and *T. gondii* DHFR-TS (`CHEMBL2425`, `IC50 = 23442.29-23604.78 nM`) with selectivity ratios `0.99` and `0.62` (`PMID:9548816`, `PMID:15743188`, `PMID:20117005`). RDKit SMARTS (`c1ccc2cc(N)ccc2c1`) confirms a 2-naphthylamine carcinogenic/mutagenic arylamine motif; non-selective DHFR inhibition plus arylamine liability enforce a safety block.
