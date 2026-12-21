<!-- task_key=pk_cmax_audit:15pgdh_AI_DES_050176fc | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_AI_DES_050176fc` (BIARYL-CPA)
- **Target**: `15pgdh` | **Source / Phase**: AI-Design · agent-8df1e0 (AI Design) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `NVMBEIYYOYIXJV-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `309.37` Da | **ALogP**: `2.94` | **TPSA**: `66.4` A2
- **HBD / HBA / RotB**: `2 / 2 / 5` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.8922`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
De novo biaryl-acetamide cyclopropylcarboxylic acid (`BIARYL-CPA`, QED 0.8922, MW 309.37, ALogP 2.94, TPSA 66.40 A2). Compact Ro5-compliant acid with 5 rotatable bonds and 0 PAINS/Brenk alerts; cyclopropyl alpha-substitution sterically shields the carboxylic acid against rapid beta-oxidation/acyl-glucuronidation.

**Recommendation**: Profile LogD7.4, human hepatocyte CLint, plasma protein binding (fu), and oral %F in mouse PK.