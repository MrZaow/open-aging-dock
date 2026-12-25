<!-- task_key=pk_cmax_audit:nnmt_CHEMBL122750 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nnmt_CHEMBL122750` | **Target**: `nnmt` | **ChEMBL ID**: `CHEMBL122750` (pref_name: `None`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `44347730` | **InChIKey**: `QRIIYZXQMOYHAI-UHFFFAOYSA-N` | **Synonyms (sample)**: None
- **SMILES**: `O=C(O)C1=Cc2cc(Cl)ccc2CC1=O`
- **RDKit Descriptors**: MW = `222.63` Da, ALogP = `1.93`, TPSA = `54.37` A^2, HBD = `1`, HBA = `2`, RotB = `1`, Ro5 violations = `0`, QED = `0.7391`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 1 (Michael_acceptor_4)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL122750"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: PMID:15203146.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`4` total, `CHEMBL1137934`, `PMID:15203146`, 2004)**:
  - `CHEMBL2039` (`Amine oxidase [flavin-containing] B` / MAO-B, *Homo sapiens*, `CHEMBL729888`): `IC50 = 22.91 nM` (`pChEMBL = 7.64`).
  - `CHEMBL1951` (`Amine oxidase [flavin-containing] A` / MAO-A, *Homo sapiens*, `CHEMBL856175`): `IC50 = 501.19 nM` (`pChEMBL = 6.30`).
  - `CHEMBL2095205` (`Monoamine oxidase`): `Selectivity = 1.34`.
- **PK & Safety Conclusion**: Carries an RDKit Brenk `Michael_acceptor_4` reactive electrophile alert, potent `<100 nM` human MAO-B inhibition (`IC50 = 22.91 nM`) plus sub-micromolar MAO-A inhibition (`501.19 nM`), and `0` human PK/Cmax/fu/%F data (`PK_SAFETY_BLOCK`).