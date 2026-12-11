## Target & Docking / MD Summary
- Target: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15pgdh, CHEMBL1293255)
- Candidate: 15pgdh_CHEMBL19590 (CHEMBL19590)
- SMILES: Oc1nc2cc(C#CCN3CCC(=Cc4ccc(F)cc4)CC3)ccc2[nH]1
- Docking & MD: Consensus -11.229 kcal/mol (Conf1 -11.315, Conf2 -11.143), 18 contacts, 5 polar contacts, QED 0.68. MD: STABLE_BINDER (mean RMSD 1.693 A, interaction energy -43.87 kcal/mol).

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule, MW 361.42, ALogP 3.94, PSA 52.15, HBD 2, HBA 3, RotB 2, Ro5 violations 0.
- ChEMBL Activity Query (5 records across PMIDs 14980668 and 20692832):
  - CHEMBL1907603 (Human Glutamate NMDA receptor GRIN1/GRIN2B, Homo sapiens): Ratio IC50 = 0.1 (10x more potent than ifenprodil) in [3H]ifenprodil displacement on wild-type NR1/NR2B expressed in Xenopus oocytes, plus Ratio IC50 = 2.5 vs ifenprodil in radioligand binding (CHEMBL1221329 / PMID 20692832).
  - CHEMBL2096666 (Rat NMDA receptor Grin1/Grin2b, Rattus norvegicus): IC50 = 142.0 nM (pChEMBL = 6.85, CHEMBL1147596 / PMID 14980668).

## Clinical Safety & Structural Rationale
- Potent human NMDA NR1/NR2B off-target activity (0.1x ifenprodil IC50 in human NR1/NR2B oocytes, i.e., low-nanomolar <100 nM range; 142 nM in rat brain) combined with BBB-permeant PSA (52.15 A^2, ALogP 3.94) introduces major CNS NMDA-antagonist toxicity (dissociative/psychotomimetic effects, ataxia, cognitive impairment).
- Also carries a tertiary propargylamine bioactivation alert and basic arylidene-piperidine hERG liability.

## Verdict
REJECTED_CLINICAL_SAFETY - Potent human NMDA GRIN1/GRIN2B antagonist (0.1x ifenprodil IC50 on human NR1/NR2B, PMID 20692832; 142 nM rat NR2B, PMID 14980668) on a BBB-permeant propargylamine scaffold, failing the off-target CNS safety gate.