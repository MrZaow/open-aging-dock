### Identity & Docking Context
- **Compound**: NVP-BHG712 (`BROAD_03113`, `CHEMBL3752910`, PubChem `CID 16747388`, CAS `940310-85-0`, SMILES `Cc1ccc(C(=O)Nc2cccc(C(F)(F)F)c2)cc1Nc1nc(-c2cccnc2)nc2c1cnn2C`)
- **Target**: 15-PGDH (`15pgdh`), consensus docking `-10.465 kcal/mol` near `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.

### Live ChEMBL, PubChem & Literature Evidence
- **Potent Multi-Kinase Activity**: ChEMBL records `100` nM activities including **`34` sub-100 nM** hits across Ephrin receptors: `EphA3 IC50 = 0.3 nM`, `EphA8 IC50 = 1.2 nM`, `EphB2 IC50 = 2.5 nM`, `EphA5 IC50 = 2.8 nM` (`CHEMBL5212743`), `EphA2 IC50 = 3.0 nM`, and `EphB4 IC50 = 3.0 nM` (`CHEMBL5210121`).
- **Physicochemical & Safety Liabilities**: MW `503.49`, `ALogP = 5.75` (**2 Ro5 violations**), QED `0.32`, TPSA `97.62`. PubMed PK/safety hits (`PMID 20803239`, `PMID 25402202`, `PMID 40256504`) document VEGF-driven angiogenesis blockade, VEGFR2/FGFR-1/TIE-2 polypharmacology, and ABCC10 transporter antagonism.
- **Novelty**: 1 non-mechanistic bioinformatics hit (`PMID 35617355`), no biochemical 15-PGDH validation. Beaker PAINS `0` (`MLSMR:vinyl michael acceptor1`).

### Verdict: REJECTED_CLINICAL_SAFETY
Sub-nanomolar pan-Ephrin/angiogenic RTK inhibition (`0.3-3.0 nM`), vascular/angiogenesis suppression toxicity, and poor drug-likeness (`MW 503.49`, `ALogP 5.75`, 2 Ro5 violations) disqualify NVP-BHG712 for systemic 15-PGDH inhibition.