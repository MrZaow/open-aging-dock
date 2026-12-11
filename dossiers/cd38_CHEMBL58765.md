## Target & Docking / MD Summary
- Target: ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (cd38, CHEMBL4660)
- Candidate: cd38_CHEMBL58765 (CHEMBL58765)
- SMILES: Cc1cc2c(cc1C(F)(F)F)N(C(=O)Nc1ccc(Oc3cccnc3C)nn1)CC2
- Docking & MD: Consensus -11.144 kcal/mol (Conf1 -11.755, Conf2 -10.533), 12 contacts, 3 polar contacts (ASP155_A, GLU146_A, LEU145_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, SER193_A, SER224_A, THR221_A), QED 0.641. MD: STABLE_BINDER (mean RMSD 2.105 A, interaction energy -24.33 kcal/mol).

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule, max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 429.40, ALogP 4.89, PSA 80.24, HBD 1, HBA 5, RotB 3, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM, 3 human GPCR records, CHEMBL1133064 / PMID 10969986):
  - CHEMBL225 (5-hydroxytryptamine receptor 2C / Human 5-HT2C): Ki = 3.162 nM (pChEMBL = 8.50).
  - CHEMBL1833 (5-hydroxytryptamine receptor 2B / Human 5-HT2B): Ki = 125.89 nM (pChEMBL = 6.90).
  - CHEMBL224 (5-hydroxytryptamine receptor 2A / Human 5-HT2A): Ki = 398.11 nM (pChEMBL = 6.40).
- In Vivo CNS Activity: Rattus norvegicus ID50 = 1.2 mg.kg-1 ip reversing mCPP-induced hypolocomotion (CHEMBL1133064 / PMID 10969986).

## Clinical Safety & Literature Rationale (PMID 10969986)
- PMID 10969986 (Bioorg Med Chem Lett 2000) establishes CHEMBL58765 as a potent, brain-penetrant selective 5-HT2C receptor inverse agonist (Ki = 3.162 nM) with sub-micromolar cross-reactivity at 5-HT2B (Ki = 125.89 nM, associated with cardiac valvulopathy risk) and 5-HT2A (Ki = 398.11 nM).
- Potent 3.16 nM human 5-HT2C engagement and 1.2 mg/kg in vivo CNS activity present unacceptable neuropsychiatric, appetite/metabolic, and serotonergic off-target liabilities for a chronic CD38 longevity candidate.

## Verdict
REJECTED_CLINICAL_SAFETY - Potent 3.162 nM human 5-HT2C GPCR inverse-agonist activity (CHEMBL225) plus 125.89 nM 5-HT2B (CHEMBL1833) and 1.2 mg/kg in vivo rat CNS activity (PMID 10969986) violate the <100 nM off-target safety gate.