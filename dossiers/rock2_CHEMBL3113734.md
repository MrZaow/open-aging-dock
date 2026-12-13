## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `UK-500001` (`CHEMBL3113734`, ChEMBL `CHEMBL3113734`, PubChem CID `9876393`, CAS `582332-31-8`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.562 kcal/mol`, QED `0.4535`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.14 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Pulmonary Disease, Chronic Obstructive']`, `mechs=[['Phosphodiesterase isozyme 4 inhibitor', 'CHEMBL4523374']]`, `hERG=[]`, `acts=[["3',5'-cyclic-AMP phosphodiesterase 4B", 'IC50', '=', '0.631'], ['PBMC', 'IC50', '=', '3.981'], ['Blood', 'IC50', '=', '39.81'], ['No relevant target', 'Solubility', '<', '1000.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL3113734`, `CAS 582332-31-8`, `CID 9876393`, `bbw=0`, `wd=False`, `Ro5=0`, `PSA 100.55 A^2`) shows **UK-500001** is an inhaled `PDE4` inhibitor (`PDE4B IC50 = 0.631 nM`, `PBMC IC50 = 3.981 nM`) trialed in `COPD` (discontinued for lack of efficacy rather than acute toxicity). Holds `2.140 A` MD stability, but lacks `ROCK2 IC50`, `hERG`, oral systemic PK (`oral=False`, `Solubility < 1000`), and PDE4 GI/emesis tolerance check.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Discontinued inhaled PDE4B inhibitor (UK-500001, PDE4B IC50=0.631 nM, QED 0.4535, STABLE_BINDER 2.140 A) lacking ROCK2 IC50, hERG & oral PK/emesis margin.