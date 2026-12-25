<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL8179 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nlrp3_CHEMBL8179` | **Target**: `nlrp3` | **ChEMBL ID**: `CHEMBL8179` (pref_name: `WIN-57294`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `130078` | **InChIKey**: `WHXJSJBKDGZVDA-UHFFFAOYSA-N` | **Synonyms (sample)**: 123942-05-2, Cpfdm-3-qca, 1-Cyclopropyl-6,8-difluoro-1,4-dihydro-7-(2,6-dimethyl-4-pyridinyl)-4-oxo-3-quinolinecarboxyic acid, DTXSID20154155, RefChem:907560
- **SMILES**: `Cc1cc(-c2c(F)cc3c(=O)c(C(=O)O)cn(C4CC4)c3c2F)cc(C)n1`
- **RDKit Descriptors**: MW = `370.36` Da, ALogP = `3.99`, TPSA = `72.19` A^2, HBD = `1`, HBA = `3`, RotB = `3`, Ro5 violations = `0`, QED = `0.7566`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 0 (none)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL8179" OR "WIN-57294"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: PMID:31404334, PMID:26695512, PMID:12459024, PMID:7629792, PMID:8410993.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`19` total across `6` docs)**:
  - `CHEMBL2094255` (`DNA topoisomerase II`, *Homo sapiens* HeLa): `EC50 = 7600.0 nM` (`pChEMBL = 5.12`) across `CHEMBL1126804` (`PMID:8410993`), `CHEMBL1128835`, `CHEMBL1128887`, `CHEMBL1136012` (`PMID:12459024`), and `CHEMBL1128834`.
  - `CHEMBL389` (`P388`, *Mus musculus*): `IC50 = 29000.0 nM` (`pChEMBL = 4.54`).
  - `CHEMBL3396` (`DNA topoisomerase 2-beta`, *Homo sapiens*): `EC50 > 54000.0 nM`.
  - Potent antibacterial MICs (`CHEMBL1128580`, `PMID:7629792`): `CHEMBL352` (*S. aureus*) `0.008 ug.mL-1`, `CHEMBL356` (*S. pyogenes*) `0.016 ug.mL-1`, `CHEMBL362` (*E. faecalis*) `0.06 ug.mL-1`, `CHEMBL354` (*E. coli*) `0.06 ug.mL-1`.
  - `CHEMBL375` (*Mus musculus* sc): `MTD = 600.0 mg kg-1`, `T/C = 31.0 %`.
- **PK & Safety Conclusion**: Genotoxic mammalian DNA topoisomerase II poisoning (`EC50 = 7600 nM`) and broad-spectrum antimicrobial disruption with `0` human PK/Cmax/fu/%F data (`PK_SAFETY_BLOCK`).