## Target & Docking Summary
- Target: Nicotinamide N-methyltransferase (nnmt, CHEMBL2346486)
- Candidate: nnmt_CHEMBL102587 (CHEMBL102587)
- SMILES: O=CNc1cccc2c(O)c(C(=O)O)cnc12
- Docking: Consensus -8.927 kcal/mol (Conf1 -8.725, Conf2 -9.128), 13 contacts, 8 polar contacts (ALA168_A, ALA198_A, ALA247_A, ASP167_A, ASP197_A, LEU164_A, SER201_A, SER213_A, TYR204_A, TYR20_A), max Tanimoto 0.2157, QED 0.6904. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (8-formamido-4-hydroxyquinoline-3-carboxylic acid), max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 232.19, ALogP 1.21, PSA 99.52, HBD 3, HBA 4, RotB 3, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM): 0 nM records.
- ChEMBL All Activities (2 records, CHEMBL1122954 / PMID 2857792, J Med Chem 1985):
  - CHEMBL376 (Rattus norvegicus): Rat passive cutaneous anaphylaxis (PCA) antiallergic assay = 62.0% at 60 mg/kg i.p., and 0.0% (inactive) at 100 mg/kg p.o.

## Structural & ADMET Assessment (PK / Formanilide Alert)
- Clean of <100 nM off-targets in ChEMBL, with high polar contact density (8 polar contacts) in the NNMT pocket and low lipophilicity (ALogP 1.21).
- However, ChEMBL data document 0% oral activity at 100 mg/kg p.o. in rats (PMID 2857792), signaling poor oral bioavailability/permeability (PSA 99.52 A^2 + carboxylic acid).
- In addition, the aryl-formamide (formanilide) group can hydrolyze metabolically to an 8-amino-4-hydroxyquinoline aniline/chelator (Ames/DILI alert). No NNMT IC50, hERG, or Ames data exist in ChEMBL.

## Verdict
UNCERTAIN_NEEDS_DATA - No <100 nM off-target in ChEMBL and strong NNMT polar anchoring (8 polar contacts), but 0% oral efficacy at 100 mg/kg p.o. in rats (PMID 2857792), formanilide-to-aniline hydrolysis alert, and absent NNMT/Ames/MD data require verification.