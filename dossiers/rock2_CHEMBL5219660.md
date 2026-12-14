## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `JT-001` (`CHEMBL5219660`, ChEMBL `CHEMBL5219660`, PubChem CID `135240787`, CAS `2238819-65-1`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.389 kcal/mol`, QED `0.819`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.802 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Diabetes Mellitus, Type 2', 'Severe Acute Respiratory Syndrome']`, `mechs=[]`, `hERG=[['Inhibition', '=', '4.1', '%'], ['Inhibition', '=', '9.7', '%']]`, `acts=[['NACHT, LRR and PYD domains-containing protein 3', 'IC50', '=', '63.0'], ['NACHT, LRR and PYD domains-containing protein 3', 'IC50', '=', '1210.0'], ['NACHT, LRR and PYD domains-containing protein 3', 'IC90', '=', '6490.0']]`
- **Evidence**: High drug-likeness (QED=0.819, bbw=0, wd=False), low hERG risk (4.1-9.7% inhibition), NLRP3 inhibition (IC50=63.0 nM, Type 2 diabetes/SARS indications), and 1.802 A 3x100ps STABLE_BINDER MD; zero prior ROCK2 literature.

## Verdict
**PROMISING_NOVEL**: Oral Phase 3 NLRP3 inflammasome inhibitor (JT-001, NLRP3 IC50=63 nM, hERG 4-10% inh, QED 0.819, STABLE_BINDER 1.802 A) — dual anti-inflammaging candidate.