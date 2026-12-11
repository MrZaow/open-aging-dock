## Target & Docking Summary
- Target: 11-beta-hydroxysteroid dehydrogenase 1 (hsd11b1, CHEMBL4235)
- Candidate: hsd11b1_CHEMBL109841 (CHEMBL109841)
- SMILES: CC12C=CC(=O)C=C1CCC1C3CC[C@](O)(C(=O)CO)C3(C)CC(O)[C@@]12F
- Docking: Consensus -10.874 kcal/mol (Conf1 -10.511, Conf2 -11.237), 17 contacts, 6 polar contacts (ALA172_A, ALA223_A, ALA226_A, GLY216_A, ILE121_A, LEU126_A, LEU171_A, LEU215_A, LEU217_A, MET233_A), max Tanimoto 0.1798, QED 0.6792. MD verdict: null.

## Verified ChEMBL Bioactivity & Off-Target Profile
- Molecule Metadata: Small molecule (9-alpha-fluoroprednisolone / synthetic fluorinated corticosteroid), MW 378.44, ALogP 1.65, PSA 94.83, HBD 3, HBA 5, RotB 2, Ro5 violations 0.
- ChEMBL All Activities (1 record, document CHEMBL1122453 / PMID 6827553, J Med Chem 1983):
  - CHEMBL376 (Rattus norvegicus): In vivo anti-inflammatory glucocorticoid Potency = 17.7 relative to hydrocortisone and hydrocortisone 21-acetate in the rat granuloma assay.

## Clinical Safety & Biological Rationale (PMID 6827553)
- Direct Mechanistic Contradiction: 11-beta-HSD1 inhibition aims to suppress intracellular glucocorticoid activation. CHEMBL109841 is an ultra-potent 9-alpha-fluorinated corticosteroid agonist with 17.7x the systemic anti-inflammatory glucocorticoid potency of hydrocortisone (PMID 6827553), alongside mineralocorticoid fluid/electrolyte retention risk.
- Chronic systemic exposure causes severe glucocorticoid toxicity (insulin resistance, Cushingoid phenotype, sarcopenia, osteoporosis, HPA-axis suppression, immunosuppression).

## Verdict
REJECTED_CLINICAL_SAFETY - Confirmed potent 9-alpha-fluorinated synthetic corticosteroid agonist (17.7x hydrocortisone potency in vivo, PMID 6827553); directly opposes 11-beta-HSD1 inhibition and carries severe systemic glucocorticoid toxicity.