<!-- task_key=pk_cmax_audit:15pgdh_AI_PERI_08 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_AI_PERI_08` (AI_PERI_08 (alkyne-free hydroxyindole-amide + para-COOH))
- **Target**: `15pgdh` | **Source / Phase**: AI-Design · Antigravity · Robin-Antigravity (AI De Novo) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `QQQIOTITBPQWRA-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `378.43` Da | **ALogP**: `3.67` | **TPSA**: `93.63` A2
- **HBD / HBA / RotB**: `3 / 3 / 4` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.6457`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities. ChEMBL >=70% similarity hits: `CHEMBL124873` (Tanimoto 84.31%).

#### 4. Exposure Assessment & Next Steps
Alkyne-free hydroxyindole-amide bearing a peripheral para-carboxylic acid (`AI_PERI_08`). InChIKey `QQQIOTITBPQWRA-UHFFFAOYSA-N` has 0 exact PubChem/ChEMBL hits, 0 EuropePMC hits, and 0 ClinicalTrials.gov records. ChEMBL 70%-similarity search returned 1 neighbor: `CHEMBL124873` (Tanimoto 84.31%, potent NR2B NMDA antagonist IC50 = 16.0-39.0 nM). Crucially, `AI_PERI_08` N-acylates the piperidine nitrogen (removing the basic amine NR2B/hERG pharmacophore) and adds a polar para-COOH (TPSA 93.63 A2, anionic at pH 7.4) to restrict CNS penetration.

**Recommendation**: Run prospective NR2B NMDA and hERG counterscreens alongside hepatocyte CLint, plasma fu, and oral PK in mice to confirm peripheral 15-PGDH exposure.