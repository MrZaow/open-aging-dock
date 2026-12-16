## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `DOMPERIDONE` (`CHEMBL4594380`, ChEMBL `CHEMBL4594380`, PubChem CID `3151`, CAS `57808-66-9`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.254 kcal/mol`, QED `0.5103`, GPU MD `UNSTABLE_EJECTED` (`1x1 ps`, `mean RMSD = 99.0 A`, `N/A` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Gastroparesis', 'Multiple Sclerosis, Relapsing-Remitting', 'Multiple Sclerosis, Chronic Progressive', 'Gastroenteritis', 'Premature Birth', 'Gastroesophageal Reflux']`, `mechs=[['Dopamine D2 receptor antagonist', 'CHEMBL217']]`, `hERG=[['IC50', '=', '162.0', 'nM'], ['IC50', '=', '162.18', 'nM'], ['IC50', '=', '162.18', 'nM'], ['IC50', '=', '57.54', 'nM']]`, `acts=[['D(2) dopamine receptor', 'IC50', '=', '2.8'], ['Serotonin 3 (5-HT3) receptor', 'IC50', '>', '100.0'], ['D(2) dopamine receptor', 'IC50', '=', '2.5'], ['Voltage-gated inwardly rectifying potassium channel KCNH2', 'IC50', '=', '162.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL4594380`, parent `CHEMBL219916` Domperidone, `CAS 57808-66-9`, `CID 3151`) demonstrates **nanomolar `hERG` (`KCNH2`) blockade (`IC50 = 57.54–162.18 nM`)** and potent `D2` antagonism (`IC50 = 2.5–2.8 nM`) alongside complete `UNSTABLE_EJECTED` MD dissociation (`99.0 A`). Disqualifying torsades de pointes / sudden cardiac death risk.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Severe hERG cardiotoxin (Deudomperidone / Domperidone, hERG IC50=57.5-162.2 nM, D2 IC50=2.5 nM) with FDA QT/cardiac death warning + UNSTABLE_EJECTED (99.0 A).