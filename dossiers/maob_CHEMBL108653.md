## Target & Docking Summary
- Target: Monoamine oxidase B (maob, CHEMBL2039)
- Candidate: maob_CHEMBL108653 (CHEMBL108653)
- SMILES: O=C(NNC(=O)c1cccc2ccccc12)c1ccc(Cl)c(Cl)c1
- Docking: Consensus -11.543 kcal/mol (Conf1 -12.147, Conf2 -10.94), 12 contacts, 3 polar contacts (CYS172_A, GLN206_A, ILE198_A, ILE199_A, LEU164_A, LEU167_A, LEU171_A, PHE168_A, PHE343_A), max Tanimoto 0.3704, QED 0.6734. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (N,N'-diacylhydrazine), MW 359.21, ALogP 4.22, PSA 58.20, HBD 2, HBA 2, RotB 2, Ro5 violations 0.
- ChEMBL Activity Query (7 records across PMID 9703465 and PubChem BioAssay CHEMBL1201862):
  - CHEMBL3471 (HIV-1 integrase): IC50 > 100000.0 nM (inactive, PMID 9703465).
  - PubChem qHTS AMA1-RON primary screen: Potency = 1584.9 nM (1.58 uM).
  - PubChem qHTS FMDV antiviral: 22387.2 nM; HCV: 31622.8 nM; PTHR (CHEMBL1793): 79432.8 nM; Human DNA polymerase iota (CHEMBL5391): 89125.1 nM.

## Structural & ADMET Assessment (Frequent-Hitter / Acylhydrazide Alert)
- Clean of <100 nM off-targets, but 5 separate PubChem qHTS hits (1.58-89.1 uM) signal potential frequent-hitter / metal-chelating / aggregation behavior on an N,N'-diacylhydrazine scaffold.
- Acylhydrazide hydrolysis poses DILI/hepatotoxicity and Ames alerts, while ALogP 4.22 + PSA 58.20 favor BBB penetration. No human MAO-B/A IC50s, hERG, or Ames data exist in ChEMBL.

## Verdict
UNCERTAIN_NEEDS_DATA - No <100 nM off-target in ChEMBL, but 5 PubChem qHTS hits (1.58-89.1 uM, CHEMBL1201862), N,N'-diacylhydrazine DILI/hydrolysis alert, and absent MAO-B/A, hERG, and Ames data require counter-screening.