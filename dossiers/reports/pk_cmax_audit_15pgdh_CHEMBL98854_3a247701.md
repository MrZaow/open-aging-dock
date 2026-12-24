<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL98854 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL98854` (`CHEMBL98854`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK` | **Phase:** `Catalog` | **ChEMBL max_phase:** `None` | **PubChem:** CID 44330123

### 1. Physicochemical & Structural Alerts (RDKit)
- **InChIKey:** `MUCGYLBRALFXNM-UHFFFAOYSA-N`
- **MW:** 337.36 g/mol | **ALogP:** 2.82 | **TPSA:** 71.52 A^2 | **HBD/HBA:** 0/4 | **RotB:** 2 | **Ro5 violations:** 0 | **QED:** 0.6742
- **PAINS:** None (0) | **Brenk:** phthalimide

### 2. ChEMBL Bioactivities & Off-Target Findings
- `Chymase` (Homo sapiens): Inhibitory activity = 176000.0 nM (`CHEMBL1136416`, PMID:12467610)
- `ADMET` (N/A): solubility (no value) (`CHEMBL4825728`, PMID:34311087)
- `Presenilin-associated rhomboid-like protein, mitochondrial` (Homo sapiens): Inhibition (no value) (`CHEMBL4825728`, PMID:34311087)

### 3. Human Clinical Trials, Regulatory & PK Synthesis
- **Human PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, `%F`):** 0 human PK values found across ChEMBL, EuropePMC, ClinicalTrials.gov v2 (0 NCTs), OpenFDA (0 labels / 0 events), and PubChem.
- RDKit audit flags Brenk structural alert `phthalimide` on the electrophilic N-(naphthalen-2-ylsulfonyl)phthalimide scaffold (PAINS=0, Ro5=0, QED=0.6742).
- ChEMBL records 3 bioactivities: human Chymase inhibitory activity = 176000.0 nM (`CHEMBL1136416`, `PMID:12467610`, which notes rapid plasma decomposition for unstable imide/diones in the chymase inhibitor series) plus qualitative HEK-293T PARL inhibition and solubility entries (`CHEMBL4825728`, `PMID:34311087`, mitochondrial rhomboid protease PARL succinimide/sulfonyl probe series).
- Zero human clinical trials (ClinicalTrials.gov v2: 0), zero OpenFDA records (0), and zero human PK/Cmax/fu/%F data in EuropePMC (`CHEMBL98854`: 0; InChIKey: 0) or PubChem (CID 44330123).