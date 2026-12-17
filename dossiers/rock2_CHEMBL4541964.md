## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ZATOLMILAST` (`CHEMBL4541964`, ChEMBL `CHEMBL4541964`, PubChem CID `90111638`, CAS `1606974-33-7`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-9.916 kcal/mol`, QED `0.5974`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 2.078 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Alzheimer Disease', 'Fragile X Syndrome', 'Neurocognitive Disorders']`, `mechs=[['Phosphodiesterase 4D inhibitor', 'CHEMBL288']]`, `hERG=[['IC50', '>', '10000.0', 'nM']]`, `acts=[['Unchecked', 'IC50', '=', '7.8'], ["3',5'-cyclic-AMP phosphodiesterase 4B", 'IC50', '=', '2013.0'], ['Unchecked', 'IC50', '=', '1018.0']]`
- **Evidence**: Selective PDE4D inhibitor (`CHEMBL288`, Alzheimer/Fragile X trials) with clean hERG (`IC50 > 10,000 nM`) and `2.078 A` MD; requires ROCK2 IC50 and PDE4-driven GI/emesis tolerance check.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phase 3 brain-penetrant PDE4D allosteric modulator (Zatolmilast, hERG IC50>10 uM, QED 0.5974, STABLE_BINDER 2.078 A) needing ROCK2 IC50 & emesis check.