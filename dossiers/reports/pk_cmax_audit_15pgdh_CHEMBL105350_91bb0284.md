<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL105350 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL105350 (`CHEMBL105350`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL105350` | **Verdict:** **`PK_LOW_EXPOSURE`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL105350` (Pref. Name: `BISDEMETHOXYCURCUMIN`, Type: Small molecule, Max Phase: `None`), PubChem CID `5315472` (`Bisdemethoxycurcumin`), InChIKey `PREBVFJICNPEKM-YDWXAUTNSA-N`
- **Canonical SMILES:** `O=C(/C=C/c1ccc(O)cc1)CC(=O)/C=C/c1ccc(O)cc1`
- **RDKit Descriptors:** MW = **308.33 g/mol** | ALogP = **3.35** | TPSA = **74.6 Å²** | HBD = **2** | HBA = **4** | RotB = **6** | Rings = **2** | Ro5 Violations = **0** | QED = **0.6337**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `beta-keto/anhydride, Michael_acceptor_1`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 9 curcuminoid studies returned (0 with posted CT.gov results); key PK/bioavailability studies include:
- `NCT01925287` (COMPLETED): Oral Bioavailability of Curcumin From Micronized Powder and Liquid Micelles in Healthy Young Women and Men
- `NCT01330810` (COMPLETED): Curcumin Pharmacokinetics
- `NCT03621865` (COMPLETED): A Comparative Pharmacokinetic Study to Evaluate the Ability of a New Formulation to Enhance Curcuminoids Bioavailability
- `NCT02645656` (UNKNOWN): Topical Application of Curcumin Orabase in Oral Submucous Fibrosis (OSMF)
- `NCT05542394` (COMPLETED): Determination of Pharmacokinetics of Different Curcuminoids Preparations: Pilot Study
- `NCT01982734` (COMPLETED): Improved Oral Bioavailability of Curcumin Incorporated Into Micelles
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels.
- **Human PK Parameters (EuropePMC):**
  - `PMID:40487425` (2025, 9 healthy males, oral 570–2280 mg ± piperine): unconjugated plasma **Cmax < 2 nM** for conventional/piperine arms; micellar NovaSOL **Cmax = 6.7–38 nM** at `Tmax = 30 min`, rapidly declining (>100-fold below *in vitro* concentrations); conjugated metabolites >10 nM (100x higher with NovaSOL).
  - `PMID:40732360` (2025, 12 healthy adults): conventional curcumin fell below UPLC-MS/MS quantification after **4 h**; water-soluble AQUATURM achieved >7-fold higher AUC0-12h.
  - **fu / %F / t1/2:** Unconjugated oral bioavailability is ultra-low due to poor aqueous solubility, high fecal recovery of unconjugated drug, and rapid intestinal/hepatic glucuronidation and sulfation; exact human `fu` and absolute `%F` for pure BDMC are unestablished (`N/A`).
  - **Safety Literature:** `PMID:42364655` (2026 USP DSAEL EC review) reports rare idiosyncratic turmeric/curcuminoid hepatotoxicity (typically 1–4 months of use).

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
Showing 10 key potency/cytotoxicity records out of 178 total ChEMBL activities.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| MT4 (Homo sapiens) | CC50 | = 13000.0 nM | — | `CHEMBL1131129` (`PMID:9767632`) | Compound concentration required to reduce the exponential growth of MT-4 cells by 50% |
| KB (Homo sapiens) | CC50 | = 8500.0 nM | — | `CHEMBL1131129` (`PMID:9767632`) | Compound concentration required to reduce the exponential growth of KB cells by 50% |
| Prostaglandin G/H synthase 2 (Homo sapiens) | IC50 | = 36370.0 nM | 4.44 | `CHEMBL1141914` (`PMID:15780608`) | Anti-oxidant activity in DPPH radicak scavenging assay; n=3-4 |
| Prostaglandin G/H synthase 2 (Ovis aries) | Inhibition | = 33.2 % | — | `CHEMBL1141914` (`PMID:15780608`) | Percent inhibition against Prostaglandin G/H synthase 2 from sheep placenta at 100 uM |
| PC-3 (Homo sapiens) | IC50 | = 27300.0 nM | 4.56 | `CHEMBL1153333` (`PMID:19249204`) | Antiproliferative activity against human PC3 cells after 72 hrs by MTT assay |
| LNCaP (Homo sapiens) | IC50 | = 19700.0 nM | 4.71 | `CHEMBL1153333` (`PMID:19249204`) | Antiproliferative activity against human LNCAP cells after 72 hrs by MTT assay |
| MCF7 (Homo sapiens) | IC50 | = 24300.0 nM | 4.61 | `CHEMBL1153333` (`PMID:19249204`) | Antiproliferative activity against human MCF7 cells after 72 hrs by MTT assay |
| MDA-MB-231 (Homo sapiens) | IC50 | = 21900.0 nM | 4.66 | `CHEMBL1153333` (`PMID:19249204`) | Antiproliferative activity against human MDA-MB-231 cells after 72 hrs by MTT assay |
| Orphan methyltransferase M.SssI (Spiroplasma monobiae) | IC50 | = 30.0 nM | 7.52 | `CHEMBL1143303` (`PMID:19112019`) | Inhibition of Spiroplasma sp. MQ-1 M.SssI |
| MCF7 (Homo sapiens) | IC50 | = 33780.0 nM | 4.47 | `CHEMBL1141754` (`PMID:16038556`) | Cytotoxicity against human MCF7 |

### 4. Verdict Rationale (`PK_LOW_EXPOSURE`)
Bisdemethoxycurcumin (`CHEMBL105350`, `CID:5315472`) appears in 9 ClinicalTrials.gov curcuminoid studies (including `NCT01925287`, `NCT01330810`, `NCT03621865`, `NCT05542394`, `NCT01982734`, `NCT06300021`; 0 posted results, 0 OpenFDA drug approvals). Human crossover PK (`PMID:40487425`, 570–2280 mg oral doses ± piperine) proved unconjugated plasma Cmax stays `<2 nM` with standard formulations and peaks transiently at `6.7–38 nM` (30 min) with micellar NovaSOL (>100-fold below in vitro concentrations), while `PMID:40732360` confirms conventional products drop below quantification after 4 h due to low solubility and rapid Phase II conjugation. Additionally, RDKit flags two Brenk alerts (`beta-keto/anhydride`, `Michael_acceptor_1`), ChEMBL documents potent off-target hits (`Orphan methyltransferase M.SssI` IC50 = 30.0 nM [`PMID:19112019`], human `AKR1B10` IC50 = 60.0 nM [`PMID:28976752`], `MAOB` Ki = 800.0 nM [`PMID:32942081`], and cellular cytotoxicity KB CC50 = 8,500 nM / MT4 CC50 = 13,000 nM [`PMID:9767632`]), and USP (`PMID:42364655`) notes rare idiosyncratic supplement hepatotoxicity.
