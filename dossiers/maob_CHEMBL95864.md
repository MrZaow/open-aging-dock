## Target & Candidate Overview
- **Target**: `maob` (Monoamine oxidase B, `CHEMBL2039`).
- **Candidate**: `CHEMBL95864`, PubChem CID `275436`, MW `403.48`, ALogP `2.32`, PSA `114.14`, QED `0.7438`, Phase `Catalog`.
- **Docking Summary**: Ensemble Vina `-12.704 kcal/mol` (`conf1=-12.734`, `conf2=-12.673`), `max_tanimoto=0.2154`, 15 contacts / 3 polar contacts.

## Structural & Pharmacological Safety Disqualification
- **Reactive Warhead + Cytotoxic Antifolates**: SMILES `CC1(C)N=C(N)N=C(N)N1c1cccc(CCc2ccc(S(=O)(=O)F)cc2)c1` is a classic **Baker's antifolates** analog combining a **DHFR-inhibiting diamino-dihydrotriazine** core with an irreversible **aryl sulfonyl fluoride (`-SO2F`)** electrophilic warhead.
- **Liabilities**: `-SO2F` covalently labels nucleophilic Ser/Tyr/Lys residues across plasma and tissue proteins non-selectively, while diamino-dihydrotriazines inhibit host folate metabolism (myelosuppression/teratogenicity risk), and `PSA = 114.14 A^2` severely limits CNS BBB penetration needed for brain MAO-B.
- **ChEMBL / PubChem / PubMed**: `0` ChEMBL nM activities, `0 / 1` active PubChem assays, `0` PubMed MAO-B hits.

## Verdict
- **`REJECTED_CLINICAL_SAFETY`**: Irreversible covalent `-SO2F` warhead + antifolate DHFR motif + poor CNS PSA (`114 A^2`); unsuitable for chronic MAO-B aging repurposing.