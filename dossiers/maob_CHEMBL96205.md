## Target & Docking Summary
- Target: Monoamine oxidase B (maob, CHEMBL2039)
- Candidate: maob_CHEMBL96205 (CHEMBL96205)
- SMILES: COc1ccc(-n2ncc(C(=O)Nc3ccc(C(F)(F)F)cc3)c2C)cc1
- Docking: Consensus -11.834 kcal/mol (Conf1 -11.616, Conf2 -12.051), 15 contacts, 2 polar contacts (CYS172_A, GLN206_A, ILE198_A, ILE199_A, ILE316_A, LEU164_A, LEU171_A, PHE103_A, PHE168_A, PHE343_A), max Tanimoto 0.3871, QED 0.7325. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (pyrazole-4-carboxamide), max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 375.35, ALogP 4.46, PSA 56.15, HBD 1, HBA 4, RotB 4, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM, 2 cellular records, CHEMBL1130610 / PMID 9873623):
  - CHEMBL372 (Homo sapiens): Immunosuppressant activity in human mixed leukocyte response (HMLR), IC50 = 340.0 nM (pChEMBL = 6.47).
  - CHEMBL376 (Rattus norvegicus): Immunosuppressant activity in rat mixed leukocyte response (MLR), IC50 = 1000.0 nM (pChEMBL = 6.00).

## Structural & ADMET Assessment (Immunotoxicity / DILI / BBB)
- Immunosuppression Liability: Confirmed 340 nM inhibition of human mixed leukocyte response (PMID 9873623) indicates potent anti-proliferative or immunomodulatory off-target activity (undesirable for chronic aging/neuroprotection).
- Metabolism & Data Gaps: PSA 56.15 A^2 and ALogP 4.46 predict BBB penetration, and amide hydrolysis could release 4-(trifluoromethyl)aniline (DILI/methemoglobinemia alert). No human MAO-B/MAO-A IC50s, no DHODH/kinase target deconvolution, and no hERG data exist in ChEMBL.

## Verdict
UNCERTAIN_NEEDS_DATA - No <100 nM single-target record, but confirmed 340 nM human mixed leukocyte immunosuppression (PMID 9873623) and 4-(trifluoromethyl)anilide alert require MAO-B/A, DHODH/cytotoxicity, and hERG counter-screening.