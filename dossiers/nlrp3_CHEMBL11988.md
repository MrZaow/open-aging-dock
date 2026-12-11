## Target & Docking / MD Summary
- Target: NACHT, LRR and PYD domains-containing protein 3 (nlrp3, CHEMBL1741208)
- Candidate: nlrp3_CHEMBL11988 (CHEMBL11988)
- SMILES: CC1(C)C=C(n2ccccc2=O)c2cc(S(=O)(=O)NC(=O)NC3CCCCC3)ccc2O1
- Docking & MD: Consensus -9.845 kcal/mol (Conf1 -9.289, Conf2 -10.402), 12 contacts, 3 polar contacts (ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, MET408_A, MET661_A, PHE575_A, PRO352_A, TYR443_A), max Tanimoto 0.2632, QED 0.7332. MD: STABLE_BINDER (mean RMSD 1.407 A, interaction energy -41.41 kcal/mol).
- Pharmacophore Fit: Features an acidic cyclohexylsulfonylurea warhead engaging canonical NLRP3 Walker-A/pocket residues (ARG578_A, ALA227_A, ALA228_A) while replacing the MCC950 hexahydroindacene with a 2,2-dimethylchromene-2-pyridone core.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule, max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 457.55, ALogP 3.23, PSA 106.50, HBD 2, HBA 6, RotB 4, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM): 0 nM records.
- ChEMBL All Activities (2 records, CHEMBL1135733 / PMID 11855989, J Med Chem 2002):
  - CHEMBL3244 (Rat SUR2A / ABCC9, heart myocytes): pKD = 5.25 (Kd = 5.62 uM).
  - CHEMBL3244 (Rat SUR2B): Not tested (NT).

## Structural & ADMET Assessment (SUR1/SUR2 / hERG / DILI)
- Clean of <100 nM or <1 uM off-targets in ChEMBL (SUR2A Kd is weak at 5.62 uM).
- Balanced drug-like profile (MW 457.55, ALogP 3.23, PSA 106.50 A^2, QED 0.73, 0 Ro5 violations) with low hERG risk (acidic sulfonylurea, pKa ~5).
- Follow-up Counter-Screens: Because of the sulfonylurea motif and chromene origin (PMID 11855989), verify human SUR1/ABCC8 (hypoglycemia risk), SUR2A/2B, and NLRP3 IL-1beta IC50 alongside the chromene C=C double bond metabolic stability.

## Verdict
PROMISING_NOVEL - Canonical NLRP3 sulfonylurea warhead on a novel chromene-pyridone scaffold (max Tanimoto 0.2632, QED 0.73, 0 Ro5), validated STABLE_BINDER in MD (1.407 A, -41.41 kcal/mol) with no <1 uM off-targets in ChEMBL (SUR2A Kd = 5.62 uM, PMID 11855989).