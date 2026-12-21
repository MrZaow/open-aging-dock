<!-- task_key=pk_cmax_audit:nnmt_NNMT_W1_02 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nnmt_NNMT_W1_02` (NNMT_W1_02)
- **Target**: `nnmt` | **Source / Phase**: AI-Design · Wave 1 NNMT · @MrZaow (AI Design) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `KJRYUBUMYJDXFM-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `224.65` Da | **ALogP**: `1.41` | **TPSA**: `79.11` A2
- **HBD / HBA / RotB**: `3 / 2 / 2` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7213`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
De novo 6-chloro-2-(hydroxymethyl)-1H-indole-3-carboxamide (`NNMT_W1_02`, MW 224.65, ALogP 1.41, TPSA 79.11 A2, HBD 3, HBA 2, RotB 2, QED 0.7213). Highly polar, low-lipophilicity fragment (ALogP 1.41) with favorable aqueous solubility potential; primary 2-hydroxymethyl group may undergo ADH/ALDH oxidation or UGT glucuronidation.

**Recommendation**: Evaluate human NNMT IC50, hepatocyte stability (glucuronidation/oxidation of 2-CH2OH), Caco-2 permeability, and PK.