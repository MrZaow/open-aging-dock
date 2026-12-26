<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4543412 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Clinical Exposure Audit: `15pgdh_CHEMBL4543412` (`CHEMBL4543412`)

- **Verdict**: `PK_SAFETY_BLOCK` (Target: `15pgdh`, Source phase: `Catalog`)
- **Identifiers**: ChEMBL `CHEMBL4543412` (parent `CHEMBL4543412`, linked IDs: `CHEMBL4543412`, `max_phase=None`), PubChem CID `10379516`
- **RDKit Physicochemical Profile**: MW=291.31 Da, ALogP=3.44, TPSA=51.32 A^2, HBD=1, HBA=3, RotB=2, Ro5_violations=0, QED=0.7866, PAINS=[None], Brenk=[None], InChIKey=XNGSHLQBTBCGOE-UHFFFAOYSA-N
- **Human PK & Regulatory Status**: ClinicalTrials.gov v2 hits = `0` (CHEMBL4543412:0); OpenFDA drug label hits = `0` (CHEMBL4543412:status=404/total=0); EuropePMC literature search for `CHEMBL4543412` = `0` clinical hits; Human `Cmax = N/A (0 human PK studies)`, `fu = N/A`, `%F = N/A`.

#### Verified ChEMBL Bioactivities & Safety/PK Evidence
- **ChEMBL Bioactivity (`CHEMBL4390684`, `PMID:30935796`)**: CYP1-bioactivated 4,6-diaryl-2-pyridone prodrug exhibiting cytotoxicity in human `MDA-MB-468` (`CHEMBL614335`, `IC50 = 800.0 nM`, `pChEMBL = 6.10`, `CHEMBL4392345`), TCDD-induced CYP1A1 `MCF7` (`CHEMBL387`, `IC50 = 800.0 nM`, `pChEMBL = 6.10`, `CHEMBL4392342`), low-CYP `MCF7` (`IC50 = 1600.0 nM`, `pChEMBL = 5.80`), and non-tumor human mammary epithelial `MCF-10A` cells (`CHEMBL614321`, `IC50 = 2500.0 nM`, `pChEMBL = 5.60`, `CHEMBL4392346`).
- **PK & Safety Interpretation**: Direct sub-micromolar to low-micromolar cytotoxicity (only `3.1x` selectivity index over non-tumor MCF-10A) and CYP1 metabolic bioactivation create unacceptable toxicity risk. Zero human PK/Cmax/fu/%F.
