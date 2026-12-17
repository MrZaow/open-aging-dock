## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `BARMASTINE` (`CHEMBL2105913`, ChEMBL `CHEMBL2105913`, PubChem CID `71300`, CAS `99156-66-8`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.985 kcal/mol`, QED `0.3786`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.983 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['SARS-CoV-2', 'IC50', '>', '20000.0'], ['SARS-CoV-2', 'IC50', '>', '19952.62']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL2105913`, `CAS 99156-66-8`, `CID 71300`, `bbw=0`, `wd=False`, `Ro5=0`, `PSA 93.49 A^2`) classifies **Barmastine** (`R 57959`) as an experimental `histamine-H1 receptor antagonist` (never commercialized; only inactive SARS-CoV-2 screening `IC50 > 20 uM` in ChEMBL). Holds `1.983 A` MD stability, but `QED 0.3786` is low and direct `ROCK2 IC50` plus `hERG` (critical for older H1 piperidine/benzimidazole scaffolds) are missing.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Investigational H1 antihistamine (Barmastine / R-57959, QED 0.3786, STABLE_BINDER 1.983 A, bbw=0) lacking ROCK2 IC50, hERG & H1/anticholinergic margin.