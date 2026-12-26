## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `CILTOPRAZINE` (`CHEMBL2104455`, ChEMBL `CHEMBL2104455`, PubChem CID `193973`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.853 kcal/mol`, QED `0.6408`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.198 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/PubChem (`CHEMBL2104455`, `CID 193973`, `bbw=0`, `wd=False`, `QED 0.6408`, `Ro5=0`, `PSA 73.91 A^2`) holds `2.198 A` MD stability for **Ciltoprazine** (an experimental phenylpiperazine benzamide), but ChEMBL records zero mechanisms, zero indications, zero `hERG`, and zero target bioactivity. Requires `ROCK2 IC50`, `hERG`, and dopamine/serotonin receptor counter-screening.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Experimental phenylpiperazine benzamide (Ciltoprazine, QED 0.6408, STABLE_BINDER 2.198 A, bbw=0) with zero ChEMBL bioactivity, hERG & ROCK2 data.