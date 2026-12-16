## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `BEFIPERIDE` (`CHEMBL3989827`, ChEMBL `CHEMBL3989827`, PubChem CID `182859`, CAS `100927-14-8`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.175 kcal/mol`, QED `0.6074`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.949 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/PubChem (`CHEMBL3989827`, `CAS 100927-14-8`, `CID 182859`, `bbw=0`, `wd=False`, `QED 0.6074`, `Ro5=0`, `PSA 39.93 A^2`) holds `1.949 A` `3x100 ps` MD stability for **Befiperide** (investigational CNS GlyT1/monoaminergic ligand), but ChEMBL contains zero verified mechanisms, zero indications, zero `hERG` measurements, and zero `ROCK2` bioactivity. Requires `ROCK2 IC50`, `hERG`, and full GPCR/transporter safety profiling.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Investigational CNS benzofuran-piperazine agent (Befiperide, QED 0.6074, STABLE_BINDER 1.949 A, bbw=0) with zero ChEMBL bioactivity, hERG & ROCK2 data.