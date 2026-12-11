## Target & Candidate Overview
- **Target**: `hsd11b1` (11-beta-hydroxysteroid dehydrogenase 1, `CHEMBL4235`).
- **Candidate**: `BROAD_00148` — **Abiraterone**, `CHEMBL254328`, PubChem CID `132971`, CAS `154229-19-3`, Launched (`max_phase = 4.0`).
- **Docking Summary**: Ensemble Vina `-11.638 kcal/mol` (`conf1=-10.699`, `conf2=-12.577`), `max_tanimoto=0.1477`, QED `0.6888`, 16 contacts / 2 polar contacts.

## Verified ChEMBL Pharmacology & Endocrine Toxicity
- **Primary Mechanisms**: `CYP17A1` inhibitor (`CHEMBL3522`), Androgen Receptor antagonist (`CHEMBL1871`), Steroid 5-alpha-reductase inhibitor (`CHEMBL2363075`).
- **ChEMBL Potencies (28/98 activities < 100 nM)**: `CYP17A1 IC50 = 1.0 nM`, `CYP21A2 IC50 = 32.4 nM`, `CYP3A4 IC50 = 230 nM`, `CYP11B1 IC50 = 1608 nM`; ChEMBL recorded `Cmax = 90 nM`. hERG (`CHEMBL240`) `AC50 > 30,000 nM`.

## PubMed Novelty & Clinical PK/Safety
- **PubMed Novelty**: `"abiraterone" AND HSD11B1` returned **1 hit** (PMID `40446578`, steroid biosynthesis regulation); clinical oncology references: PMIDs `35405085`, `39580202`, `38319800`.
- **PK & FDA Safety**: Up to **17-fold Cmax increase with food** (must be dosed fasting). Potent `1 nM` CYP17A1 ablation shuts down cortisol and androgen synthesis, triggering ACTH surge, **mineralocorticoid excess (hypertension, hypokalemia, fluid retention)**, **adrenal insufficiency** (mandating co-administered prednisone), and **hepatotoxicity**.

## Regimen Classification & Verdict
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`**. Severe steroidogenesis blockade and mandatory exogenous glucocorticoid co-administration make abiraterone unsuitable for 11beta-HSD1 aging repurposing.