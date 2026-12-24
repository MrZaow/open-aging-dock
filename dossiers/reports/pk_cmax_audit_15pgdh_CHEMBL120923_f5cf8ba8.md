<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120923 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL120923` (`CHEMBL120923`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL120923`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL120923` and InChIKey `GVRAYSMKJYQJNC-UHFFFAOYSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 11244952`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 347.41`, `ALogP = 4.214`, `TPSA = 46.61 Å²`, `HBD = 0`, `HBA = 4`, `RotB = 2`, `Ro5 violations = 0`, `QED = 0.6029`.
- **Structural Alerts**: `PAINS=[], BRENK=['phenol_ester'], NIH=[]`.

### 3. Safety Block Rationale
- **Structural/Metabolic Alert**: RDKit flags Brenk `phenol_ester` (an aryl ester linker susceptible to rapid plasma carboxylesterase hydrolysis, yielding unstable exposure and free p-cresol/acid).
- **Human Enzyme Off-Target**: Inhibits human steroid 5-alpha-reductase type 1 (`CHEMBL1787`: `IC50 = 102.0 nM`, `pChEMBL = 6.99`, `PMID:15582428`; also `1047.13–1050.0 nM` in `PMID:15214782`) and type 2 (`CHEMBL1856`: `IC50 = 553.0 nM`, `pChEMBL = 6.26`, `PMID:15582428`). Suppressing DHT opposes muscle anabolic/regenerative endpoints.

### 4. Verified ChEMBL Bioactivities
5 ChEMBL bioactivity records:
- 3-oxo-5-alpha-steroid 4-dehydrogenase 1 (`CHEMBL1787`, Homo sapiens): `IC50 = 1050.0 nM`, pChEMBL=5.98 [CHEMBL1148350, PMID:15214782, J Med Chem 2004]
- 3-oxo-5-alpha-steroid 4-dehydrogenase 1 (`CHEMBL1787`, Homo sapiens): `IC50 = 1047.13 nM`, pChEMBL=5.98 [CHEMBL1148350, PMID:15214782, J Med Chem 2004]
- No relevant target (`CHEMBL2362975`, None): `LogP = 4.05 ` [CHEMBL1148350, PMID:15214782, J Med Chem 2004]
- 3-oxo-5-alpha-steroid 4-dehydrogenase 1 (`CHEMBL1787`, Homo sapiens): `IC50 = 102.0 nM`, pChEMBL=6.99 [CHEMBL1145142, PMID:15582428, Bioorg Med Chem Lett 2005]
- 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (`CHEMBL1856`, Homo sapiens): `IC50 = 553.0 nM`, pChEMBL=6.26 [CHEMBL1145142, PMID:15582428, Bioorg Med Chem Lett 2005]
