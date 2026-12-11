## Target & Docking / MD Summary
- Target: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15pgdh, CHEMBL1293255)
- Candidate: 15pgdh_CHEMBL19945 (CHEMBL19945)
- SMILES: Oc1nc2cc(C#CCN3CCC(CCc4ccc(F)cc4)CC3)ccc2[nH]1
- Docking & MD: Consensus -11.47 kcal/mol (Conf1 -11.208, Conf2 -11.732), 18 contacts, 3 polar contacts (ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD301_A), max Tanimoto 0.2099, QED 0.6732. MD: STABLE_BINDER (mean RMSD 0.866 A, interaction energy -45.19 kcal/mol).

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule, max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 377.46, ALogP 4.10, PSA 52.15, HBD 2, HBA 3, RotB 4, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM, 1 record, CHEMBL1147596 / PMID 14980668):
  - CHEMBL2096666 (Glutamate NMDA receptor Grin1/Grin2b, Rattus norvegicus): IC50 = 481.0 nM (pChEMBL = 6.32, [3H]ifenprodil displacement).
- In Vivo Records (CHEMBL1147596 / PMID 14980668): Not active p.o. in rat 6-OHDA anti-Parkinsonian and formalin pain models.

## Structural & ADMET Assessment (NR2B / hERG / Propargylamine)
- Moderate 481 nM NMDA NR2B off-target affinity (within 100-1000 nM risk band) paired with low PSA (52.15 A^2) and ALogP 4.10 creates CNS NR2B liability unless 15-PGDH IC50 is single-digit nM.
- Contains a tertiary propargylamine (C#CCN) alert (potential CYP/MAO mechanism-based bioactivation) and a basic 4-(4-fluorophenethyl)piperidine pharmacophore (classic hERG risk).
- Data Gaps: No human 15-PGDH IC50, no human NR2B IC50, and no hERG/CYP/DILI counter-screen data in ChEMBL.

## Verdict
UNCERTAIN_NEEDS_DATA - Strong MD stability (STABLE_BINDER, 0.866 A, -45.19 kcal/mol) and no <100 nM off-target, but confirmed 481 nM rat NMDA NR2B off-target affinity (PMID 14980668) plus propargylamine and basic-amine hERG alerts require counter-screening.