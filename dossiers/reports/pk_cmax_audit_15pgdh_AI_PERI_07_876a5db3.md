<!-- task_key=pk_cmax_audit:15pgdh_AI_PERI_07 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_AI_PERI_07` (AI_PERI_07 (alkyne-free amide + para-CONH2))
- **Target**: `15pgdh` | **Source / Phase**: AI-Design · Antigravity · Robin-Antigravity (AI De Novo) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `PGRJIMGLJAADMS-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: Not registered (0 CID / 0 ChEMBL ID).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `363.42` Da | **ALogP**: `2.15` | **TPSA**: `104.97` A2
- **HBD / HBA / RotB**: `2 / 4 / 4` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7408`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: 0 hits (CID:0) | **ChEMBL**: 0 exact hits
- 0 exact ChEMBL bioactivities and 0 ChEMBL analogs at >=70% Tanimoto similarity.

#### 4. Exposure Assessment & Next Steps
Alkyne-free benzotriazole-amide piperidine with a peripheral para-carboxamide (`AI_PERI_07`). Lowest lipophilicity in the 15-PGDH cohort (ALogP 2.15) with TPSA 104.97 A2 (HBD 2, HBA 4, RotB 4) and QED 0.7408. N-acylation removes the basic piperidine nitrogen associated with NR2B NMDA off-target binding, though TPSA > 90 A2 warrants P-gp efflux and passive permeability evaluation.

**Recommendation**: Measure PAMPA/Caco-2 Papp and efflux ratio, plasma fu, microsomal CLint, and benzotriazole metabolic stability prior to in vivo PK.