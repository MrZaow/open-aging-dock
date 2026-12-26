<!-- task_key=pk_cmax_audit:ephx2_CHEMBL103246 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — ephx2_CHEMBL103246 (CHEMBL103246)

- **Target**: `ephx2` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog compound (`max_phase=None`, `oral=False`, PubChem CID `44332375`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL103246`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 386.39 Da, ALogP 1.83, TPSA 109.85 A^2, HBD 1, HBA 6, RotB 5, Ro5 violations 0, QED 0.6201, PAINS [none], Brenk [Michael_acceptor_1, phthalimide].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1133055` (`PMID:10636236`) characterizes this 2-[(alkylsulfonyl)oxy]-1H-isoindole-1,3-dione scaffold as a mechanism-based covalent inactivator of human leukocyte/neutrophil elastase (`CHEMBL248`, `k obs / 1 = 20000.0 M-1`) and chymotrypsin (`k obs / 1 = 1600.0 M-1`, ratio `13.0`).
- **PK/Safety Rationale**: Irreversible covalent protease inactivation (Lossen-rearrangement N-mesyloxyphthalimide) combined with Brenk `Michael_acceptor_1` and `phthalimide` alerts creates severe metabolic instability and off-target covalent reactivity.