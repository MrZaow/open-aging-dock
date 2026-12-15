## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `GLPG-0259` (`CHEMBL5095028`, ChEMBL `CHEMBL5095028`, PubChem CID `44462738`, CAS `1195065-29-2`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.339 kcal/mol`, QED `0.4529`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.305 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Arthritis, Rheumatoid']`, `mechs=[['MAP kinase-activated protein kinase 5 inhibitor', 'CHEMBL3094']]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL5095028`, `CAS 1195065-29-2`, `CID 44462738`, `bbw=0`, `wd=False`, `Ro5=0`, `PSA 117.82 A^2`) annotates **GLPG-0259** as a `MAP kinase-activated protein kinase 5 (MAPKAPK5) inhibitor` evaluated in Phase 2 `Arthritis, Rheumatoid` (halted for insufficient efficacy without unexpected SAEs). Holds `2.305 A` MD stability, but lacks `ROCK2 IC50`, `hERG`, and broad kinome selectivity data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Discontinued Phase 2 MAPKAPK5 inhibitor (GLPG-0259, QED 0.4529, PSA 117.82 A^2, STABLE_BINDER 2.305 A, bbw=0) lacking ROCK2 IC50, hERG & kinome panel.