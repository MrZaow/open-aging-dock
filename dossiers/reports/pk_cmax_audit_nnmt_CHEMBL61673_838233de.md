<!-- task_key=pk_cmax_audit:nnmt_CHEMBL61673 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nnmt_CHEMBL61673` | **Target**: `nnmt` | **ChEMBL ID**: `CHEMBL61673` (pref_name: `None`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `486250` | **InChIKey**: `QRLBIKRXEQOMSF-YFKPBYRVSA-N` | **Synonyms (sample)**: (3S)-8-hydroxy-3-methyl-1-oxo-isochromane-5-carboxylic acid, CHEMBL61673, (3S)-8-Hydroxy-3-methyl-1-oxoisochromane-5-carboxylic acid, 2522921-02-2
- **SMILES**: `C[C@H]1Cc2c(C(=O)O)ccc(O)c2C(=O)O1`
- **RDKit Descriptors**: MW = `222.2` Da, ALogP = `1.19`, TPSA = `83.83` A^2, HBD = `2`, HBA = `4`, RotB = `1`, Ro5 violations = `0`, QED = `0.6971`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 0 (none)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL61673"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: PMID:11454459.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`4` total, `CHEMBL1133881`, `PMID:11454459`, 2001)**:
  - `CHEMBL398` (`KB` human epidermoid carcinoma, *Homo sapiens*, `CHEMBL699655`): `IC50 = 3.0 ug.mL-1`.
  - `CHEMBL614277` (`BC1 cell line` human breast cancer, `CHEMBL651288`): `IC50 = 3.0 ug.mL-1`.
  - `CHEMBL364` (*Plasmodium falciparum* K1, `CHEMBL857559`): `IC50 = 4.0 ug.mL-1`.
  - `CHEMBL360` (*Mycobacterium tuberculosis* H37Ra, `CHEMBL751556`): inactive at 200 ug/mL (`MIC` value null).
- **PK & Safety Conclusion**: Marine fungal metabolite (5-carboxymellein from *Halorosellinia oceanica*) with non-selective human cell cytotoxicity (`IC50 = 3.0 ug.mL-1` in KB and BC1) and `0` human PK/Cmax/fu/%F data (`PK_SAFETY_BLOCK`).