## Target & Docking Summary
- Target: Soluble epoxide hydrolase (ephx2, CHEMBL2409)
- Candidate: ephx2_CHEMBL110481 (CHEMBL110481)
- SMILES: CC1(C)CCC(C)(C)c2cc(-c3cc(-c4ccc(C(=O)O)cc4)[nH]n3)ccc21
- Docking: Consensus -11.296 kcal/mol (Conf1 -10.993, Conf2 -11.598), 11 contacts, 1 polar contact, max Tanimoto 0.2206, QED 0.6095. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (synthetic retinoid benzoic acid), MW 374.48, ALogP 5.79 (1 Ro5 violation), PSA 65.98, HBD 2, HBA 2, RotB 3.
- ChEMBL Activity Query (2 records, CHEMBL1128509 / PMID 7636879, J Med Chem 1995):
  - Retinoic acid receptor (RAR, human promyelocytic leukemia cells): IC50 = 19.0 nM (pChEMBL = 7.72, [3H]ATRA displacement).
  - Differentiation-inducing activity (CD11b-positive cells): ED1/3 = 9e-10 M (0.9 nM).

## Clinical Safety & Literature Rationale (PMID 7636879)
- CHEMBL110481 is an ultra-potent synthetic nuclear retinoic acid receptor (RAR) ligand (19.0 nM binding IC50, 0.9 nM functional differentiation potency in human HL-60/leukemia cells; PMID 7636879) with high lipophilicity (ALogP 5.79).
- Sub-20 nM nuclear RAR modulation causes severe systemic retinoid liabilities (teratogenicity, hepatotoxicity, hypertriglyceridemia, mucocutaneous and skeletal toxicity), failing the <100 nM safety gate.

## Verdict
REJECTED_CLINICAL_SAFETY - Confirmed potent human retinoic acid receptor (RAR) ligand (IC50 = 19.0 nM, functional ED1/3 = 0.9 nM; PMID 7636879) with ALogP 5.79, failing the <100 nM nuclear-receptor off-target safety gate.