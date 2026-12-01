### Executive Verdict: REJECTED_CLINICAL_SAFETY

**MMV-390048** (`BROAD_02858` / `CHEMBL2041980` / `MMV-048`) is a Phase 2 clinical antimalarial **PfPI4K inhibitor** (**IC50 = 1.0-3.4 nM**, whole-cell *P. falciparum* IC50 = 9-36 nM) with **zero experimental data on 15-PGDH (`CHEMBL1293255`)**. Crucially, it inhibits multiple **human kinases in the sub-micromolar range** (**MINK1 IC50 = 740 nM**, **MAP4K4 IC50 = 810 nM**, **PI4KB IC50 = 1000 nM**; `CHEMBL5523726`), shows **hERG (`KCNH2`) inhibition at 4700 nM** (`CHEMBL2040800`), and carries a documented **rat diaphragmatic hernia teratogenicity liability** linked to mammalian kinase inhibition (**PMID `35416431`**), disqualifying it from systemic regenerative repurposing.

### 1. Compound Identity & Physicochemical Profile
- **Identifiers:** MMV-390048 / MMV-048 (`BROAD_02858`, `CHEMBL2041980`, Max Phase 2 for malaria: `NCT02230579`, `NCT02880241`, `NCT02281344`, `NCT03195387`; 100% SMILES match)
- **SMILES:** `CS(=O)(=O)c1ccc(-c2cnc(N)c(-c3ccc(C(F)(F)F)nc3)c2)cc1`
- **Properties (ChEMBL):** `C18H14F3N3O2S`, MW `393.39 Da`, ALogP `3.82`, TPSA `85.94 A^2`, HBD `1`, HBA `5`, RotB `3`, Ro5 violations `0`, QED `0.73`.
- **Scaffold:** 2-aminopyridine kinase hinge-binding core with 4-(methylsulfonyl)phenyl and 6-(trifluoromethyl)pyridin-3-yl substituents.

### 2. Verified Bioactivity & Safety Liabilities (ChEMBL & PubMed)
- **Primary Target (*P. falciparum* PI4K / blood-stage):** Enzymatic IC50 = **1.0-3.4 nM** (`CHEMBL5523726`, `CHEMBL6134929`, `CHEMBL4118268`); cellular *P. falciparum* (`CHEMBL364`) IC50 = **9.01-36.0 nM**; *P. cynomolgi* (`CHEMBL613883`) EC50 = **61-64 nM**.
- **Human Off-Target Kinases (`CHEMBL5523726`):**
  - **MINK1 (`CHEMBL5518`):** **IC50 = 740 nM** (`pChEMBL = 6.13`)
  - **MAP4K4 (`CHEMBL6166`):** **IC50 = 810 nM** (`pChEMBL = 6.09`)
  - **PI4KB (`CHEMBL3268`):** **IC50 = 1000 nM** (`pChEMBL = 6.00`)
  - **PIK3CA (`CHEMBL4005`):** **IC50 = 7800 nM** (`pChEMBL = 5.11`)
- **Cardiac Ion Channel (`KCNH2` / hERG, `CHEMBL240`):** **IC50 = 4700 nM** (`pChEMBL = 5.33`, `CHEMBL2040800`); `>10,000-11,000 nM` in later patch/binding assays (`CHEMBL4376815`, `CHEMBL5104092`); Nav1.5 (`CHEMBL1980`) and Cav1.2 (`CHEMBL1940`) `>10,000 nM`.
- **Teratogenicity / Toxicology Literature:** **PMID `35416431`** (*Birth Defects Res*, 2022) documents **rat diaphragmatic hernias** induced by MMV390048 linked to off-target mammalian kinase inhibition (see also **PMID `37385921`**, *Trends Parasitol* 2023; clinical PK/tolerability **PMID `36509063`**).
- **15-PGDH (`CHEMBL1293255`):** No ChEMBL or PubMed activity records.

### 3. 15-PGDH Docking & MD Assessment
- **Docking:** Consensus `-9.951 kcal/mol` (conf1 `-9.678`, conf2 `-10.223`), `max_tanimoto = 0.1714`, 12 contacts (5 polar: `ALA146_A`, `ASN95_A`, `GLN147_A`, `GLN148_A`, `ILE190_A`, `LEU139_A`, `MET213_A`, `NAD301_A`, `PHE185_A`, `PRO144_A`).
- **MD:** `STABLE_BINDER`, `RMSD = 1.277 A`, `E_int = -29.31 kcal/mol`.
- **Protocol Bias Note:** Like other ATP-competitive kinase inhibitors in this queue, the 2-aminopyridine hinge motif binds near `NAD301_A` in the 15-PGDH Rossmann fold without experimentally confirmed enzyme inhibition.

### 4. Recommendation
Reject **MMV-390048** (`CHEMBL2041980`) due to sub-micromolar human kinase off-targets (**MINK1 740 nM**, **MAP4K4 810 nM**, **PI4KB 1000 nM**), moderate **hERG inhibition (4.7 uM)**, and **mammalian teratogenicity (rat diaphragmatic hernias, PMID 35416431)**, making it unsafe for chronic anti-aging / regenerative deployment.