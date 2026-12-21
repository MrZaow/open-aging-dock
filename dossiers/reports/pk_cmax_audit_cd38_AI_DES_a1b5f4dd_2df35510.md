<!-- task_key=pk_cmax_audit:cd38_AI_DES_a1b5f4dd | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `cd38_AI_DES_a1b5f4dd` (CD38-MORPH-QONE-03)
- **Target**: `cd38` | **Source / Phase**: AI-Design · @MrZaow (AI Design) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `GHWKLQSTVJRCCI-FPDDQMOCSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `428.49` Da | **ALogP**: `3.77` | **TPSA**: `90.47` A2
- **HBD / HBA / RotB**: `2 / 4 / 1` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.6173`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
N-acylated 2-quinolone morphinan-10-one scaffold (`CD38-MORPH-QONE-03`). Acylation of the morphinan nitrogen removes the basic tertiary amine required for classical 10-ketomorphinan mu/kappa-opioid receptor affinity (scaffold context: PMID:14695830) and raises TPSA to 90.47 A2 (HBD 2, HBA 4, RotB 1). Low rotatable bond count (1) favors conformational rigidity, while TPSA ~90.5 A2 may attenuate passive BBB permeation and oral absorption pending Caco-2/PAMPA and MDCK-MDR1 efflux testing.

**Recommendation**: Synthesize and measure kinetic solubility, mouse/human microsomal CLint, Caco-2 permeability, and opioid receptor panel counterscreen.