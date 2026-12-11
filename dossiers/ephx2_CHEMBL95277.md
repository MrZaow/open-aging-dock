## Target & Docking Summary
- Target: Soluble epoxide hydrolase (ephx2, CHEMBL2409)
- Candidate: ephx2_CHEMBL95277 (CHEMBL95277)
- SMILES: Nc1ccc(-c2nn(C(=O)NC3CCCCC3)c(=O)c3cc4c(cc23)OCO4)cc1
- Docking: Consensus -12.11 kcal/mol (Conf1 -12.437, Conf2 -11.783), 14 pocket contacts, 3 polar contacts (ASP335_A, ASP496_A, GLN384_A, LEU408_A, LEU428_A, LEU499_A, MET339_A, MET419_A, PHE267_A, PHE387_A), max Tanimoto 0.2687, QED 0.6325. MD validation not yet run (md_verdict: null).

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule, max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 406.44, ALogP 3.26, PSA 108.47, HBD 2, HBA 7, RotB 2, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM): 0 biochemical nM assays recorded.
- ChEMBL All Activities (6 records, all from CHEMBL1133456 / PMID 10956193):
  - CHEMBL612558 (ADMET, DBA/2 mice): Anticonvulsant ED50 = 28.4 umol.kg-1 (clonic) and ED50 = 26.2 umol.kg-1 (tonic).
  - CHEMBL612558 (ADMET, DBA/2 mice): Acute neurotoxicity TD50 = 63.8 umol.kg-1, Protective Index = 2.2.
  - CHEMBL2362975: Rm = 0.108, CLogP = 4.0.

## Literature & Off-Target Risk (PMID 10956193)
- CHEMBL1133456 (Grasso et al., J Med Chem 2000; PMID 10956193) synthesized 4-(4-aminophenyl)-6,7-methylenedioxyphthalazin-1(2H)-ones as noncompetitive AMPA receptor antagonists modeled on GYKI 52466.
- While no <100 nM biochemical off-target IC50 is reported in ChEMBL, the scaffold shows in vivo CNS penetration and anticonvulsant/neurotoxic activity (TD50 = 63.8 umol/kg, PI = 2.2).

## Structural & ADMET Assessment
- Contains a primary aromatic amine (4-aminophenyl / aniline) genotoxicity/DILI alert and a 1,3-benzodioxole (methylenedioxy) CYP MBI alert, plus labile N-carbamoyl phthalazinone.
- Data gaps: No biochemical sEH (CHEMBL2409) IC50, no hERG (CHEMBL240) IC50, no AMPA receptor IC50, no Ames/DILI profiling.

## Verdict
UNCERTAIN_NEEDS_DATA - No verified <100 nM off-target IC50 in ChEMBL, but narrow in vivo mouse therapeutic index (PI=2.2), AMPA-antagonist CNS scaffold (PMID 10956193), and aniline + methylenedioxy alerts require hERG, Ames, AMPA counter-screen, and sEH IC50 verification.