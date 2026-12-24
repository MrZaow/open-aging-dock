<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL112522 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL112522` (`CHEMBL112522`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `10685308`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or %F records; mouse ex vivo LTB4 inhibition at 10 mg/kg is `8.0 %` (`CHEMBL1134981`, `PMID:12419366`). No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `SZHPDVDDEHOKPJ-UHFFFAOYSA-N`
- **Descriptors**: `MW = 295.43`, `ALogP = 4.14`, `TPSA = 12.47 A^2`, `HBD = 0`, `HBA = 2`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.7938`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Leukotriene A-4 hydrolase` [Homo sapiens]: `IC50 = 55.0 nM` (pChEMBL=7.26) (`CHEMBL1134981, PMID:12419366`)
- `Homo sapiens` [Homo sapiens]: `IC50 = 170.0 nM` (pChEMBL=6.77) (`CHEMBL1134981, PMID:12419366`)
- `Mus musculus` [Mus musculus]: `Inhibition = 8.0 %` (`CHEMBL1134981, PMID:12419366`)
- `Leukotriene A-4 hydrolase` [Homo sapiens]: `IC50 = 55.0 nM` (pChEMBL=7.26) (`CHEMBL1133096, PMID:10691697`)
- `Leukotriene A-4 hydrolase` [Homo sapiens]: `IC50 = 170.0 nM` (pChEMBL=6.77) (`CHEMBL1133096, PMID:10691697`)

**EuropePMC References**:
- `PMID:12419366` (2002): Pyrrolidine and piperidine analogues of SC-57461A as potent, orally active inhibitors of leukotriene A(4) hydrolase.
- `PMID:10691697` (2000): Structure-activity relationship studies on 1-[2-(4-Phenylphenoxy)ethyl]pyrrolidine (SC-22716), a potent inhibitor of leukotriene A(4) (LTA(4)) hydrolase.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Potent inhibition of human leukotriene A4 hydrolase (`IC50 = 55.0 nM`, `pChEMBL = 7.26`) and LTB4 synthesis in human whole blood (`IC50 = 170.0 nM`, `pChEMBL = 6.77`, `CHEMBL1134981` / `CHEMBL1133096`, `PMID:12419366`, `PMID:10691697`; mouse ex vivo `8.0 %` inhibition at 10 mg/kg) disrupts the eicosanoid cascade in the same lipid pathway as 15-PGDH.