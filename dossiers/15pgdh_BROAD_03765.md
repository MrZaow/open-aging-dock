## Target & Candidate Overview
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)], `CHEMBL1293255`).
- **Candidate**: `BROAD_03765` — **Risperidone**, `CHEMBL85`, PubChem CID `5073`, CAS `106266-06-2`, Launched (`max_phase = 4.0`).
- **Docking Summary**: Ensemble Vina `-10.720 kcal/mol` (`conf1=-10.491`, `conf2=-10.949`), `max_tanimoto=0.2875`, QED `0.6577`, 15 contacts / 3 polar contacts.

## Verified ChEMBL Pharmacology & Cardiac/CNS Safety
- **Primary Mechanisms**: 5-HT2A (`CHEMBL224`), 5-HT2C (`CHEMBL225`), and Dopamine D2 (`CHEMBL217`) antagonist.
- **ChEMBL Potencies (78/100 activities < 100 nM)**: `5-HT2A Ki = 0.16 nM`, `D2 Ki = 0.44 nM`. Direct 15-PGDH (`CHEMBL1293255`) hits: **0**.
- **FDA Black Box Warning (`black_box_warning = 1`)**: Increased mortality in elderly patients with dementia-related psychosis.
- **hERG Liability (`CHEMBL240`)**: Potent ChEMBL hERG blockade `IC50 = 151.36 nM` (`CHEMBL1136167`), `162.18 nM` (`CHEMBL1142050`), `163.0 nM` (`CHEMBL1135758`) — roughly 6–8x more potent at hERG than paliperidone.

## PubMed Novelty & Clinical PK Realism
- **PubMed Novelty**: `"risperidone" AND 15-PGDH` returned **0 hits**. PK/safety references: PMIDs `33507525`, `11510628`, `12823080`.
- **PK & Window**: Rapid oral absorption (`Tmax 1–2 h`, plasma protein binding ~90% for risperidone and ~77% for active metabolite 9-OH-risperidone). Sub-nanomolar CNS D2/5-HT2A affinity (`0.16–0.44 nM`) plus `151 nM` hERG block completely precludes safe anti-aging repurposing.

## Regimen Classification & Verdict
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`**. Severe off-target neuroleptic pharmacology, potent hERG block, and FDA elderly mortality Black Box Warning rule out both chronic and pulse regimens.