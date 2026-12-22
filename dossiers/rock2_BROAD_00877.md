## OpenAgingLab Tier 1 Primary Audit: Cabotegravir (`BROAD_00877`) vs. ROCK2 (`CHEMBL2973`)

### 1. Identification & Commercial Status
- **Compound**: Cabotegravir (`CHEMBL2403238`; sodium salt `CHEMBL3137330`), PubChem CID `54713659`, CAS `1051375-10-0` (and `1264720-72-0`).
- **Physicochemical Properties**: MW `405.4` g/mol, XLogP `2.1`, LogD `3.49` (ChEMBL), rotatable bonds `3`, aqueous solubility `42.0 ug/mL`, MDCK `Papp = 425.0 nm/s`, QED `0.7925`.
- **Availability**: Prescription-only FDA-approved antiretroviral (Vocabria 30 mg oral tablets; Apretude / Cabenuva long-acting IM injections). **Not** available OTC or as a dietary supplement.

### 2. Novelty & Docking Analysis Against ROCK2
- **Target**: Human Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **Literature Novelty**: PubMed target-pair query returned zero prior publications linking cabotegravir to ROCK2 (`pubmed_novelty = []`), and scaffold similarity to known ROCK2 inhibitors is very low (`max_tanimoto = 0.1923`).
- **In Silico Binding**: Consensus docking score of **`-10.032 kcal/mol`** (`conf1`: `-10.083`, `conf2`: `-9.982`; `15` total contacts, `5` polar), corresponding thermodynamically (at 298.15 K) to a theoretical `Kd ~ 44.3 nM` (subject to docking-score overestimation). Contacted `O75116` residues span the ATP-binding pocket: P-loop (`ILE98`, `ARG100`, `GLY101`, `ALA102`), catalytic/hinge region (`ALA119`, `GLU140`, `GLU170`), catalytic loop (`ASP218`), and DFG motif (`ALA231`, `ASP232`). MD validation is not yet performed (`md_verdict: null`).

### 3. ChEMBL Pharmacology & Off-Target Risk
- **Primary Mechanism**: Selective second-generation HIV-1 integrase strand transfer inhibitor (`CHEMBL3471`: strand-transfer `IC50 = 3.0 nM`, `0.22–0.34 nM`; cellular HIV-1 `CHEMBL378` `IC50 = 0.2–1.3 nM`; `PMID:23845180`).
- **Kinase Off-Target Data**: ChEMBL (`CHEMBL2403238`, 58 activity entries) contains **no experimental `IC50`/`Ki` data against `ROCK2` (`CHEMBL2973`) or human host kinases**. Because cabotegravir's carbamoyl pyridone pharmacophore is designed to chelate two Mg2+ ions in the viral integrase catalytic triad rather than form canonical kinase hinge hydrogen bonds, the strong docking score may reflect metal/polar-cleft opportunism rather than genuine kinase inhibition.

### 4. Human Oral PK & Unbound Cmax vs. Predicted Affinity
- **Oral Exposure**: Preclinical oral bioavailability (`%F`) is low (`6.2%` in cynomolgus monkey, `8.0%` in dog; `PMID:23845180`), though absolute human `%F` is not established. In humans, standard oral dosing (`30 mg` PO once daily, Vocabria) reaches steady-state geometric mean total `Cmax = 8.0 mcg/mL` (`19.73 uM`; 5th–95th percentile `5.3–11.9 mcg/mL`, `Tmax ~ 3 h`).
- **Protein Binding Bottleneck**: Cabotegravir exhibits extreme human plasma protein binding (`>99.8%`, `fu < 0.002`; ChEMBL plasma `Fu = <0.001–0.007`). Consequently, unbound human plasma `Cu,max` at `30 mg` QD is only **`~19.7–39.5 nM`** (`19.73 nM` at `fu = 0.001`; `39.47 nM` at `fu = 0.002`). Even if the optimistic `44.3 nM` docking estimate held true biochemically, free `Cu,max / Kd` is `< 0.9`, leaving **zero PK/PD margin** if true ROCK2 `IC50` exceeds `~40 nM`.

### 5. Clinical Safety & Regimen Classification
- **Safety Profile**: Generally well tolerated in chronic HIV treatment/PrEP trials (`PMID:28546090`, `PMID:43173512`, `PMID:43128278`; `NCT00920296`, `NCT01593046`, `NCT05660980`). Thorough QT evaluation up to 3x supratherapeutic exposure showed no QTc prolongation (`PMID:27162089`). Two-year carcinogenicity studies in mice (~7–8x RHD AUC) and rats (~26x RHD AUC) and standard genotoxicity assays were negative.
- **Regulatory Warnings & Repurposing Constraints**:
  - **FDA Boxed Warning (Apretude PrEP)**: Risk of selecting drug-resistant HIV-1 variants if used in undiagnosed acute/primary HIV-1 infection (requires documented HIV-negative testing prior to dosing).
  - **Hepatotoxicity**: FDA labels warn of reported hepatotoxicity (discontinue if suspected; hepatic impairment PK assessed in `PMID:30811880`).
  - **Antiretroviral Stewardship**: Chronic off-label use of a frontline HIV INSTI solely for unverified ROCK2 modulation is clinically inappropriate without strong target-engagement proof.
- **Regimen Fit**: **`CHRONIC_DAILY_CANDIDATE`** *(strictly conditional)* — cabotegravir supports chronic daily oral (`30 mg` QD) or long-acting IM maintenance without hERG/QT or carcinogenic liabilities, but **advancement requires biochemical `ROCK2` (`O75116`) kinase `IC50` confirmation (`< 20–40 nM`) and HIV-negative screening/hepatic monitoring**.

### 6. Next Gate
Run a biochemical `ROCK2` (`UniProt:O75116`) enzymatic `IC50` assay (10 nM–10 uM) plus MD stability validation before any cellular aging/fibrosis follow-up.