## Target & Docking / MD Summary
- Target: ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (cd38, CHEMBL4660)
- Candidate: cd38_CHEMBL41407 (CHEMBL41407)
- SMILES: CC(=O)N1CCN(c2cc3c(cc2F)c(=O)c(C(=O)O)cn3-c2ccc(F)cc2)CC1
- Docking & MD: Consensus -10.789 kcal/mol (Conf1 -10.974, Conf2 -10.604), 9 contacts, 5 polar contacts, QED 0.695. MD: STABLE_BINDER (mean RMSD 1.103 A, interaction energy -33.54 kcal/mol).

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (N-acetyl-piperazinyl 1-(4-fluorophenyl)fluoroquinolone-3-carboxylic acid), MW 427.41, ALogP 2.64, PSA 82.85, HBD 1, HBA 5, Ro5 violations 0.
- ChEMBL Activity Query (11 antibacterial MIC records, document CHEMBL1122831 / PMID 3934382, J Med Chem 1985):
  - Staphylococcus aureus (CHEMBL352): MIC = 0.2 ug.mL-1 (~468 nM).
  - Staphylococcus epidermidis (CHEMBL353): MIC = 0.78 ug.mL-1.
  - Streptococcus pyogenes (CHEMBL356), Escherichia coli (CHEMBL354), Klebsiella pneumoniae (CHEMBL350): MIC = 1.56 ug.mL-1.
  - Enterococcus faecium (CHEMBL357), Klebsiella aerogenes (CHEMBL612508): MIC = 3.1 ug.mL-1.
  - Pseudomonas aeruginosa (CHEMBL348), Acinetobacter (CHEMBL614424): MIC = 12.5 ug.mL-1.

## Clinical Safety & Literature Rationale (PMID 3934382)
- CHEMBL41407 is a potent broad-spectrum 1-(4-fluorophenyl)fluoroquinolone antibiotic (PMID 3934382, difloxacin/temafloxacin structural series).
- Chronic daily administration of a sub-ug/mL broad-spectrum antibiotic (MIC 0.2 ug/mL S. aureus, 1.56 ug/mL E. coli) as a CD38 longevity agent is clinically untenable due to gut microbiome ablation, antimicrobial resistance selection, and fluoroquinolone class toxicities (mitochondrial DNA depletion, tendinopathy, QTc prolongation, phototoxicity, and temafloxacin-like hemolytic/renal/hepatic risk).

## Verdict
REJECTED_CLINICAL_SAFETY - Confirmed potent broad-spectrum 1-(4-fluorophenyl)fluoroquinolone antibiotic (MIC 0.2 ug/mL S. aureus, 1.56 ug/mL E. coli; PMID 3934382), incompatible with chronic longevity dosing due to microbiome ablation, AMR, and fluoroquinolone class toxicity.