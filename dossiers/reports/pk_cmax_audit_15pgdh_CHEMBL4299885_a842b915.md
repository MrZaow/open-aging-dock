<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4299885 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Clinical Exposure Audit: `15pgdh_CHEMBL4299885` (`CHEMBL4299885`)

- **Verdict**: `PK_SAFETY_BLOCK` (Target: `15pgdh`, Source phase: `Catalog`)
- **Identifiers**: ChEMBL `CHEMBL4299885` (parent `CHEMBL4299885`, linked IDs: `CHEMBL4127153`, `max_phase=None`), PubChem CID `145946247`
- **RDKit Physicochemical Profile**: MW=384.45 Da, ALogP=5.79, TPSA=15.27 A^2, HBD=1, HBA=2, RotB=4, Ro5_violations=1, QED=0.6126, PAINS=[None], Brenk=[None], InChIKey=CANQNTHVLCZCLU-APWZRJJASA-N
- **Human PK & Regulatory Status**: ClinicalTrials.gov v2 hits = `0` (CHEMBL4299885:0); OpenFDA drug label hits = `0` (CHEMBL4299885:status=404/total=0); EuropePMC literature search for `CHEMBL4299885` = `0` clinical hits; Human `Cmax = N/A (0 human PK studies)`, `fu = N/A`, `%F = N/A`.

#### Verified ChEMBL Bioactivities & Safety/PK Evidence
- **ChEMBL Bioactivity & ADMET (under salt `CHEMBL4127153`, `CHEMBL4118154`, `PMID:29724589`)**: Potent CaSR agonist inhibiting PTH secretion in rat parathyroid cells (`CHEMBL2516`, `IC50 = 13.1 nM`, `pChEMBL = 7.88`, `CHEMBL4122630`) and activating human CaSR (`CHEMBL1878`, `EC50 = 450.0 nM`, `pChEMBL = 6.35`, `CHEMBL4122629`). Exhibits severe `Cytochrome P450 2D6` (`CHEMBL289`) inhibition (`85.1%` at `0.1 uM`, `CHEMBL4122633`; `87.5%` at `1 uM`, `CHEMBL4122632`) and high microsomal intrinsic clearance: HLM `CL = 171.0 mL.min-1.g-1` (`CHEMBL4122635`), RLM `CL = 370.0 mL.min-1.g-1` (`CHEMBL4122636`).
- **PK & Safety Interpretation**: Combines potent calcimimetic endocrine/calcium-homeostasis perturbation, sub-micromolar CYP2D6 DDI block, rapid hepatic clearance, high lipophilicity (`ALogP = 5.79`, 1 Ro5 violation), and 0 human PK/Cmax/fu/%F data.
