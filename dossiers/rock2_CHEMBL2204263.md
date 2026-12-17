## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `JNJ-41443532` (`CHEMBL2204263`, ChEMBL `CHEMBL2204263`, PubChem CID `46208367`, CAS `1228650-83-6`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.991 kcal/mol`, QED `0.5884`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.74 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Diabetes Mellitus, Type 2']`, `mechs=[['C-C chemokine receptor type 2 antagonist', 'CHEMBL4015']]`, `hERG=[['Inhibition', '=', '21.0', '%'], ['IC50', '>', '50000.0', 'nM']]`, `acts=[['C-C chemokine receptor type 2', 'Ki', '=', '9600.0'], ['Rattus norvegicus', 'Cmax', '=', '207.24'], ['Mus musculus', 'Cmax', '=', '153.36'], ['Rhesus monkey', 'Cmax', '=', '1533.58']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL2204263`, `CAS 1228650-83-6`, `CID 46208367`, `bbw=0`, `wd=False`, `Ro5=0`, `MW 482.53`, `ALogP 2.52`, `PSA 94.56 A^2`) annotates **JNJ-41443532** as a `CCR2 antagonist` for `Diabetes Mellitus, Type 2` with clean `hERG` (`IC50 > 50,000 nM`, `21.0%` inh) and favorable preclinical CV safety, plus zero ROCK2 literature. However, ChEMBL records weak `CCR2 Ki = 9,600 nM`, `QED 0.5884` (<0.60), higher MD RMSD drift (`2.740 A`), and lacks direct `ROCK2 IC50` and human clinical safety publications.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 CCR2 antagonist (JNJ-41443532, hERG IC50>50 uM / 21% inh, QED 0.5884, STABLE_BINDER 2.740 A, bbw=0) needing ROCK2 IC50 & CCR2 potency verification.