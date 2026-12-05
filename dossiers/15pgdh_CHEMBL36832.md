## Identity & Docking
- Candidate: **CHEMBL36832**, 15-PGDH consensus Vina score -11.211 kcal/mol.
- RDKit profile: MW = 374.35, cLogP = 3.58, QED = 0.6868, PAINS = 0, BRENK = 0.

## Off-Target Pharmacology (Live ChEMBL)
- Live ChEMBL bioactivity shows potent inhibition of human **3-oxo-5-alpha-steroid 4-dehydrogenase 2 (CHEMBL1856, SRD5A2)**: Ki = 120.0 nM (CHEMBL1128677).
- While just above the < 100 nM automatic rejection threshold, ~120 nM endocrine SRD5A2 inhibition presents non-trivial anti-androgenic off-target risk without experimental 15-PGDH selectivity data.

## Verdict
**UNCERTAIN_NEEDS_DATA** — requires biochemical selectivity verification against human SRD5A2 (Ki = 120 nM); 15-PGDH campaign already has two higher-priority finalists (losmapimod and AI_PERI_08).