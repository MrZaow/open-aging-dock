<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL94669 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nlrp3_CHEMBL94669` | **Target**: `nlrp3` | **ChEMBL ID**: `CHEMBL94669` (pref_name: `None`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `275905` | **InChIKey**: `DRXFUCPIPWOMGU-UHFFFAOYSA-N` | **Synonyms (sample)**: CHEMBL94669
- **SMILES**: `CC1(C)N=C(N)N=C(N)N1c1ccc(CCc2ccc(S(=O)(=O)F)cc2)c(Cl)c1`
- **RDKit Descriptors**: MW = `437.93` Da, ALogP = `2.97`, TPSA = `114.14` A^2, HBD = `2`, HBA = `7`, RotB = `5`, Ro5 violations = `0`, QED = `0.6977`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 0 (none)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL94669"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: PMID:1895302.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`1` total, `CHEMBL1125208`, `PMID:1895302`, 1991)**:
  - `CHEMBL4564` (`Dihydrofolate reductase`, *Mus musculus* L1210 leukemia tumors, assay `CHEMBL668841`): `Log 1/C = 7.85` (`standard_units: null`).
- **Structural Reactivity Alert**:
  - Although RDKit PAINS and Brenk catalogs return `0` matches, the SMILES explicitly contains an aryl sulfonyl fluoride (`S(=O)(=O)F`) electrophilic covalent warhead capable of non-selective protein modification (Ser/Tyr/Lys/His).
- **PK & Safety Conclusion**: Potent antifolate DHFR off-target activity (`Log 1/C = 7.85`) combined with a reactive `-SO2F` warhead and `0` human PK/Cmax/fu/%F data (`PK_SAFETY_BLOCK`).