## Target & Candidate Overview
- **Target**: `hsd11b1` (11-beta-hydroxysteroid dehydrogenase 1, `CHEMBL4235`).
- **Candidate**: `BROAD_02692` — **Medroxyprogesterone**, `CHEMBL717`, PubChem CID `10631`, CAS `520-85-4`, Launched (`max_phase = 4.0`).
- **Docking Summary**: Ensemble Vina `-10.957 kcal/mol` (`conf1=-10.339`, `conf2=-11.575`), `max_tanimoto=0.2143`, QED `0.7795`, 15 contacts / 2 polar contacts.

## Verified ChEMBL Pharmacology & Boxed Warnings
- **Primary Mechanism**: Progesterone receptor agonist (`CHEMBL208`).
- **ChEMBL Potencies (47/100 activities < 100 nM)**: `Progesterone receptor EC50 = 0.10 nM`, `Ki = 0.34 nM`; `Androgen receptor Ki = 2.9 nM` / `IC50 = 6.1 nM`. PubChem assays: `0 / 2086` active.
- **FDA Black Box Warnings (`black_box_warning = 1`)**: ChEMBL flags **neurotoxicity, vascular toxicity, and cardiotoxicity**; FDA labels carry boxed warnings for **significant bone mineral density loss, thromboembolism (DVT/PE), cardiovascular events, and breast cancer risk**.

## PubMed Novelty & Clinical Safety
- **PubMed Novelty**: **Not novel** — `"medroxyprogesterone" AND HSD11B1` returned **6 hits**, including an in silico 11beta-HSD1 screening study (PMID `37255841`, 2023) and T-47D 11beta-HSD regulation (PMID `10822013`, `8593807`, `10086076`).
- **Additional Endocrine Risks**: Intrinsic glucocorticoid-like activity causes HPA-axis adrenal suppression and hyperglycemia.

## Regimen Classification & Verdict
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`**. Lacks novelty (6 PubMed hits) and carries FDA Black Box Warnings plus sub-nanomolar steroidal/thromboembolic liabilities incompatible with aging repurposing.