## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `GEMLAPODECT` (`CHEMBL5314465`, ChEMBL `CHEMBL5314465`, PubChem CID `57377410`, CAS `1380329-87-2`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.216 kcal/mol`, QED `0.5286`, GPU MD `UNSTABLE_EJECTED` (`1x50 ps`, `mean RMSD = 4.527 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Tourette Syndrome']`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL5314465`, `CAS 1380329-87-2`, `CID 57377410`, `bbw=0`, `wd=False`, `QED 0.5286`, `Ro5=0`, `PSA 106.65 A^2`) annotates **Gemlapodect** (`NOE-105`) as a `PDE10` inhibitor evaluated in Phase 2 `Tourette Syndrome`. Despite clean Ro5 and no black-box warnings, it failed OpenMM MD retention (`UNSTABLE_EJECTED`, `4.527 A`), lacks `ROCK2 IC50` and `hERG` data, and requires PDE10 striatal motor/sedation margin checks.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phase 2 PDE10 inhibitor (Gemlapodect / NOE-105, Tourette Syndrome, QED 0.5286) ejected in ROCK2 MD (UNSTABLE_EJECTED 4.527 A) & lacking ROCK2/hERG data.