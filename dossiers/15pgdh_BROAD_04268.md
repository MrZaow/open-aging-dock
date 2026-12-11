## Target & Candidate Overview
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)], `CHEMBL1293255`).
- **Candidate**: `BROAD_04268` — **TC-S-7004**, `CHEMBL3094448`, PubChem CID `57523919`, CAS `1386979-55-0`, Preclinical (`MW 498.33`, `ALogP 3.82`, `PSA 126.07 A^2`, `QED 0.37`, `PAINS = 0`).
- **ChEMBL & PubMed**: **`DYRK1A IC50 = 22.0 nM`**, **`DYRK1B IC50 = 68.0 nM`**, `SW-620 EC50 = 1,900 nM`. `0 / 84` PubChem assays; `0` PubMed 15-PGDH hits.
- **Gaps**: Pending OpenMM MD (`md_verdict = null`), borderline MW (`498 Da`) / high PSA (`126 A^2`) limiting oral permeability, and potent `22 nM` DYRK1A off-target.
- **Verdict**: **`UNCERTAIN_NEEDS_DATA`** — run OpenMM MD and 15-PGDH vs DYRK1A IC50 (`CAS 1386979-55-0`).