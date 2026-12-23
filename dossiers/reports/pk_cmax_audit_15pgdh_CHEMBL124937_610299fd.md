<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL124937 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL124937 (CHEMBL124937)

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL124937` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 309881 (InChIKey `KADGSGKDRXSVOE-UHFFFAOYSA-N`, formula `C14H11N3O2`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 253.26 Da | **ALogP:** 1.96 | **TPSA:** 77.75 A2
- **HBD:** 3 | **HBA:** 3 | **RotB:** 2 | **Ro5 violations:** 0 | **QED:** 0.6529
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (15 records)
- `CHEMBL4320` (DNA topoisomerase 3): Ki = 6800.0 nM, pChEMBL=5.17 [CHEMBL1121521, PMID:6767030] — Inhibition against Bacillus subtilis DNA topoisomerase III (wild type)
- `CHEMBL612545` (Unchecked): Activity (no numeric value) [CHEMBL1156978, PMID:20232802] — Inhibition of human GST-SOD1 A4V mutant aggregation expressed in Escherichia coli Rosetta assessed as dimeric enzyme level at 75 uM aftre...
- `CHEMBL2354` (Superoxide dismutase [Cu-Zn]): Activity (no numeric value) [CHEMBL1156978, PMID:20232802] — Binding affinity to human GST-SOD1 expressed in Escherichia coli Rosetta at 100 uM in presence of human plasma by reverse phase HPLC anal...
- `CHEMBL366` (Candida albicans): MIC > 20000.0 nM [CHEMBL4513161, PMID:none] — Antifungal activity against Candida albicans ATCC 90028 (CO-ADD:FG_001); MIC in YNB media using NBS plates, by OD630
- `CHEMBL365` (Cryptococcus neoformans): MIC > 20000.0 nM [CHEMBL4513161, PMID:none] — Antifungal activity against Cryptococcus neoformans H99 ATCC 208821 (CO-ADD:FG_002); MIC in YNB media using NBS plates, by Resazurin OD(6...
- `CHEMBL354` (Escherichia coli): MIC > 20000.0 nM [CHEMBL4513161, PMID:none] — Antibacterial activity against Escherichia coli ATCC 25922 (CO-ADD:GN_001); MIC in CAMBH media using NBS plates, by OD(600)
- `CHEMBL350` (Klebsiella pneumoniae): MIC > 20000.0 nM [CHEMBL4513161, PMID:none] — Antibacterial activity against Klebsiella pneumoniae MDR ATCC 70063 (CO-ADD:GN_003); MIC in CAMBH media using NBS plates, by OD(600)
- `CHEMBL348` (Pseudomonas aeruginosa): MIC > 20000.0 nM [CHEMBL4513161, PMID:none] — Antibacterial activity against Pseudomonas aeruginosa ATCC 27853 (CO-ADD:GN_042); MIC in CAMBH media using NBS plates, by OD(600)
- `CHEMBL614425` (Acinetobacter baumannii): MIC > 20000.0 nM [CHEMBL4513161, PMID:none] — Antibacterial activity against Acinetobacter baumannii ATCC 19606 (CO-ADD:GN_034); MIC in CAMBH media using NBS plates, by OD600
- `CHEMBL348` (Pseudomonas aeruginosa): MIC > 20000.0 nM [CHEMBL4513161, PMID:none] — Antibacterial activity against Pseudomonas aeruginosa PAO397 [PAO1 d(mexAB-oprM) d(mexCD-oprJ) d(mexEF-oprN) d(mexJKL) d(mexXY) d(opmH)] ...
- `CHEMBL352` (Staphylococcus aureus): MIC > 20000.0 nM [CHEMBL4513161, PMID:none] — Antibacterial activity against Staphylococcus aureus MRSA ATCC 43300 (CO-ADD:GP_020); MIC in CAMBH media, using NBS plates, by OD(600)
- `CHEMBL4296518` (Erythrocyte): HC10 > 20.0 uM [CHEMBL4513161, PMID:none] — Haemolysis of human Red Blood Cells (CO-ADD:HA_150); HC10, by OD(450)
- `CHEMBL614818` (HEK293): CC50 > 20000.0 nM [CHEMBL4513161, PMID:none] — Cytotoxicity against HEK293 cells (CO-ADD:MA_007); CC50 by cell viability assay in DMEM (10% FBS) media using TC plates, by Resazurin F(5...
- `CHEMBL612545` (Unchecked): Inhibition > 60.0 % [CHEMBL6092126, PMID:39154713] — Inhibition of Rickettsia prowazekii methionine aminopeptidase 1 using methionine-aminomethylcoumarin as substrate at 10 uM preincubated f...
- `CHEMBL612545` (Unchecked): IC50 = 1800.0 nM, pChEMBL=5.75 [CHEMBL6092126, PMID:39154713] — Inhibition of Rickettsia prowazekii methionine aminopeptidase 1 using methionine-aminomethylcoumarin as substrate preincubated for 1 hrs ...

## 4. PK Reachability & Safety Assessment
Preclinical catalog 6-(naphthalen-2-ylamino)uracil (NSC-212338) with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL holds 15 records across 4 documents: weak Bacillus subtilis DNA pol III inhibition (CHEMBL4320 Ki = 6800.0 nM, PMID:6767030), Rickettsia prowazekii MetAp1 IC50 = 1800.0 nM (PMID:39154713), SOD1 chaperone screening (PMID:20232802), and CO-ADD Pandemic Response Box (CHEMBL4513161) showing no antimicrobial activity (MIC > 20000.0 nM), no human RBC hemolysis (HC10 > 20.0 uM), and no HEK293 cytotoxicity (CC50 > 20000.0 nM). RDKit shows 0 PAINS/BRENK and Ro5=0, leaving PK/exposure unmeasured.
