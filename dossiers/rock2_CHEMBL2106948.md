## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `MESPIPERONE` (`CHEMBL2106948`, ChEMBL `CHEMBL2106948`, PubChem CID `119146`, CAS `87539-19-3`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.905 kcal/mol`, QED `0.6859`, GPU MD `UNSTABLE_EJECTED` (`1x1 ps`, `mean RMSD = 99.0 A`, `N/A` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['D(2) dopamine receptor', 'Ki', '=', '0.118'], ['Serotonin 2 (5-HT2) receptor', 'Ki', '=', '0.55'], ['D(2) dopamine receptor', 'Kd', '=', '0.097'], ['D(2) dopamine receptor', 'Kd', '=', '0.097']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL2106948`, parent `CHEMBL267932` Mespiperone, `CAS 87539-19-3`, `CID 119146`) documents **N-Methylspiperone** (`Mespiperone C 11`) as a radiolabeled butyrophenone neuroleptic with picomolar/subnanomolar `D2` (`Ki = 0.118 nM`, `Kd = 0.097 nM`) and `5-HT2` (`Ki = 0.55 nM`) affinity, plus complete `UNSTABLE_EJECTED` MD dissociation (`99.0 A`).

## Verdict
**REJECTED_CLINICAL_SAFETY**: Subnanomolar D2/5-HT2 butyrophenone neuroleptic PET tracer (Mespiperone C 11, D2 Ki=0.118 nM, 5-HT2 Ki=0.55 nM) + UNSTABLE_EJECTED MD failure (99.0 A).