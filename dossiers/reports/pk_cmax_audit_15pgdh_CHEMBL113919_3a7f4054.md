<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL113919 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL113919` (`CHEMBL113919`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `10615770`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `FYGULVAWGIBPEL-DHZHZOJOSA-N`
- **Descriptors**: `MW = 321.42`, `ALogP = 3.89`, `TPSA = 40.54 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.8681`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `Michael_acceptor_1`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Glutamate NMDA receptor; Grin1/Grin2a` [Rattus norvegicus]: `IC50 > 100000.0 nM` (`CHEMBL1132364, PMID:10464027`)
- `Glutamate NMDA receptor; Grin1/Grin2b` [Rattus norvegicus]: `IC50 = 120.0 nM` (pChEMBL=6.92) (`CHEMBL1132364, PMID:10464027`)
- `Glutamate NMDA receptor; Grin1/Grin2c` [Rattus norvegicus]: `IC50 > 100000.0 nM` (`CHEMBL1132364, PMID:10464027`)
- `Alpha-1A adrenergic receptor` [Homo sapiens]: `IC50 > 100000.0 nM` (`CHEMBL1132364, PMID:10464027`)
- `Glutamate [NMDA] receptor` [Homo sapiens]: `IC50 = 196.0 nM` (pChEMBL=6.71) (`CHEMBL1136340, PMID:14552795`)
- `Glutamate NMDA receptor; GRIN1/GRIN2B` [Homo sapiens]: `IC50 = 104.0 nM` (pChEMBL=6.98) (`CHEMBL1136340, PMID:14552795`)
- `Glutamate NMDA receptor` [Rattus norvegicus]: `IC50 = 131.0 nM` (pChEMBL=6.88) (`CHEMBL1141954, PMID:16213709`)
- `Glutamate receptor ionotropic, NMDA 2B` [Rattus norvegicus]: `IC50 = 196.0 nM` (pChEMBL=6.71) (`CHEMBL1148684, PMID:16782335`)
- `Glutamate NMDA receptor` [Rattus norvegicus]: `IC50 = 191.0 nM` (pChEMBL=6.72) (`CHEMBL1148684, PMID:16782335`)
- `Glutamate receptor ionotropic, NMDA 2B` [Rattus norvegicus]: `IC50 = 131.0 nM` (pChEMBL=6.88) (`CHEMBL1142862, PMID:17290978`)
- `Glutamate receptor ionotropic, NMDA 2B` [Rattus norvegicus]: `IC50 = 196.0 nM` (pChEMBL=6.71) (`CHEMBL1142862, PMID:17290978`)

**EuropePMC References**:
- `PMID:14552795` (2003): Indole-2-carboxamides as novel NR2B selective NMDA receptor antagonists.
- `PMID:10464027` (1999): Structure-activity relationship of N-(phenylalkyl)cinnamides as novel NR2B subtype-selective NMDA receptor antagonists.
- `PMID:16782335` (2006): Benzimidazole-2-carboxamides as novel NR2B selective NMDA receptor antagonists.
- `PMID:17290978` (2007): Selective NR1/2B N-methyl-D-aspartate receptor antagonists among indole-2-carboxamides and benzimidazole-2-carboxamides.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Carries an RDKit Brenk reactive `Michael_acceptor_1` alert (alpha,beta-unsaturated cinnamide) and potent subunit-selective NMDA GluN2B antagonism across five independent ChEMBL documents (`IC50 = 104.0 nM` human `GRIN1/GRIN2B`, `PMID:14552795`; `120.0 nM` rat `Grin1/Grin2b`, `PMID:10464027`; `131.0–196.0 nM` in `PMID:16213709`, `PMID:16782335`, `PMID:17290978`).