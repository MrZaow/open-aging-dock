<!-- task_key=pk_cmax_audit:nnmt_NNMT_W1_08 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nnmt_NNMT_W1_08` (NNMT_W1_08)
- **Target**: `nnmt` | **Source / Phase**: AI-Design · Wave 1 NNMT · @MrZaow (AI Design) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `GZGWEBOPPWUQMS-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `262.62` Da | **ALogP**: `2.94` | **TPSA**: `58.88` A2
- **HBD / HBA / RotB**: `2 / 1 / 1` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.8155`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
De novo 6-chloro-2-(trifluoromethyl)-1H-indole-3-carboxamide (`NNMT_W1_08`, MW 262.62, ALogP 2.94, TPSA 58.88 A2, HBD 2, HBA 1, RotB 1, QED 0.8155). Fragment-like neutral indole-carboxamide (0 Ro5 violations, 0 PAINS/Brenk) with 2-CF3 blocking C2-oxidation and lowering indole NH pKa.

**Recommendation**: Run biochemical human NNMT inhibition IC50, cellular 1-MNA reduction assay, microsomal CLint, and mouse PO/IV PK.