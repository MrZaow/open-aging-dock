<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00506 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — AZ-628 (`15pgdh_BROAD_00506`)

### 1. Verdict & Rationale
**Verdict: `PK_SAFETY_BLOCK`**
AZ-628 (`CHEMBL2144069`) is an unapproved preclinical pan-RAF kinase probe (`CT=0`, `OpenFDA=0`) with **no human PK data**. Despite stable docking/MD on 15-PGDH (`-9.771 kcal/mol`, `STABLE_BINDER`, `RMSD 1.383 Å`), it exhibits potent nanomolar antiproliferative cytotoxicity (`0.10–25.7 nM` across sensitive lines) and induces paradoxical pERK elevation in wild-type BRAF cells (`PMID:23398453`).

### 2. Live API Evidence
- **ChEMBL (`CHEMBL2144069`)**: `MW 451.53`, `ALogP 5.04`, `PSA 99.81 Å²`, `HBD 2`, `HBA 6`, `Ro5=1`. Potency: `BRAF V600E IC50 = 15.0 nM` (A375 pERK) and `34.0 nM` (biochemical, `PMID:23398453` / `CHEMBL2331403`). Sanger GDSC cell viability (`CHEMBL1201861`, 462 records): `ACN IC50 = 0.1009 nM`, `A101D = 5.82 nM`, `DU-4475 = 10.23 nM`, `COLO-829 = 25.65 nM`, `Calu-6 = 51.47 nM`, `EM-2 = 195.9 nM`. **0 15-PGDH assays**.
- **ClinicalTrials.gov v2**: `0` registered studies.
- **EuropePMC**: Preclinical literature confirms cytotoxic/ferroptotic sensitization in HCC (`PMID:41312539`), RIP3/necroptosis & MAPK/autophagy inhibition in chondrocytes/osteoclasts (`PMID:35952515`), ABCG2 MDR modulation at `3 µM` (`PMID:33364237`), and senescence-like resistance phenotypes (`PMID:39596009`). No human plasma `Cmax` or `t1/2` reported.
- **OpenFDA**: 0 drug labels, 0 adverse event reports.

### 3. Target Engagement & Safety Window
Absence of human PK combined with sub-nanomolar/nanomolar pan-RAF cytotoxicity, paradoxical MAPK activation in normal WT-BRAF tissues, and ABCG2 efflux interaction creates an unacceptable safety block for chronic 15-PGDH inhibition.