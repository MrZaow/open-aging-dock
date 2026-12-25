<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4543294 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nlrp3_CHEMBL4543294` | **Target**: `nlrp3` | **ChEMBL ID**: `CHEMBL4543294` (pref_name: `None`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `8002736` | **InChIKey**: `WZSRXTALXQMERA-UHFFFAOYSA-N` | **Synonyms (sample)**: CHEMBL4543294, AKOS001137353, NCGC00281012-01, AB01281664-01, Z48852521
- **SMILES**: `O=C1COc2ccc(-c3csc(Nc4ccccc4C(F)(F)F)n3)cc2N1`
- **RDKit Descriptors**: MW = `391.37` Da, ALogP = `4.9`, TPSA = `63.25` A^2, HBD = `2`, HBA = `5`, RotB = `3`, Ro5 violations = `0`, QED = `0.6664`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 0 (none)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL4543294"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: PMID:30523084.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`6` total, `CHEMBL4483862`, `PMID:30523084`)**:
  - `CHEMBL4543887` (`HepG2-CD81`, *Homo sapiens*, assay `CHEMBL4483864`): `HEPG2TOX ASSAY - CC50 = 5.54 uM` and `HEPG2TOX ASSAY - CC90 = 5.54 uM`.
  - `CHEMBL612653` (*Plasmodium berghei*, assay `CHEMBL4483863`): `LUCIFERASE INFECTION ASSAY - IC50 = 5.54 uM`, `IC90 > 10.0 uM`; `LUCIFERASE EXPRESSION CONTROL - IC50 > 10.0 uM`.
- **PK & Safety Conclusion**: Despite clean RDKit Ro5 (`0` violations) and `0` PAINS/Brenk alerts, `CHEMBL4543294` exhibits direct human hepatocyte cytotoxicity (`CC50 = CC90 = 5.54 uM`) equal to its phenotypic activity (`IC50 = 5.54 uM`), with `0` human PK/Cmax/fu/%F data. Blocked from chronic NLRP3 dosing (`PK_SAFETY_BLOCK`).