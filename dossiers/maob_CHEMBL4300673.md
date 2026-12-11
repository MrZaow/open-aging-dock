## Target & Docking Summary
- Target: Monoamine oxidase B (maob, CHEMBL2039)
- Candidate: maob_CHEMBL4300673 (CHEMBL4300673)
- SMILES: O=C(CN1CCC(Cc2ccccc2)CC1)c1ccc2ccccc2c1
- Docking: Consensus -11.646 kcal/mol (Conf1 -11.453, Conf2 -11.839), 11 contacts, 2 polar contacts (CYS172_A, GLN206_A, ILE198_A, ILE199_A, LEU171_A, PHE168_A, PHE343_A, PRO102_A, TYR326_A, TYR398_A), max Tanimoto 0.2373, QED 0.6092. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (alpha-(4-benzylpiperidin-1-yl)-2-acetonaphthone), max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 343.47, ALogP 4.98, PSA 20.31, HBD 0, HBA 2, RotB 5, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM, 1 record, CHEMBL6127041 / PMID 39243456, Eur J Med Chem 2024):
  - CHEMBL220 (Acetylcholinesterase, Homo sapiens): IC50 = 9130.0 nM (9.13 uM, pChEMBL = 5.04, Ellman's method).
- No <100 nM off-target hits recorded in ChEMBL.

## Structural & ADMET Assessment (hERG / CYP2D6 / BBB / Stability)
- High Lipophilicity & Basic Amine hERG Risk: Ultra-low PSA (20.31 A^2) combined with ALogP 4.98 and a basic 4-benzylpiperidine tertiary amine flanking a 2-naphthyl arylketone represents a classic high-risk hERG, CYP2D6, and sigma-1 receptor pharmacophore, with high CNS accumulation and potential metabolic alpha-aminoketone instability.
- Data Gaps: No human MAO-B / MAO-A IC50s, no hERG (CHEMBL240) IC50, no sigma-1 / CYP2D6 panel, and no MD stability validation.

## Verdict
UNCERTAIN_NEEDS_DATA - No <100 nM off-target in ChEMBL (only 9.13 uM human AChE, PMID 39243456), but ultra-low PSA (20.31) and ALogP 4.98 on a basic benzylpiperidine alpha-aminoketone create high hERG/sigma-1/CYP2D6 risk requiring counter-screening.