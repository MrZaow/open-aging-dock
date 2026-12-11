### Identity & Structural Profile
- **Compound**: `CHEMBL112039` (`BDBM50061175`, PubChem `CID 44340434`, SMILES `CC(C1N=CC=N1)[C@H]1CCC2C3CCC4=CC(=O)CC[C@]4(C)C3CC[C@@]21C`).
- **Target & Docking**: 11beta-HSD1 (`hsd11b1`), consensus docking `-11.262 kcal/mol` contacting `NDP501_A` and catalytic **`SER170_A, TYR177_A`** (MD not yet run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Steroid Selectivity & Lipophilicity Gaps**: Unlike `CHEMBL113804`, `CHEMBL112039` is inactive at **CYP17A1 (`IC50 > 30,000.0 nM` `CHEMBL1130180`)**, `PAINS = 0` (`0/1` active PubChem assay, `0` PubMed 11b-HSD1 links). However, it violates Ro5 lipophilicity (**`ALogP = 5.25`**, `MW 366.55`), lacks MD stability, and retains an intact delta4-3-ketone steroid scaffold that requires nuclear hormone receptor (AR/PR/GR/MR) counter-screening plus `11beta-HSD1` vs `11beta-HSD2` enzymatic selectivity (`IC50`).

### Verdict: UNCERTAIN_NEEDS_DATA
CYP17A1-sparing (`>30 uM`) steroid engaging catalytic `SER170_A/TYR177_A`, awaiting MD, 11b-HSD1/2 selectivity, and steroid-receptor counter-screening (`ALogP 5.25`).