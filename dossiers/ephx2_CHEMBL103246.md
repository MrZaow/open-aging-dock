## Target & Candidate Overview
- **Target**: `ephx2` (Soluble epoxide hydrolase / sEH, `CHEMBL2409`).
- **Candidate**: `CHEMBL103246`, PubChem CID `44332375`, MW `386.39`, ALogP `1.83`, PSA `109.85`, QED `0.6201`, Phase `Catalog`.
- **Docking Summary**: Ensemble Vina `-11.267 kcal/mol` (`conf1=-11.241`, `conf2=-11.293`), `max_tanimoto=0.2162`, 10 contacts / 3 polar contacts (`ASP335_A`, `ASP496_A`, `TYR383_A`, `TRP336_A`).

## Structural & Chemical Reactivity Audit
- **Reactive Warhead Alert**: SMILES `CS(=O)(=O)ON1C(=O)c2ccc(NC(=O)/C=C/c3ccccc3)cc2C1=O` contains an **N-(methylsulfonyloxy)phthalimide** (`N-mesyloxyphthalimide`), a well-known mechanism-based electrophilic acylating/Lossen-rearrangement warhead used to irreversibly inactivate serine proteases (releasing methanesulfonate and reactive isocyanate intermediates upon nucleophilic ring opening).
- **Secondary Alert**: Conjugated cinnamamide Michael acceptor.
- **ChEMBL / PubChem / PubMed**: `0` ChEMBL nM activities, `0 / 3` active PubChem assays, `0` CAS numbers, and `0` PubMed EPHX2 hits.

## Verdict
- **`REJECTED_CLINICAL_SAFETY`**: Chemically unstable, non-selective electrophilic N-sulfonyloxyphthalimide warhead will covalently modify off-target nucleophiles and hydrolyze in assay buffers. Do not advance to MD or wet-lab screening.