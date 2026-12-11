## Target & Docking Summary
- Target: Monoamine oxidase B (maob, CHEMBL2039)
- Candidate: maob_CHEMBL108888 (CHEMBL108888)
- SMILES: O=C(NNC(=O)c1ccccc1F)c1ccc2ccccc2c1
- Docking: Consensus -11.95 kcal/mol (Conf1 -12.095, Conf2 -11.805), 15 contacts, 3 polar contacts (CYS172_A, FAD600_A, GLN206_A, ILE198_A, ILE199_A, LEU164_A, LEU171_A, PHE168_A, PHE343_A, PRO102_A), max Tanimoto 0.3333, QED 0.7149. MD verdict: null.
- Binding Plausibility: Planar 2-naphthyl and 2-fluorophenyl rings occupy the bipartite MAO-B aromatic/entrance cavity spanning ILE199_A/PHE168_A toward FAD600_A, with the diacylhydrazine linker forming polar contacts near CYS172_A and GLN206_A.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule, max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 308.31, ALogP 3.05, PSA 58.20, HBD 2, HBA 2, RotB 2, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM, 3 records):
  - CHEMBL4090 (Protein kinase Pfmrk, Plasmodium falciparum): IC50 = 400.0 nM (pChEMBL = 6.40), document CHEMBL1177790 / PMID 20627564.
  - CHEMBL3471 (HIV-1 integrase): IC50 > 100000.0 nM (3'-processing and strand transfer), document CHEMBL1131060 / PMID 9703465.

## Literature Context (PMIDs 9703465, 20627564)
- PMID 20627564 notes Pfmrk shares sequence homology with human CDK7 and that compounds in that study were evaluated for selectivity against human CDK1, CDK2, CDK6, and CDK7; however, no human CDK IC50s are recorded for CHEMBL108888 in ChEMBL.
- PMID 9703465 screened hydrazide derivatives as potential chelating HIV-1 integrase inhibitors (inactive >100 uM here).

## Structural & ADMET Assessment (hERG / DILI / BBB)
- Acylhydrazide Alert: Contains an N,N'-diacylhydrazine (-C(=O)NHNHC(=O)-) moiety, raising metabolic hydrolysis risk (potential acylhydrazine release, DILI/hepatotoxicity, and Ames alerts) plus potential divalent-metal chelation.
- BBB & Data Gaps: PSA 58.20 A^2 and ALogP 3.05 support CNS/BBB permeability (required for MAO-B), but human MAO-B vs MAO-A selectivity, human CDK7/CDK1/2/6 counter-screen, hERG, and DILI/Ames assays are completely absent in ChEMBL.

## Verdict
UNCERTAIN_NEEDS_DATA - No <100 nM human off-target in ChEMBL, but 400 nM Pfmrk (CDK7-homolog) kinase activity (PMID 20627564), N,N'-diacylhydrazine DILI/metabolic alert, and missing MAO-A/B, human CDK, hERG, and Ames data require counter-screening before MD/advancement.