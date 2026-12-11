## Target & Candidate Overview
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)], `CHEMBL1293255`).
- **Candidate**: `BROAD_04051` — **SNAP-94847**, `CHEMBL242004`, PubChem CID `16756754`, CAS `487051-12-7`, Preclinical (`MW 478.58`, `ALogP 7.04`, `PSA 41.57`, `QED 0.40`, `PAINS = 0`).
- **ChEMBL & PubMed**: **`MCH1R Ki = 2.2 nM`** (`IC50 = 230 nM`), `Alpha-1A Ki = 180 nM`, `D2 Ki = 7,400 nM`. `0 / 98` active PubChem assays; `0` PubMed 15-PGDH hits.
- **Gaps**: `ALogP = 7.04` + basic piperidine carries severe **hERG / phospholipidosis / solubility** risk (`0` hERG data in ChEMBL), plus pending OpenMM MD (`md_verdict = null`).
- **Verdict**: **`UNCERTAIN_NEEDS_DATA`** — run OpenMM MD, hERG counter-screen, and 15-PGDH IC50 (`CAS 487051-12-7`).