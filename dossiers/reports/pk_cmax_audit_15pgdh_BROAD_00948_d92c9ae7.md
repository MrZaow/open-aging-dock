<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00948 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CCG-1423 (`BROAD_00948`) -> 15-PGDH (`15pgdh_BROAD_00948`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Regulatory & Clinical Status**: Preclinical chemical probe (`CHEMBL4303616`, PubChem `CID 2726015`, `max_phase=null`, `oral=false`). **OpenFDA returned `0` records** and **ClinicalTrials.gov returned `0` trials**.
- **Human PK Gaps**: Across `434` EuropePMC hits (`22` targeted `pk/tox` PubMed `[tiab]` hits), **zero human dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** exist. Physicochemical profile (`MW 454.75`, `ALogP 5.07`, `PSA 67.43 Å²`, `HBD 2`, `1` Ro5 violation, `QED 0.49`) indicates poor aqueous solubility and high lipophilicity.

## 2. ChEMBL Potencies, Mechanism, and Cytotoxicity/Safety Blockers
- **ChEMBL (`CHEMBL4303616`)**: **Zero `15-PGDH` bioactivity** (docking `-10.925 kcal/mol`, `md_verdict: null`). Instead, potently activates human **mitochondrial caseinolytic protease P (`HsClpP`, `CHEMBL4523305`)** at **`EC50 = 10.5 nM`** (`pChEMBL = 7.98`; `Kd = 8,413.5 nM`; `PMID:38329974`), triggering mitochondrial protein degradation and ATF3-mediated stress.
- **Broad Mammalian Cytotoxicity in ChEMBL**: Exhibits non-selective antiproliferative/cytotoxic activity across malignant and **normal non-malignant** cells: **`SW-620 IC50 = 15.5 µM`**, **`HCT-116 IC50 = 20.5 µM`**, **`DLD-1 IC50 = 29.8 µM`**, **normal human hepatocyte `L02 IC50 = 30.4 µM`**, **rat cardiomyoblast `H9c2 IC50 = 35.5 µM`**, `HCT-15 IC50 = 37.5 µM`, `SW480 IC50 = 41.3 µM`, `HEK293 IC50 = 55.4 µM`, and `PC-3` viability inhibition (`44%` at `10 µM`).
- **Transcriptional & Neurotoxicity Blockers (`PMID:38841882`, `PMID:39586415`, `PMID:38421133`)**: CCG-1423 inhibits MRTF/SRF-mediated transcription and **reduces global RNA synthesis** (`PMID:38841882`), while SRF is essential for animal survival (`PMID:39586415`). In rat spinal cord injury (`PMID:38421133`), CCG-1423 impaired axonal regrowth and **significantly increased primary neuronal apoptosis**.

## 3. Audit Conclusion
- `10.5 nM` HsClpP mitochondrial protease activation, global RNA/SRF transcriptional blockade, cytotoxicity in normal L02/H9c2/neuronal cells, and zero human PK or 15-PGDH activity mandate `PK_SAFETY_BLOCK`.