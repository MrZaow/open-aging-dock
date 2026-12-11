## Target & Candidate Overview
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)], `CHEMBL1293255`).
- **Candidate**: `BROAD_03242` — **Paliperidone** (9-hydroxyrisperidone), `CHEMBL1621`, PubChem CID `9823781`, CAS `147663-01-2`, Launched (`max_phase = 4.0`).
- **Docking Summary**: Ensemble Vina `-10.854 kcal/mol` (`conf1=-10.708`, `conf2=-10.999`), `max_tanimoto=0.1932`, QED `0.6903`, 17 contacts / 4 polar contacts.

## Verified ChEMBL Pharmacology & Cardiac/CNS Safety
- **Primary Mechanisms**: Dopamine D2 antagonist (`CHEMBL217`) and 5-HT2A antagonist (`CHEMBL224`).
- **ChEMBL Potencies (16/49 activities < 100 nM)**: `5-HT2A Ki = 0.83 nM`, `D2 Ki = 1.6 nM`, `alpha2C-adrenergic Ki = 2.7 nM`, `alpha2B-adrenergic Ki = 4.0 nM`, `5-HT7 Ki = 6.8 nM`. Direct 15-PGDH (`CHEMBL1293255`) hits: **0**.
- **FDA Black Box Warning (`black_box_warning = 1`)**: Increased mortality in elderly patients with dementia-related psychosis (1.6–1.7-fold excess cardiovascular/infectious mortality in pooled placebo-controlled trials).
- **hERG Liability (`CHEMBL240`)**: Direct ChEMBL hERG `IC50 = 1000.0–1300.0 nM` (`CHEMBL3430320`, `CHEMBL1671772`, `CHEMBL1137783`), carrying QT-prolongation risk.

## PubMed Novelty & Clinical PK Realism
- **PubMed Novelty**: `"paliperidone" AND 15-PGDH` returned **0 hits**. PK/safety literature includes PMIDs `33507525`, `30000552`, `40430517`.
- **PK & Therapeutic Window**: Plasma protein binding is ~74% (`fu ~ 0.26`), ER tablet `Tmax ~ 24 h`. Even low clinical exposures saturate D2/5-HT2A receptors (`Ki = 0.83–1.6 nM`), inducing extrapyramidal symptoms, sedation, hyperprolactinemia, orthostatic hypotension, and metabolic dysfunction long before micromolar 15-PGDH engagement.

## Regimen Classification & Verdict
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`** (unacceptable CNS, cardiac/hERG, and elderly mortality risks for either chronic daily or intermittent anti-aging use). Not recommended for MD or wet-lab follow-up (`CAS 147663-01-2` available if ever needed strictly as a negative/tool control).