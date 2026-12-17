## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ABAPERIDONE` (`CHEMBL151475`, ChEMBL `CHEMBL151475`, PubChem CID `3037308`, CAS `183849-43-6`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.075 kcal/mol`, QED `0.4202`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.774 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['D(2) dopamine receptor', 'IC50', '=', '17.0'], ['5-hydroxytryptamine receptor 2A', 'IC50', '=', '6.2'], ['D(1A) dopamine receptor', 'Ki', '=', '239.0'], ['D(2) dopamine receptor', 'Ki', '=', '12.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL151475`, `CAS 183849-43-6`, `CID 3037308`) documents **Abaperidone** (`FI-8602`) as a potent `D2` (`IC50 = 17.0 nM`, `Ki = 12.0 nM`), `5-HT2A` (`IC50 = 6.2 nM`), and `D1A` (`Ki = 239.0 nM`) antipsychotic (`QED 0.4202`). Antipsychotic D2/5-HT2A antagonism carries EPS, weight/metabolic dysregulation, orthostasis, sedation, and QT/hERG risks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Atypical antipsychotic D2/5-HT2A antagonist (Abaperidone / FI-8602, D2 Ki=12 nM, 5-HT2A IC50=6.2 nM, QED 0.4202) carrying EPS, metabolic & QT class risk.