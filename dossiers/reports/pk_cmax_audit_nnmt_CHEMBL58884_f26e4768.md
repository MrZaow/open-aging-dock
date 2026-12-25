<!-- task_key=pk_cmax_audit:nnmt_CHEMBL58884 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nnmt_CHEMBL58884` | **Target**: `nnmt` | **ChEMBL ID**: `CHEMBL58884` (pref_name: `None`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `11776594` | **InChIKey**: `GEOGVWFVOHPTNF-UHFFFAOYSA-N` | **Synonyms (sample)**: 177327-05-8, 1,4-Naphthalenediol, 5,8-dihydro-6-(4-methyl-3-pentenyl)-, DTXSID40472388, RefChem:220928, DTXCID70423202
- **SMILES**: `CC(C)=CCCC1=CCc2c(O)ccc(O)c2C1`
- **RDKit Descriptors**: MW = `244.33` Da, ALogP = `3.87`, TPSA = `40.46` A^2, HBD = `2`, HBA = `2`, RotB = `3`, Ro5 violations = `0`, QED = `0.6256`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 2 (hydroquinone, isolated_alkene)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL58884"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: PMID:24291042.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`8` total across `CHEMBL1151602` [1996] and `CHEMBL3098125` [`PMID:24291042`, 2014])**:
  - `CHEMBL389` (`P388`, *Mus musculus*, `CHEMBL758427`): `IC50 = 2100.0 nM` (`pChEMBL = 5.68`).
  - `CHEMBL392` (`A549`, *Homo sapiens*, `CHEMBL619508`): `IC50 = 4900.0 nM` (`pChEMBL = 5.31`).
  - `CHEMBL384` (`HT-29`, *Homo sapiens*, `CHEMBL880169`): `IC50 = 4900.0 nM` (`pChEMBL = 5.31`).
  - `CHEMBL614919` (`SK-MEL-28`, *Homo sapiens*, `CHEMBL710053`): `IC50 = 4900.0 nM` (`pChEMBL = 5.31`).
  - `CHEMBL3471` (`HIV-1 integrase`, `CHEMBL3101348`): `0.0 %` inhibition at 50 uM.
- **PK & Safety Conclusion**: RDKit Brenk `hydroquinone` redox-cycling alert and `isolated_alkene`, corroborated by low-micromolar multi-line mammalian cytotoxicity (`IC50 = 2100-4900 nM`), with `0` human PK/Cmax/fu/%F data (`PK_SAFETY_BLOCK`).