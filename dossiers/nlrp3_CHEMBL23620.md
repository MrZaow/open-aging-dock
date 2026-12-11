## Target & Docking / MD Summary
- Target: NACHT, LRR and PYD domains-containing protein 3 (nlrp3, CHEMBL1741208)
- Candidate: nlrp3_CHEMBL23620 (CHEMBL23620)
- SMILES: O=C(c1ccc2c(c1)c1c3c(cc4c1n2C(=O)CC4)CNCC3)N1CCOCC1
- Docking & MD: Consensus -9.915 kcal/mol (Conf1 -10.042, Conf2 -9.789), 11 contacts, 3 polar contacts (ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, MET661_A), max Tanimoto 0.2111, QED 0.6947. MD: STABLE_BINDER (mean RMSD 1.518 A, interaction energy -37.99 kcal/mol).

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (pentacyclic carbazolone morpholine-amide), max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 389.46, ALogP 2.50, PSA 63.57, HBD 1, HBA 5, RotB 1, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM): 0 nM records.
- ChEMBL All Activities (12 records, document CHEMBL1135887 / PMID 11881995, J Med Chem 2002):
  - CHEMBL211 (Human Muscarinic M2): Log 1/M = 4.71 free (~19.5 uM) and 5.21 NMS-liganded (~6.2 uM), cooperativity > 3.0.
  - CHEMBL216 (Human Muscarinic M1): Log 1/M = 5.1 free (~7.9 uM) and 4.7 NMS-liganded (~20 uM), cooperativity < 0.2.
  - CHEMBL1821 (Human Muscarinic M4): Log 1/M = 5.14 (~7.2 uM), cooperativity = 0.8.
  - CHEMBL245 (Human Muscarinic M3): Log 1/M = 4.45 (~35.5 uM), cooperativity < 0.2.

## Structural & ADMET Assessment
- Completely free of <100 nM or <1 uM off-targets in ChEMBL (all muscarinic allosteric affinities are 6.2-35.5 uM).
- Attractive physicochemical profile (MW 389.46, ALogP 2.50, PSA 63.57 A^2, RotB 1, QED 0.69) with zero PAINS/reactive alerts and strong MD stability (1.518 A RMSD, -37.99 kcal/mol).
- Watch-out for follow-up: Verify >=10-30x selectivity over human M2/M1/M4 muscarinic allosteric modulation (~6-8 uM, PMID 11881995) and hERG alongside biochemical NLRP3 IC50.

## Verdict
PROMISING_NOVEL - Novel scaffold (max Tanimoto 0.2111, QED 0.69, ALogP 2.50) with strong NLRP3 MD stability (STABLE_BINDER, 1.518 A, -37.99 kcal/mol) and no <100 nM or sub-micromolar ChEMBL off-targets (only 6.2-35.5 uM muscarinic allosteric binding, PMID 11881995).