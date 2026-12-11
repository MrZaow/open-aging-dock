## Target & Docking / MD Summary
- Target: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15pgdh, CHEMBL1293255)
- Candidate: 15pgdh_CHEMBL19929 (CHEMBL19929)
- SMILES: CC(C)(C#Cc1ccc2[nH]c(O)nc2c1)N1CCC(Cc2ccc(F)cc2)CC1
- Docking & MD: Consensus -11.502 kcal/mol (Conf1 -11.485, Conf2 -11.52), 18 contacts, 4 polar contacts (ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A), max Tanimoto 0.1928, QED 0.6469. MD: STABLE_BINDER (mean RMSD 1.438 A, interaction energy -37.31 kcal/mol).

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule, max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 391.49, ALogP 4.49, PSA 52.15, HBD 2, HBA 3, RotB 3, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM, 1 record, CHEMBL1147596 / PMID 14980668):
  - CHEMBL2096666 (Glutamate NMDA receptor Grin1/Grin2b, Rattus norvegicus): IC50 > 1000.0 nM ([3H]ifenprodil displacement).
- ChEMBL In Vivo Records (2 records, CHEMBL1147596 / PMID 14980668):
  - Rattus norvegicus (CHEMBL376): Not active in 6-OHDA anti-Parkinsonian p.o. model and formalin neuropathic pain test.

## Structural & ADMET Assessment (hERG / Alkyne / BBB)
- Strong computational binding (STABLE_BINDER, 1.438 A RMSD) and clean in the tested 1 uM rat NR2B screen (IC50 > 1000 nM), with no <100 nM off-target in ChEMBL.
- However, the scaffold pairs a basic 4-(4-fluorobenzyl)piperidine (classic hERG pharmacophore at ALogP 4.49, PSA 52.15 A^2) with an internal aryl-propargylamine alkyne (metabolic bioactivation / CYP/reactive-metabolite alert) from an NR2B NMDA antagonist series (PMID 14980668).
- Data Gaps: No human 15-PGDH IC50, no hERG (CHEMBL240) IC50, and no human NR2B (>10 uM) or CYP/DILI counter-screen data.

## Verdict
UNCERTAIN_NEEDS_DATA - Excellent MD stability (STABLE_BINDER, 1.438 A) and rat NR2B IC50 > 1000 nM (PMID 14980668), but basic fluorobenzylpiperidine hERG risk (ALogP 4.49) and aryl-alkyne bioactivation alert require hERG, 15-PGDH IC50, and >10 uM NR2B counter-screening.