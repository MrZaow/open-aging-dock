## Target & Docking Summary
- Target: Nicotinamide N-methyltransferase (nnmt, CHEMBL2346486)
- Candidate: nnmt_CHEMBL105687 (CHEMBL105687)
- SMILES: CC(=O)OCCCc1ccc(S(N)(=O)=O)cc1F
- Docking: Consensus -8.741 kcal/mol (Conf1 -8.94, Conf2 -8.542), 12 contacts, 7 polar contacts (ALA168_A, ALA198_A, ASP167_A, ASP197_A, LEU164_A, SER201_A, SER213_A, TYR204_A, TYR20_A, TYR242_A), max Tanimoto 0.1807, QED 0.6405. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (3-(2-fluoro-4-sulfamoylphenyl)propyl acetate), MW 275.30, ALogP 0.97, PSA 86.46, HBD 1, HBA 4, RotB 5, Ro5 violations 0.
- ChEMBL Activity Query (1 record, CHEMBL1125912 / PMID 1920359, J Med Chem 1991):
  - CHEMBL205 (Carbonic anhydrase 2, Homo sapiens): pH-stat assay recorded as ND (no quantitative IC50 reported).

## Structural & ADMET Assessment (Carbonic Anhydrase & Ester Liability)
- Carbonic Anhydrase Risk: Contains an unsubstituted primary arylsulfonamide (2-fluoro-4-sulfamoylphenyl) from a carbonic anhydrase inhibitor series (PMID 1920359). Primary arylsulfonamides routinely inhibit human CA I/II in the nM range (causing RBC sequestration, metabolic acidosis, nephrolithiasis).
- Plasma Ester Liability: Contains an unmasked aliphatic acetate ester (CC(=O)OCCC-), which is rapidly hydrolyzed by plasma/hepatic esterases in vivo to the corresponding primary alcohol.
- Data Gaps: CA II IC50 is ND in ChEMBL; no NNMT IC50, hERG, or plasma stability data exist.

## Verdict
UNCERTAIN_NEEDS_DATA - No <100 nM ChEMBL IC50 recorded (CA II listed as ND, PMID 1920359), but the primary arylsulfonamide carbonic-anhydrase warhead and labile aliphatic acetate ester require CA I/II counter-screening, plasma stability, and NNMT IC50 verification.