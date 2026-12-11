## Target & Candidate Overview
- **Target**: `hsd11b1` (11-beta-hydroxysteroid dehydrogenase 1, `CHEMBL4235`).
- **Candidate**: `BROAD_02698` — **Megestrol**, `CHEMBL1201139`, PubChem CID `19090`, CAS `3562-63-8`, Launched (`max_phase = 4.0`).
- **Docking Summary**: Ensemble Vina `-11.273 kcal/mol` (`conf1=-10.671`, `conf2=-11.875`), `max_tanimoto=0.2024`, QED `0.7833`, 14 contacts / 3 polar contacts.

## Verified ChEMBL Pharmacology & Paradoxical Glucocorticoid Risk
- **Primary Mechanism**: Progesterone receptor agonist (`CHEMBL208`).
- **ChEMBL Potencies (8/80 activities < 100 nM)**: `Progesterone receptor Ki = 1.44 nM`, **`Glucocorticoid receptor Ki = 8.77 nM` (`IC50 = 19.0 nM`)**, `Androgen receptor AC50 = 18.1 nM`. hERG (`CHEMBL240`) `AC50 > 30,000 nM`.
- **Biological Contradiction**: 11beta-HSD1 inhibition aims to *reduce* intracellular cortisol/GR signaling; megestrol directly activates the Glucocorticoid Receptor at `8.8 nM`, defeating the aging mechanism of action.

## PubMed Novelty & Clinical Safety
- **PubMed Novelty**: `"megestrol" AND HSD11B1` returned **0 hits**; safety reference PMID `32644631`.
- **FDA Clinical Warnings**: **Iatrogenic Cushing syndrome, HPA-axis adrenal suppression / secondary adrenal insufficiency, new-onset diabetes mellitus / severe hyperglycemia, and venous thromboembolism (DVT/PE)**.

## Regimen Classification & Verdict
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`**. Direct `8.8 nM` GR agonism causes Cushingoid/metabolic toxicity and thromboembolism while functionally counteracting 11beta-HSD1 inhibition.