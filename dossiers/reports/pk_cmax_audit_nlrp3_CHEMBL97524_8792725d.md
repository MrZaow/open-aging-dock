<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL97524 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nlrp3_CHEMBL97524` | **Target**: `nlrp3` | **ChEMBL ID**: `CHEMBL97524` (pref_name: `None`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `9957260` | **InChIKey**: `IUJFZAIAEZRGHJ-VEYUFSJPSA-N` | **Synonyms (sample)**: CHEMBL97524, BDBM50079275, [(4aR,6R,7R,8aR)-6-Hydroxy-7-(4-phenyl-piperidin-1-yl)-octahydro-quinolin-1-yl]-phenyl-methanone
- **SMILES**: `O=C(c1ccccc1)N1CCC[C@@H]2C[C@@H](O)[C@H](N3CCC(c4ccccc4)CC3)C[C@H]21`
- **RDKit Descriptors**: MW = `418.58` Da, ALogP = `4.31`, TPSA = `43.78` A^2, HBD = `1`, HBA = `3`, RotB = `3`, Ro5 violations = `0`, QED = `0.8078`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 0 (none)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL97524"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: PMID:10425095.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`6` total, `CHEMBL1132318`, `PMID:10425095`, 1999)**:
  - `CHEMBL4767` (`Vesicular acetylcholine transporter`, *Homo sapiens*, `CHEMBL817829`): `Ki = 0.3 nM` (`pChEMBL = 9.52`) and `Ki = 13.1 nM` (`pChEMBL = 7.88`) by [3H]vesamicol displacement.
  - `CHEMBL3602` (`Sigma non-opioid intracellular receptor 1`, *Rattus norvegicus*, `CHEMBL809862`): `Ki = 41.0 nM` (`pChEMBL = 7.39`) and `Ki = 233.0 nM` (`pChEMBL = 6.63`).
  - `CHEMBL287` (`Sigma non-opioid intracellular receptor 1`, *Homo sapiens*, `CHEMBL882259`): `Ki = 110.0 nM` (`pChEMBL = 6.96`) and `Ki = 388.0 nM` (`pChEMBL = 6.41`).
- **PK & Safety Conclusion**: Sub-nanomolar `0.3 nM` human VAChT blockade causes severe central and peripheral cholinergic neurotoxicity, incompatible with chronic NLRP3 dosing; `0` human PK/Cmax/fu/%F data (`PK_SAFETY_BLOCK`).