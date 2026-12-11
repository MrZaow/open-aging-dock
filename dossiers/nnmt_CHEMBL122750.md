## Target & Docking Summary
- Target: Nicotinamide N-methyltransferase (nnmt, CHEMBL2346486)
- Candidate: nnmt_CHEMBL122750 (CHEMBL122750)
- SMILES: O=C(O)C1=Cc2cc(Cl)ccc2CC1=O
- Docking: Consensus -9.438 kcal/mol (Conf1 -9.341, Conf2 -9.535), 12 contacts, 5 polar contacts (ALA168_A, ALA198_A, ASP167_A, ASP197_A, LEU164_A, SER201_A, SER213_A, TYR204_A, TYR20_A, TYR242_A), max Tanimoto 0.1538, QED 0.7391. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (fragment-like, Ro3 pass), max_phase: null, withdrawn_flag: false, black_box_warning: 0, MW 222.63, ALogP 1.93, PSA 54.37, HBD 1, HBA 2, RotB 1, Ro5 violations 0.
- ChEMBL Activity Query (standard_units=nM, 2 potent human off-target records, document CHEMBL1137934 / PMID 15203146):
  - CHEMBL2039 (Amine oxidase [flavin-containing] B / Human MAO-B, Homo sapiens): IC50 = 22.91 nM (pChEMBL = 7.64).
  - CHEMBL1951 (Amine oxidase [flavin-containing] A / Human MAO-A, Homo sapiens): IC50 = 501.19 nM (pChEMBL = 6.30).
  - CHEMBL2095205 (Monoamine oxidase, Homo sapiens): Selectivity ratio (MAO-A/MAO-B) = 1.34 (pChEMBL ratio/metadata entry).

## Literature & Clinical Safety Rationale (PMID 15203146)
- CHEMBL1137934 (Bioorg Med Chem Lett 2004; PMID 15203146) characterizes this compound as a potent human monoamine oxidase inhibitor (human MAO-B IC50 = 22.91 nM, well below the 100 nM off-target rejection threshold, alongside 501.19 nM human MAO-A inhibition).
- Unintended dual MAO-B (22.91 nM) and MAO-A (501.19 nM) inhibition carries serious clinical CNS/cardiovascular interaction liabilities (tyramine pressor response, serotonin toxicity with SSRIs/sympathomimetics, neurotransmitter perturbation) incompatible with selective peripheral/metabolic NNMT inhibition.

## Structural & ADMET Assessment
- Low MW (222.63) and PSA (54.37 A^2) favor BBB penetration, maximizing CNS MAO-B/A engagement.
- Contains a conjugated alpha,beta-unsaturated ketone carboxylic acid moiety (potential Michael acceptor / reactive electrophile alert).
- No NNMT biochemical data or hERG/DILI data in ChEMBL.

## Verdict
REJECTED_CLINICAL_SAFETY - Confirmed potent 22.91 nM human MAO-B (CHEMBL2039) and 501.19 nM human MAO-A (CHEMBL1951) off-target inhibition (PMID 15203146), violating the <100 nM human off-target safety gate with CNS/DDI liability.