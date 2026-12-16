## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `OSI-7904` (`CHEMBL169896`, ChEMBL `CHEMBL169896`, PubChem CID `135403832`, CAS `139987-54-5`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.215 kcal/mol`, QED `0.269`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.851 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms', 'Head and Neck Neoplasms', 'Colorectal Neoplasms']`, `mechs=[['Thymidylate synthase inhibitor', 'CHEMBL1952']]`, `hERG=[]`, `acts=[['Thymidylate synthase', 'Ki', '=', '0.09'], ['SW480', 'CGI', '=', '0.8'], ['MCF7', 'CGI', '=', '0.2'], ['MOLT-4', 'Ki', '=', '0.3']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/PubChem (`CHEMBL169896`, `CAS 139987-54-5`, `CID 135403832`) documents **OSI-7904** (`GW1843`) as an ultrapotent `Thymidylate synthase inhibitor` (`Ki = 0.09 nM`; `SW480 CGI = 0.8 nM`, `MCF7 CGI = 0.2 nM`, `MOLT-4 Ki = 0.3 nM`) formulated as liposomal IV `OSI-7904L` for gastric, head/neck, and colorectal neoplasms (`QED 0.269`, `PSA 152.69 A^2`, `MW 500.51`, `Ro5=1`). Direct antiproliferative/cytotoxic chemotherapy hazard.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Cytotoxic oncology thymidylate synthase inhibitor (OSI-7904 / GW1843, Ki=0.09 nM, QED 0.269, PSA 152.69 A^2) for gastric/colorectal/HNSCC tumors.