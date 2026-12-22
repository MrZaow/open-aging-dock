<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4436056 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nlrp3_CHEMBL4436056 (CHEMBL4436056)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nlrp3` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 155511578; EuropePMC query ("CHEMBL4436056") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** No clinical development or human exposure data exist; systemic free Cmax in humans is uncharacterized (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=430.51 Da, ALogP=3.62, TPSA=107.08 A^2, HBD=2, HBA=4, RotB=5, Ro5_violations=0, QED=0.6446, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C25H26N4O3` | `POCTUQSAEGYQQP-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 1 (Ketone [MLSMR]) (benign cyclohexanone carbonyl flagged only by MLSMR Ketone; RDKit PAINS=0, Brenk=0).
- **ADME implications:** Ro5-compliant (`0` violations) with moderate lipophilicity (`ALogP=3.62`), though elevated `TPSA=107.08 A^2` and 2 HBDs may restrict passive BBB penetration and require solubility/permeability profiling.

#### 3. Verified ChEMBL Bioactivities & Literature
- Unchecked (CHEMBL612545, N/A): Inhibition N/R (%) [assay CHEMBL4321567; doc CHEMBL4316641, PMID:30996769] — Inhibition of reverse transcriptase in HIV1 NL4.3 infected in human HeLaP4 cells assessed as reduction in late reverse transcription by time of addition assay
- Unchecked (CHEMBL612545, N/A): Inhibition N/R (%) [assay CHEMBL4321566; doc CHEMBL4316641, PMID:30996769] — Inhibition of reverse transcriptase in HIV1 NL4.3 infected in human HeLaP4 cells assessed as reduction in integrated provirus formation at 50 fold antiviral EC50 incubated up to 60 mins by quantitative PCR analysis
- Unchecked (CHEMBL612545, N/A): Inhibition N/R (%) [assay CHEMBL4321565; doc CHEMBL4316641, PMID:30996769] — Inhibition of reverse transcriptase in HIV1 NL4.3 infected in human HeLaP4 cells assessed as reduction in formation of 2-LTRs at 50 fold antiviral EC50 incubated up to 60 mins by quantitative PCR analysis
- Unchecked (CHEMBL612545, N/A): Inhibition N/R (%) [assay CHEMBL4321564; doc CHEMBL4316641, PMID:30996769] — Inhibition of reverse transcriptase in HIV1 NL4.3 infected in human HeLaP4 cells assessed as reduction in formation of reverse transcribed DNA at 50 fold antiviral EC50 incubated up to 60 mins by quantitative PCR analysis
- Human immunodeficiency virus type 1 integrase (CHEMBL3471, Human immunodeficiency virus 1): Inhibition N/R (%) [assay CHEMBL4321563; doc CHEMBL4316641, PMID:30996769] — Inhibition of integrase in HIV1 NL4.3 infected in human HeLaP4 cells assessed as increase in increase in 2-LTR circles at 50 fold antiviral EC50 incubated up to 60 mins by quantitative PCR analysis
- Human immunodeficiency virus type 1 integrase (CHEMBL3471, Human immunodeficiency virus 1): Inhibition N/R (%) [assay CHEMBL4321562; doc CHEMBL4316641, PMID:30996769] — Inhibition of HIV integrase strand transfer activity
- Unchecked (CHEMBL612545, N/A): Ratio CC50/EC50 = 68.0 [assay CHEMBL4321561; doc CHEMBL4316641, PMID:30996769] — Selectivity index, ratio of CC50 for cytotoxicity against human MT4 cells assessed as reduction in cell viability by MTT assay to EC50 for antiviral activity against HIV infected in human MT4 cells assessed as inhibition of virus-induced cytopathogenicity by MTT assay
- MT4 (CHEMBL388, Homo sapiens): CC50 = 118700.0 nM [assay CHEMBL4321560; doc CHEMBL4316641, PMID:30996769] — Cytotoxicity against human MT4 cells assessed as reduction in cell viability by MTT assay
- Human immunodeficiency virus (CHEMBL613758, Human immunodeficiency virus): EC50 = 2770.0 nM [assay CHEMBL4321559; doc CHEMBL4316641, PMID:30996769] — Antiviral activity against HIV infected in human MT4 cells assessed as inhibition of virus-induced cytopathogenicity by MTT assay
- Source paper `CHEMBL4316641` (`PMID:30996769`, *ACS Med Chem Lett* 2019) reports anti-HIV activity (EC50 = 2.77 uM) with low cytotoxicity against human MT4 cells (CC50 = 118.7 uM, SI = 68). No hERG or potent mammalian toxicity alert is present.