## Identity & Docking
- Candidate: **MK-0773** (BROAD_02805 / ChEMBL **CHEMBL3221237**, max_phase = 2.0), NLRP3 consensus -10.383 kcal/mol.
- RDKit profile: MW = 479.60, cLogP = 4.13, QED = 0.6927, PAINS = 0, BRENK = 0.

## Off-Target Pharmacology & Literature Safety (Live ChEMBL + PubMed)
- Potent human **Androgen Receptor (CHEMBL1871)** agonist/modulator:
  - EC50 = 0.65 nM (CHEMBL5126525)
  - IC50 = 6.6 nM (CHEMBL5137058), plus EC50 = 144.0 nM / IC50 = 196.0 nM (CHEMBL3217624).
- Literature classifies MK-0773 as a Selective Androgen Receptor Modulator (PMID 28137616, PMID 34814052, PMID 39285652, PMID 41722875).
- Furthermore, MK-0773 already failed orthogonal Boltz-2 Wave 2 co-folding on NLRP3 (inder_probability = 0.3098).

## Verdict
**REJECTED_CLINICAL_SAFETY** — potent < 1 nM endocrine androgen receptor pharmacology and weak Boltz-2 co-folding support.