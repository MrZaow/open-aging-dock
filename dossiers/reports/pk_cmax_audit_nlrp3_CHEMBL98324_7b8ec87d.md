<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL98324 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nlrp3_CHEMBL98324` | **Target**: `nlrp3` | **ChEMBL ID**: `CHEMBL98324` (pref_name: `None`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `44329509` | **InChIKey**: `YDIIFVJEPLBNRX-HSVKNGHNSA-N` | **Synonyms (sample)**: CHEMBL98324, BDBM50105777
- **SMILES**: `C=C(C)CN1CCC23c4c5ccc(O)c4O[C@H]2C(=O)C2(Cc4ccccc4C2)C[C@@]3(O)C1C5`
- **RDKit Descriptors**: MW = `443.54` Da, ALogP = `3.09`, TPSA = `70.0` A^2, HBD = `2`, HBA = `5`, RotB = `2`, Ro5 violations = `0`, QED = `0.6985`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 1 (isolated_alkene)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL98324"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: PMID:11597422.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`5` total, `CHEMBL1134426`, `PMID:11597422`, 2001)**:
  - `CHEMBL236` (`Delta-type opioid receptor`, *Homo sapiens*, `CHEMBL756181`): `Ki = 41.0 nM` (`pChEMBL = 7.39`).
  - `CHEMBL237` (`Kappa-type opioid receptor`, *Homo sapiens*, `CHEMBL752207`): `Ki = 1000.0 nM` (`pChEMBL = 6.00`).
  - `CHEMBL233` (`Mu-type opioid receptor`, *Homo sapiens*, `CHEMBL757311`): `Ki = 2000.0 nM` (`pChEMBL = 5.70`).
  - `CHEMBL2095149` (`Opioid receptors; mu & delta`): `Selectivity ratio = 49.0`; `CHEMBL2095151` (`delta & kappa`): `Selectivity ratio = 24.0`.
- **PK & Safety Conclusion**: 17-(2-methylallyl)-noroxymorphone morphinan scaffold with RDKit Brenk `isolated_alkene` alert, potent `<100 nM` human Delta-opioid receptor affinity (`Ki = 41.0 nM`), and `0` human PK/Cmax/fu/%F data (`PK_SAFETY_BLOCK`).