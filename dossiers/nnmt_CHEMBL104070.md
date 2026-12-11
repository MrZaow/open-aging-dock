## Target & Docking Summary
- Target: Nicotinamide N-methyltransferase (nnmt, CHEMBL2346486)
- Candidate: nnmt_CHEMBL104070 (CHEMBL104070, 3-(trifluoromethyl)benzylphosphonic acid)
- SMILES: O=P(O)(O)Cc1cccc(C(F)(F)F)c1
- Docking: Consensus -9.094 kcal/mol (Conf1 -8.926, Conf2 -9.262), 12 contacts, 6 polar contacts (ALA168_A, ALA198_A, ALA247_A, ASP167_A, ASP197_A, LEU164_A, SER201_A, SER213_A, TYR204_A, TYR20_A), max Tanimoto 0.25, QED 0.78. MD verdict: null.
- Binding Plausibility: Fragment-sized polar anchor forms 6 polar contacts across SER201_A/SER213_A/TYR204_A/ASP167_A/ASP197_A while placing the lipophilic 3-CF3-phenyl ring into the aromatic/hydrophobic pocket (TYR20_A, LEU164_A).

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (Ro3-compliant fragment), max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 240.12, ALogP 2.38, PSA 57.53, HBD 2, HBA 1, RotB 2, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM, 1 record, document CHEMBL1128966):
  - CHEMBL2633 (Prostatic acid phosphatase, Homo sapiens): IC50 = 88000.0 nM (88 uM, pChEMBL = 4.06), Bioorg Med Chem Lett 1996.
- Off-Target Assessment: Zero <100 nM or <1 uM off-target hits in ChEMBL; only weak 88 uM inhibition of human prostatic acid phosphatase.

## Structural & ADMET Assessment (hERG / DILI / Permeability)
- No PAINS, aniline, hydrazide, reactive electrophile, or hERG-basic-amine alerts; low lipophilicity (ALogP 2.38) and small MW (240.12) keep hERG and DILI risk low.
- Key Optimization Note: As a free benzylphosphonic acid (dianionic at pH 7.4), passive cellular permeability is expected to be modest; if biochemical NNMT IC50 confirms activity, phosphonate ester prodrug masking and broad phosphatase (PTP1B) counter-screening are recommended.

## Verdict
PROMISING_NOVEL - Novel fragment lead (max Tanimoto 0.25, QED 0.78, 6 polar contacts) completely free of <100 nM ChEMBL off-targets (only 88 uM on human prostatic acid phosphatase, CHEMBL1128966) and free of structural toxicity alerts; advance to MD and biochemical NNMT IC50 testing.