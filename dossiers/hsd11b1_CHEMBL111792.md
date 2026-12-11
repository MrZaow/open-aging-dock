## Target & Docking Summary
- Target: 11-beta-hydroxysteroid dehydrogenase 1 (hsd11b1, CHEMBL4235)
- Candidate: hsd11b1_CHEMBL111792 (CHEMBL111792)
- SMILES: C[C@]12CCC3C(CC[C@H]4C[C@H](O)CC[C@]34C)C1CCCN2C(=O)C(F)(F)F
- Docking: Consensus -11.663 kcal/mol (Conf1 -10.733, Conf2 -12.593), 16 contacts, 3 polar contacts (ALA223_A, ALA226_A, GLY216_A, ILE121_A, LEU171_A, LEU215_A, LEU217_A, MET233_A, NDP501_A, SER170_A), max Tanimoto 0.2059, QED 0.6632. MD verdict: null.
- Binding Plausibility: Tetracyclic steroid core engages the hydrophobic pocket near cofactor NDP501_A and catalytic SER170_A, consistent with steroid-mimetic substrate recognition.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule, max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 387.49, ALogP 4.53, PSA 40.54, HBD 1, HBA 2, RotB 0, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM, 1 record):
  - CHEMBL1907607 (GABA-A receptor; anion channel, Rattus norvegicus): [35S]-TBPS displacement IC50 = 430.0 nM (pChEMBL = 6.37), document CHEMBL1133108 / PMID 10966737.
- ChEMBL All Activities (5 records, all from CHEMBL1133108 / PMID 10966737):
  - CHEMBL2095167 (Rat GABA-A receptor alpha-1/beta-2/gamma-2, Xenopus oocytes): Electrophysiological potentiation Activity = 1.11 at 0.1 uM, 1.91 at 1 uM, 10.12 at 10 uM, and direct activity 0.5 at 10 uM without GABA.

## Literature Context (PMID 10966737)
- CHEMBL1133108 (J Med Chem 2000; PMID 10966737) describes CHEMBL111792 as an N-trifluoroacetyl 17a-aza-D-homosteroid neurosteroid analogue of anesthetic steroids (3alpha,5alpha)- and (3alpha,5beta)-3-hydroxypregnan-20-one.

## Structural & ADMET Assessment (hERG / DILI / BBB)
- BBB & CNS Sedation Risk: Very low PSA (40.54 A^2) and high lipophilicity (ALogP 4.53, MW 387.49) predict high BBB permeability, compounding sub-micromolar GABA-A positive allosteric modulation (IC50 430 nM TBPS, 10.12x potentiation at 10 uM) with sedation/anesthetic liability.
- Selectivity Gaps: No human 11-beta-HSD1 (CHEMBL4235) IC50, no 11-beta-HSD2 counter-screen (mineralocorticoid/hypertension risk), no steroid nuclear receptor panel, and no hERG/DILI data in ChEMBL.

## Verdict
UNCERTAIN_NEEDS_DATA - No <100 nM human off-target in ChEMBL, but moderate 430 nM rat GABA-A off-target activity (10.12x PAM potentiation at 10 uM) on an anesthetic neurosteroid scaffold (PMID 10966737) plus missing human HSD1/HSD2, GABA-A, and hERG data preclude advancement without counter-screening.