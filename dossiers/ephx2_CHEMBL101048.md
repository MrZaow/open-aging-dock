## Target & Docking Summary
- Target: Soluble epoxide hydrolase (ephx2, CHEMBL2409)
- Candidate: ephx2_CHEMBL101048 (CHEMBL101048)
- SMILES: CC1CN(c2cc3c(cc2F)c(=O)c(C(=O)O)cn3-c2ccccc2)CC(C)N1
- Docking: Consensus -11.378 kcal/mol (Conf1 -11.876, Conf2 -10.88), 15 contacts, 4 polar contacts (ASP335_A, ASP496_A, LEU408_A, LEU417_A, LEU499_A, MET419_A, PHE267_A, PHE387_A, PHE497_A, PRO268_A), max Tanimoto 0.2048, QED 0.7132. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (1-phenyl-7-(3,5-dimethylpiperazinyl)-6-fluoroquinolone-3-carboxylic acid), MW 395.43, ALogP 3.01, PSA 74.57, HBD 2, HBA 5, Ro5 violations 0. Experimental pKa1 = 6.12, pKa2 = 8.58, LogD7.4 = -0.12.
- ChEMBL Activity Query (6 antibacterial MIC records, CHEMBL1128492 / PMID 7636859, J Med Chem 1995):
  - Escherichia coli (CHEMBL354): MIC = 0.4 ug.mL-1.
  - Pseudomonas aeruginosa (CHEMBL348): MIC = 1.6 ug.mL-1.
  - Staphylococcus aureus (CHEMBL352): MIC = 1.6 ug.mL-1.
  - Mycolicibacterium fortuitum (CHEMBL614983): MIC = 2.0 ug.mL-1.
  - Streptococcus pyogenes (CHEMBL356): MIC = 3.1 ug.mL-1.
  - Mycolicibacterium smegmatis (CHEMBL613088): MIC = 4.0 ug.mL-1.

## Clinical Safety & Literature Rationale (PMID 7636859)
- CHEMBL101048 is an active broad-spectrum 1-phenyl-6-fluoroquinolone antibiotic with sub-ug/mL Gram-negative potency (E. coli MIC 0.4 ug/mL, P. aeruginosa and S. aureus MIC 1.6 ug/mL).
- Chronic daily longevity dosing of an active fluoroquinolone antibacterial is precluded by gut microbiome disruption, AMR selection, and FDA Black Box fluoroquinolone class toxicities (mitochondrial/topoisomerase II toxicity, tendinopathy, QTc prolongation, peripheral neuropathy, phototoxicity).

## Verdict
REJECTED_CLINICAL_SAFETY - Confirmed potent broad-spectrum 1-phenyl-6-fluoroquinolone antibiotic (E. coli MIC 0.4 ug/mL, P. aeruginosa/S. aureus 1.6 ug/mL; PMID 7636859), incompatible with chronic longevity dosing.