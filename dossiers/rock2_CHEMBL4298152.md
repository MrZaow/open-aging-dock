## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `TIGOLANER` (`CHEMBL4298152`, ChEMBL `CHEMBL4298152`, PubChem CID `77847513`, CAS `1621436-41-6`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.939 kcal/mol`, QED `0.4303`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.257 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Parasitic Diseases, Animal']`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL4298152`, `CAS 1621436-41-6`, `CID 77847513`) annotates **Tigolaner** as an `antagonist of GABA regulated chloride channels, antiparasitic agent` indicated solely for `Parasitic Diseases, Animal` (feline spot-on ectoparasiticide *Felpreva*; `oral=False`, `MW 552.81`, `ALogP 5.39`, `Ro5=2`). Non-human veterinary pesticide with mammalian GABA-Cl neurotoxicity/seizure hazard.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Veterinary-only ectoparasiticide GABA-Cl channel antagonist (Tigolaner, CAS 1621436-41-6, MW 552.81, ALogP=5.39, Ro5=2) for animal parasitic diseases.