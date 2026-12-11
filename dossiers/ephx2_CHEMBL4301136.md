## Target & Docking Summary
- Target: Soluble epoxide hydrolase (ephx2, CHEMBL2409)
- Candidate: ephx2_CHEMBL4301136 (CHEMBL4301136)
- SMILES: NC1=NC2(CCCCC2)N(c2ccc(OCc3cn(Cc4ccccc4)nn3)cc2)C(N)=N1
- Docking: Consensus -11.621 kcal/mol (Conf1 -11.548, Conf2 -11.694), 12 contacts, 3 polar contacts (ASP335_A, LEU408_A, LEU499_A, MET339_A, MET419_A, PHE497_A, SER412_A, TRP336_A, TRP525_A, TYR383_A), max Tanimoto 0.1667, QED 0.603. MD verdict: null.

## Verified ChEMBL Bioactivity & Close-Analog Profile
- Molecule Metadata: Small molecule, max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 444.54, ALogP 3.02, PSA 119.94, HBD 2, HBA 9, RotB 6, Ro5 violations 0.
- ChEMBL Activity Query (CHEMBL4301136): 0 nM assays and 0 total bioactivity records in ChEMBL.
- ChEMBL 100%-Similar Parent/Salt Match (CHEMBL4175341, similarity 100%):
  - Mycobacterium tuberculosis (CHEMBL360): MIC50 = 19200.0 nM (19.2 uM), MIC90 > 100000.0 nM.
  - Other >=80% ChEMBL analogs (CHEMBL4300178, CHEMBL4170849, CHEMBL4302544): 0 recorded activities.

## Structural & ADMET Assessment
- Antifolate / DHFR Pharmacophore Risk: The spiro-cyclohexane 4,6-diamino-1,2-dihydro-1,3,5-triazine core is a classic cycloguanil-like dihydrofolate reductase (DHFR) inhibitor motif, raising potential human DHFR antiproliferative/hematologic off-target risk that is completely unprofiled in ChEMBL.
- Permeability & Data Gaps: Relatively high polar surface area (PSA 119.94 A^2, 9 HBAs) may limit passive oral/tissue permeability. Zero human sEH IC50, zero human DHFR counter-screen, and zero hERG/DILI data exist in ChEMBL.

## Verdict
UNCERTAIN_NEEDS_DATA - Clean of <100 nM off-targets in ChEMBL (100% analog CHEMBL4175341 shows only 19.2 uM Mtb MIC50), but the cycloguanil-like 4,6-diamino-dihydrotriazine DHFR pharmacophore and zero human sEH/DHFR/hERG data require counter-screening before MD/advancement.