## Target & Docking Summary
- Target: 11-beta-hydroxysteroid dehydrogenase 1 (hsd11b1, CHEMBL4235)
- Candidate: hsd11b1_CHEMBL104218 (CHEMBL104218)
- SMILES: C[C@]12CCC(=O)C(C(F)(F)F)=C1CCC1C2CC[C@]2(C)C(=O)CCC12
- Docking: Consensus -11.256 kcal/mol (Conf1 -10.614, Conf2 -11.897), 14 contacts, 3 polar contacts (ALA172_A, ALA223_A, ALA226_A, ILE121_A, LEU126_A, LEU217_A, NDP501_A, SER170_A, THR124_A, THR222_A), max Tanimoto 0.2167, QED 0.612. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (4-trifluoromethylandrost-4-ene-3,17-dione steroid), max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 354.41, ALogP 5.02 (1 Ro5 violation), PSA 34.14, HBD 0, HBA 2, RotB 0.
- ChEMBL Activity Query (standard_units=nM, 2 records, document CHEMBL1129816):
  - CHEMBL612545 (Steroid 5-alpha-reductase): Ki = 28.8 nM (pChEMBL = 7.54, enzymic kinetics method).
  - CHEMBL612545 (Steroid 5-alpha-reductase): Ki = 95.2 nM (pChEMBL = 7.02, isotope method).

## Clinical Safety & Literature Rationale (CHEMBL1129816)
- CHEMBL1129816 (Bioorg Med Chem Lett 1997: "Synthesis of 4-trifluoromethylsteroids: A novel class of steroid 5-reductase inhibitors") establishes CHEMBL104218 as a potent 28.8 nM steroid 5-alpha-reductase inhibitor.
- Potent <100 nM steroid 5-alpha-reductase off-target inhibition disrupts androgen/DHT endocrine signaling (clinical teratogenicity, endocrine/reproductive toxicity, post-finasteride-type neurosteroid effects) on a lipophilic steroid-dione scaffold (ALogP 5.02, PSA 34.14).

## Verdict
REJECTED_CLINICAL_SAFETY - Confirmed potent 28.8 nM (and 95.2 nM) steroid 5-alpha-reductase off-target inhibition (CHEMBL1129816) on a lipophilic steroid-dione scaffold (ALogP 5.02), failing the <100 nM off-target safety gate with endocrine/teratogenic risk.