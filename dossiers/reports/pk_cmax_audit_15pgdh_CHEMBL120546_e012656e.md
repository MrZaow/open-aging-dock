<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120546 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL120546` (`CHEMBL120546`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL120546`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL120546` and InChIKey `JCQSGNUMUCYWTO-UHFFFAOYSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 10364638`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 417.39`, `ALogP = 5.562`, `TPSA = 21.26 Å²`, `HBD = 1`, `HBA = 2`, `RotB = 5`, `Ro5 violations = 1`, `QED = 0.6433`.
- **Structural Alerts**: `PAINS=[], BRENK=[], NIH=[]`.

### 3. Safety Block Rationale
- **Dual Potent Human Off-Targets**: Potent antagonist/ligand at human Substance-P receptor NK1 (`CHEMBL249`, *Homo sapiens*): `IC50 = 19.0 nM` (`pChEMBL = 7.72`, `PMID:23477943`) and `IC50 = 19.95 nM` (`pChEMBL = 7.70`, `PMID:9733486`), plus human serotonin transporter SERT (`CHEMBL228`, *Homo sapiens*): `IC50 = 25.0 nM` (`pChEMBL = 7.60`, `PMID:23477943`).
- **PK/Exposure Profile**: `ALogP = 5.562` (`Ro5 = 1`) and low `TPSA = 21.26` favor nonspecific tissue partitioning, poor aqueous solubility, and CNS penetration driving dual NK1/SERT pharmacology.

### 4. Verified ChEMBL Bioactivities
3 ChEMBL bioactivity records:
- Substance-P receptor (`CHEMBL249`, Homo sapiens): `IC50 = 19.95 nM`, pChEMBL=7.70 [CHEMBL1131095, PMID:9733486, J Med Chem 1998]
- Sodium-dependent serotonin transporter (`CHEMBL228`, Homo sapiens): `IC50 = 25.0 nM`, pChEMBL=7.60 [CHEMBL2346641, PMID:23477943, Bioorg Med Chem 2013]
- Substance-P receptor (`CHEMBL249`, Homo sapiens): `IC50 = 19.0 nM`, pChEMBL=7.72 [CHEMBL2346641, PMID:23477943, Bioorg Med Chem 2013]
