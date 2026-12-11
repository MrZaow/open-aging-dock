## Target & Candidate Overview
- **Target**: `nlrp3` (NACHT, LRR and PYD domains-containing protein 3, `CHEMBL1741208`).
- **Candidate**: `BROAD_04294` — **Tegobuvir (GS-9190)**, `CHEMBL1957287`, PubChem CID `23649154`, CAS `1000787-75-6`, Phase 3.
- **Docking Summary**: Ensemble Vina `-10.709 kcal/mol` (`conf1=-11.080`, `conf2=-10.337`), `max_tanimoto=0.2069`, QED `0.2482`, 13 contacts / 2 polar contacts.

## Verified ChEMBL Pharmacology & Cardiac Liability
- **Primary Mechanism**: HCV NS5B RNA-directed RNA polymerase non-nucleoside inhibitor (`CHEMBL4296320`, `EC50 = 0.7–2.9 nM`).
- **hERG Blockade (`CHEMBL240`)**: Direct ChEMBL hERG `IC50 = 794.33 nM`.
- **Clinical QT Prolongation**: Thorough QT/QTc clinical studies demonstrated **dose-dependent QT interval prolongation** on ECG, driving clinical deprioritization/discontinuation by Gilead.

## PubMed Novelty & Physicochemical Profile
- **PubMed Novelty**: `"tegobuvir" AND NLRP3` returned **1 hit** (PMID `36949176`, bioinformatic SARS-CoV-2/IPF repurposing screen). PK/HCV references: PMIDs `23177288`, `33718434`.
- **Drug-Likeness**: Low QED (`0.2482`) driven by bis-trifluoromethylbiphenyl lipophilicity.

## Regimen Classification & Verdict
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`**. Proven clinical QT/QTc prolongation (`hERG IC50 = 794 nM`) and low QED disqualify tegobuvir for chronic or intermittent aging repurposing.