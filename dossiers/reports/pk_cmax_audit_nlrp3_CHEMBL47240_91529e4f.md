<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL47240 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nlrp3_CHEMBL47240` | **Target**: `nlrp3` | **ChEMBL ID**: `CHEMBL47240` (pref_name: `None`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `44291360` | **InChIKey**: `KVTPARWKGZYKAU-ZKQRDAHYSA-N` | **Synonyms (sample)**: CHEMBL47240, BDBM50076574
- **SMILES**: `C[C@H]1c2c([nH]c3ccccc23)[C@@H]2Oc3c(O)ccc4c3C23CCN(CC2CC2)C(C4)C13`
- **RDKit Descriptors**: MW = `412.53` Da, ALogP = `5.02`, TPSA = `48.49` A^2, HBD = `2`, HBA = `3`, RotB = `2`, Ro5 violations = `1`, QED = `0.6214`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 0 (none)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL47240"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: 0 indexed hits.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`4` total, `CHEMBL1135961`, `PMID:11755345`, 2002)**:
  - `CHEMBL269` (`Delta-type opioid receptor`, *Rattus norvegicus*, `CHEMBL757313`): `Ki = 2.3` (`standard_units: null`, [3H]DADL displacement).
  - `CHEMBL3952` (`Kappa-type opioid receptor`, *Cavia porcellus*, `CHEMBL873931`): `Ki = 36.0` (`standard_units: null`, [3H]U-69593 displacement).
  - `CHEMBL270` (`Mu-type opioid receptor`, *Rattus norvegicus*, `CHEMBL756656`): `Ki = 66.0` (`standard_units: null`, [3H]-DAMGO displacement).
  - `CHEMBL233` (`Mu-type opioid receptor`, *Homo sapiens*, `CHEMBL846269`): `Ratio = 29.0` (mu/delta selectivity).
- **PK & Safety Conclusion**: Hydrocodone/hydromorphone indole scaffold with `1` Ro5 violation (`ALogP 5.02`), `0` human PK/Cmax/fu/%F data, and potent pan-opioid receptor off-target binding (`Ki = 2.3 / 36.0 / 66.0`). Incompatible with chronic aging therapy (`PK_SAFETY_BLOCK`).