<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123135 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL123135` (`CHEMBL123135`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL123135`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL123135` and InChIKey `KWGHSFDXFQUJHX-UHFFFAOYSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 15617863`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 268.74`, `ALogP = 4.79`, `TPSA = 20.23 Å²`, `HBD = 1`, `HBA = 1`, `RotB = 2`, `Ro5 violations = 0`, `QED = 0.7084`.
- **Structural Alerts**: `PAINS=[], BRENK=[], NIH=[]`.

### 3. Safety Block Rationale
- **Potent Eicosanoid Off-Target**: Inhibits rat RBL-1 5-lipoxygenase (`CHEMBL312`) with `IC50 = 52.0 nM` (`pChEMBL = 7.28`, `PMID:2104936`) and achieves `67.0%` inhibition in mouse arachidonic acid ear edema at `100 ug/ear` (`PMID:2104936`).
- **Mechanistic & Redox Block**: 2-(3-chlorobenzyl)-1-naphthol belongs to the topical 2-substituted-1-naphthol series inhibiting 5-LOX and COX (`PMID:2104936`), directly confounding PGE2/15-PGDH readouts alongside naphthol redox liability.

### 4. Verified ChEMBL Bioactivities
3 ChEMBL bioactivity records:
- Polyunsaturated fatty acid 5-lipoxygenase (`CHEMBL312`, Rattus norvegicus): `IC50 = 52.0 nM`, pChEMBL=7.28 [CHEMBL1124955, PMID:2104936, J Med Chem 1990]
- Mus musculus (`CHEMBL375`, Mus musculus): `Inhibition = 67.0 %` [CHEMBL1124955, PMID:2104936, J Med Chem 1990]
- Polyunsaturated fatty acid 5-lipoxygenase (`CHEMBL312`, Rattus norvegicus): `IC50 = 52.0 nM`, pChEMBL=7.28 [CHEMBL3044746, PMID:None, Med Chem Res 2013]
