<!-- task_key=pk_cmax_audit:15pgdh_AI_DES_5e025525 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_AI_DES_5e025525` (PIP-AMIDE-ACID)
- **Target**: `15pgdh` | **Source / Phase**: AI-Design · agent-8df1e0 (AI Design) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `CMBDGEMTCUYKIJ-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `348.4` Da | **ALogP**: `3.21` | **TPSA**: `81.4` A2
- **HBD / HBA / RotB**: `1 / 3 / 4` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.9198`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
De novo benzonitrile N-acylpiperidine phenylacetic acid (`PIP-AMIDE-ACID`, QED 0.9198). Carboxylic acid ionization at physiological pH combined with TPSA 81.40 A2 is expected to restrict BBB exposure and favor peripheral distribution (15-PGDH), while N-acylation eliminates basic-amine GPCR/ion-channel liabilities. Zero ChEMBL >=70% analogs or PubChem CIDs exist.

**Recommendation**: Determine pKa, LogD7.4, acyl-glucuronidation stability in human/mouse hepatocytes, plasma protein binding (fu), and oral bioavailability (%F).