## Target & Docking / MD Summary
- Target: NACHT, LRR and PYD domains-containing protein 3 (nlrp3, CHEMBL1741208)
- Candidate: nlrp3_CHEMBL27790 (CHEMBL27790)
- SMILES: C[C@H](C(N)=O)N1CC[C@@]23CCCC[C@@H]2[C@@H]1Cc1ccc(OCc2cccc(F)c2)cc13
- Docking: Consensus -10.184 kcal/mol (Conf1 -10.775, Conf2 -9.594), 11 contacts, 4 polar contacts (ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, PHE410_A, PHE575_A), max Tanimoto 0.1977, QED 0.78.
- MD Validation: STABLE_BINDER (mean RMSD = 1.517 A, interaction energy = -46.46 kcal/mol), indicating strong predicted pose stability in the NLRP3 NACHT cavity (including polar contacts around ARG578_A/GLU629_A/ASP662_A).

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule, max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 422.54, ALogP 4.34, PSA 55.56, HBD 1, HBA 3, RotB 5, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM): 0 nM biochemical records.
- ChEMBL All Activities (1 record, document CHEMBL1134457 / PMID 11170622):
  - CHEMBL376 (Rattus norvegicus): In vivo anticonvulsant activity preventing maximal electroshock (MES) seizures, ED50 = 18.1 mg.kg-1.

## Literature Context (PMID 11170622)
- CHEMBL1134457 (J Med Chem 2001; PMID 11170622: "Medicinal chemistry of neuronal voltage-gated sodium channel blockers") places CHEMBL27790 in a neuronal voltage-gated sodium channel (NaV) blocker series featuring a 3-fluorobenzyloxy morphinan-N-alaninamide core.

## Structural & ADMET Assessment (hERG / Ion Channels / CNS / Opioid)
- Ion-Channel & CNS Liability: Lipophilic basic tertiary amine (ALogP 4.34, PSA 55.56 A^2) with confirmed in vivo rat MES anticonvulsant efficacy (ED50 18.1 mg/kg) implies high BBB penetration and probable NaV channel blockade, alongside elevated hERG/cardiac NaV1.5 risk typical of lipophilic basic NaV blockers.
- Morphinan Scaffold Risk: The morphinan core warrants counter-screening against opioid (MOR/KOR/DOR), sigma, and NMDA receptors.
- Data Gaps: No NLRP3 biochemical/cellular IL-1beta IC50, no hERG IC50, no NaV1.x/Nav1.5 patch-clamp data, and no opioid/NMDA panel in ChEMBL.

## Verdict
UNCERTAIN_NEEDS_DATA - Strong NLRP3 MD profile (STABLE_BINDER, 1.517 A RMSD, -46.46 kcal/mol) and no <100 nM off-target in ChEMBL, but in vivo rat MES anticonvulsant activity (ED50 18.1 mg/kg; NaV-blocker series, PMID 11170622) on a lipophilic basic morphinan scaffold requires NLRP3, NaV/hERG, and opioid/sigma counter-screening.