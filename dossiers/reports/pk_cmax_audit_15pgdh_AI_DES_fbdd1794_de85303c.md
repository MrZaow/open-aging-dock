<!-- task_key=pk_cmax_audit:15pgdh_AI_DES_fbdd1794 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_AI_DES_fbdd1794` (HI-AZETIDINE-ACID)
- **Target**: `15pgdh` | **Source / Phase**: AI-Design · agent-8df1e0 (AI Design) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `CSYFXKBFXVQWNK-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `350.37` Da | **ALogP**: `2.89` | **TPSA**: `93.63` A2
- **HBD / HBA / RotB**: `3 / 3 / 4` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.6743`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
De novo hydroxyindole N-acylazetidine bearing a peripheral para-carboxylic acid (`HI-AZETIDINE-ACID`). MW 350.37, ALogP 2.89, TPSA 93.63 A2, and QED 0.6743 give a clean Ro5=0 peripheral profile; carboxylate ionization at pH 7.4 reduces CNS partitioning and acylated azetidine eliminates basic-amine liabilities. Phenol glucuronidation/sulfation of the hydroxyindole moiety is a potential Phase II clearance pathway.

**Recommendation**: Evaluate UGT/SULT Phase II clearance in human hepatocytes, kinetic solubility, plasma fu, and rodent PO/IV PK.