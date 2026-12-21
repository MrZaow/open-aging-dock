<!-- task_key=pk_cmax_audit:cd38_CD38_W3_02 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `cd38_CD38_W3_02` (CD38_W3_02 (phthalazin-1(2H)-one · 78c scaffold-hop))
- **Target**: `cd38` | **Source / Phase**: AI-Design · Antigravity · @MrZaow (AI De Novo) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `LDGZDUQUNZDKDR-WKILWMFISA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `414.53` Da | **ALogP**: `3.74` | **TPSA**: `89.13` A2
- **HBD / HBA / RotB**: `2 / 7 / 7` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.5727`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `Aliphatic_long_chain` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
De novo phthalazin-1(2H)-one 78c scaffold-hop (`CD38_W3_02`, MW 414.53, ALogP 3.74, TPSA 89.13 A2, HBD 2, HBA 7, RotB 7, QED 0.5727). RDKit Brenk flags `Aliphatic_long_chain` due to the 2-methoxyethoxy (`COCCO-`) solubilizing substituent on the cyclohexane ring; this is a benign glycol-ether chain rather than a cytotoxic, reactive, or hERG toxicophore (0 PAINS alerts, 0 ChEMBL >=70% hits). CYP-mediated O-demethylation/dealkylation of the 2-methoxyethoxy ether and thiazole ring oxidation should be profiled.

**Recommendation**: Measure CYP3A4/2D6 CLint, O-dealkylation metabolite ID, Caco-2 permeability, plasma fu, and oral PK in mice.