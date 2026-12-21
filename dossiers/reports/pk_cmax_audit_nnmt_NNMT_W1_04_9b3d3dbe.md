<!-- task_key=pk_cmax_audit:nnmt_NNMT_W1_04 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nnmt_NNMT_W1_04` (NNMT_W1_04)
- **Target**: `nnmt` | **Source / Phase**: AI-Design · Wave 1 NNMT · @MrZaow (AI Design) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `FNADDVCQIKFEHA-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `204.23` Da | **ALogP**: `1.58` | **TPSA**: `68.11` A2
- **HBD / HBA / RotB**: `2 / 2 / 2` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7794`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
De novo 5-methoxy-2-methyl-1H-indole-3-carboxamide (`NNMT_W1_04`, MW 204.23, ALogP 1.58, TPSA 68.11 A2, HBD 2, HBA 2, RotB 2, QED 0.7794). Low-MW, low-ALogP fragment (0 Ro5 violations, 0 PAINS/Brenk); 5-methoxy O-demethylation and 2-methyl oxidation are the main expected metabolic pathways.

**Recommendation**: Determine human NNMT IC50, microsomal/hepatocyte CLint, plasma fu, and rodent PO/IV PK.