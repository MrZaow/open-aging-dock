<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL122929 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL122929` (`CHEMBL122929`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL122929`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL122929` and InChIKey `NNWJRURPRFDYDN-UHFFFAOYSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 20453519`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 248.33`, `ALogP = 4.445`, `TPSA = 20.23 Å²`, `HBD = 1`, `HBA = 1`, `RotB = 2`, `Ro5 violations = 0`, `QED = 0.7103`.
- **Structural Alerts**: `PAINS=[], BRENK=[], NIH=[]`.

### 3. Safety Block Rationale
- **Potent Eicosanoid Off-Target**: Inhibits rat RBL-1 5-lipoxygenase (`CHEMBL312`) with `IC50 = 24.0 nM` (`pChEMBL = 7.62`, `PMID:2104936`) and shows `79.0%` inhibition in the mouse arachidonic acid ear edema assay at `100 ug/ear` (`PMID:2104936`).
- **Mechanistic & Redox Block**: `PMID:2104936` documents that 2-substituted-1-naphthols inhibit both 5-LOX and cyclooxygenase (COX) with topical anti-inflammatory activity; redox-active naphthols directly confound PGE2/15-PGDH biology.

### 4. Verified ChEMBL Bioactivities
3 ChEMBL bioactivity records:
- Polyunsaturated fatty acid 5-lipoxygenase (`CHEMBL312`, Rattus norvegicus): `IC50 = 24.0 nM`, pChEMBL=7.62 [CHEMBL1124955, PMID:2104936, J Med Chem 1990]
- Mus musculus (`CHEMBL375`, Mus musculus): `Inhibition = 79.0 %` [CHEMBL1124955, PMID:2104936, J Med Chem 1990]
- Polyunsaturated fatty acid 5-lipoxygenase (`CHEMBL312`, Rattus norvegicus): `IC50 = 24.0 nM`, pChEMBL=7.62 [CHEMBL3044746, PMID:None, Med Chem Res 2013]
