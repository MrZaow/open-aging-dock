<!-- task_key=pk_cmax_audit:nlrp3_NLRP3_W3_12 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_NLRP3_W3_12` (NLRP3_W3_12 (furo-tetrazole chromane-amide))
- **Target**: `nlrp3` | **Source / Phase**: AI-Design · Antigravity · @MrZaow (AI De Novo) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `XJRISCARSSLKKB-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `353.38` Da | **ALogP**: `3.12` | **TPSA**: `105.93` A2
- **HBD / HBA / RotB**: `2 / 6 / 3` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7492`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
De novo furo-tetrazole chromane-amide (`NLRP3_W3_12`, MW 353.38, ALogP 3.12, TPSA 105.93 A2, HBD 2, HBA 6, RotB 3, QED 0.7492). Carries an acidic 1H-tetrazole bioisostere (anionic at pH 7.4) replacing sulfonylurea moieties; TPSA 105.93 A2 and tetrazole charge will likely limit passive BBB uptake while favoring plasma solubility and low CYP inhibition.

**Recommendation**: Test human/mouse NLRP3 inflammasome IL-1beta IC50, plasma protein binding (fu), brain-to-plasma Kp,uu, and oral %F.