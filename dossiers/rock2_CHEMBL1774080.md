## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `PF-00217830` (`CHEMBL1774080`, ChEMBL `CHEMBL1774080`, PubChem CID `11697676`, CAS `846032-02-8`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.401 kcal/mol`, QED `0.5721`, GPU MD `MARGINAL_BINDER` (`1x50 ps`, `mean RMSD = 3.136 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Schizophrenia']`, `mechs=[['Dopamine D2 receptor partial agonist', 'CHEMBL217']]`, `hERG=[]`, `acts=[['D(2) dopamine receptor', 'Ki', '=', '0.81'], ['5-hydroxytryptamine receptor 2A', 'Ki', '=', '0.14'], ['5-hydroxytryptamine receptor 1A', 'Ki', '=', '3.7'], ['Rattus norvegicus', 'Cmax', '=', '469.17']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL1774080`, `CAS 846032-02-8`, `CID 11697676`) documents **PF-00217830** as a `Dopamine D2 receptor partial agonist` (`D2 Ki = 0.81 nM`, `5-HT2A Ki = 0.14 nM`, `5-HT1A Ki = 3.7 nM`) indicated for `Schizophrenia`, combined with `MARGINAL_BINDER` MD drift (`3.136 A`). Antipsychotic D2/5-HT2A EPS/akathisia/orthostasis liability plus failed MD stability.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Subnanomolar antipsychotic D2/5-HT2A/5-HT1A ligand (PF-00217830, D2 Ki=0.81 nM, 5-HT2A Ki=0.14 nM) for schizophrenia + MARGINAL_BINDER MD drift (3.136 A).