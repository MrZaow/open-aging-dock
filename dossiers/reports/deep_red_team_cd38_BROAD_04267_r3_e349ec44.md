<!-- task_key=deep_red_team:cd38_BROAD_04267:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `TC-O-9311` (`cd38_BROAD_04267`) vs CD38 (`CHEMBL4660`)

**Verdict: `DOWNGRADE_RISK`** *(Non-blocking FTO for CD38/aging MoU pending full-claims counsel review; major pharmacology, assay-interference, structural-alert, and translational-evidence downgrades.)*

> **Methodology & Verification Note:** Web search quota was unavailable; all findings below were verified directly via live public REST/JSON APIs (**ChEMBL**, **PubChem PUG REST/PUG View/SphinxQL**, **EuropePMC**, **ClinicalTrials.gov v2**, **UniProt**, **RCSB PDB**). Full patent claims could not be scraped because Google Patents returned HTTP 503, EPO OPS blocked anonymous access (HTTP 403), and WIPO PATENTSCOPE served an image CAPTCHA (aborted without bypass).

---

## 1. Identity, Physicochemistry & Literature Novelty Correction

| Field | Verified Value (Source) |
| :--- | :--- |
| **Candidate / Vendor Aliases** | `TC-O-9311` (`TC-O 9311`, **`TC-09311`** [zero variant used in `PMID:29599718`], `HY-101777`, `CS-0021885`, `ZINC2761895`, `EUB0000870`, `BDBM50131899`, Nikkaji `J3.319.340H`) |
| **Registry IDs** | **`CHEMBL3633893`** · **`PubChem CID 3376937`** · **`CAS 444932-31-4`** · InChIKey `KPTMSQHTGZMEFU-UHFFFAOYSA-N` |
| **IUPAC / Chemotype** | `1-[(3,5-dimethoxybenzoyl)amino]-3-naphthalen-1-ylurea` (`2-(3,5-dimethoxybenzoyl)-N-(naphthalen-1-yl)hydrazinecarboxamide`) — *1-acyl-4-(1-naphthyl)semicarbazide* |
| **Formula / Descriptors** | `C20H19N3O4` · MW `365.39 g/mol` · ALogP `3.32` (`XLogP 3.3`) · TPSA `88.69 Å²` · HBD `3` · HBA `4` · RTB `4` · HA `27` · ArRings `3` · Ro5 viol. `0` · QED `0.62` (`0.619`) · NP-likeness `-1.43` · Ro3 `N` |
| **CD38 In Silico Data** | Consensus `-10.491 kcal/mol` · MD `STABLE_BINDER` (RMSD `1.405 Å`, `ΔE_int = -35.37 kcal/mol`) · `max_tanimoto = 0.2239` |
| **CD38 Active-Site Check** | Contacts (`ASP155, GLU146, LYS129, LYS190, SER186, SER224, THR221, TRP125, TRP189` + non-protein `NA7402_A` — verify whether grid `Na+`/artifact) verified in UniProt **`P28907`**; note canonical catalytic residue **`GLU226`** is absent from the contact list |
| **Literature Count Audit** | Pre-fetch reported `0` PubMed hits. EuropePMC + PubChem SphinxQL verify **5 MEDLINE papers** mentioning the compound (`PMID:26396690`, `29599718`, `30774960`, `30971885`, `40170147`), plus `PMID:27916541` by IUPAC name; **0 papers** link `TC-O-9311` to `CD38` (`CHEMBL4660`) |
| **Clinical Trials** | **`0`** trials for `TC-O-9311` or `GPR139` exact term (ClinicalTrials.gov v2); max phase: **Preclinical** (vendor tool compound) |

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

`PubChem` links **7 patent documents** to `CID 3376937` (vs **527** patents linked to benchmark CD38 inhibitor `78c`, `CID 118736856`). Critically, **0 patents** co-link `CID 3376937` with **`CD38`** (Entrez `952`). All 7 documents were resolved via PubChem PUG View/SphinxQL:

| Patent Document | Priority / Filing / Pub–Grant | Assignee / Inventor | Title & Scope (Gene Links) | FTO Assessment for CD38 / Aging |
| :--- | :--- | :--- | :--- | :--- |
| **`WO-2020081538-A1`** *(Family 1; also `CA-3121108-A1`)* | `2018-10-16` / `2019-10-15` / `2020-04-23` | Scripps Research Inst. (Martemyanov, Grill) | *Methods related to opioid therapeutics* — modulating opioid analgesia/withdrawal via a **GPR139 antagonist** (`GPR139` `124274`; 0 `CD38`) | **Non-blocking (low)** — MoU claims target opioid/GPR139 antagonism; `TC-O-9311` is a GPR139 *agonist* tool |
| **`US-20210338680-A1`** *(Family 1)* | `2018-10-16` (US PGPub) | Martemyanov, Grill family | *Methods related to opioid therapeutics* (45 CIDs; `GPR139` `124274`; 0 `CD38`) | **Non-blocking (low)** — same family |
| **`US-12042496-B2`** *(Family 1, granted)* | `2018-10-16` / `2019-10-15` / **`2024-07-23`** | Univ. of Florida / UFRF (Martemyanov, Grill) | *Methods related to opioid therapeutics* — CPC `A61K31/397`, IPC `A61P25/36` (37 CIDs; `GPR139` `124274`; 0 `CD38`) | **Monitor claims** — granted active US patent; verify no broad composition/screening claim captures `TC-O-9311` |
| **`US-20240342180-A1`** *(Family 1)* | `2018-10-16` (US cont. PGPub) | Martemyanov, Grill family | *Methods related to opioid therapeutics* (27 CIDs; `GPR139` `124274`; 0 `CD38`) | **Monitor** — continuation application |
| **`US-12303511-B2`** *(Family 1, granted)* | `2018-10-16` / `2024-06-12` / **`2025-05-20`** | Univ. of Florida (Martemyanov, Grill) | *Methods related to opioid therapeutics* (27 CIDs; `GPR139` `124274`; 0 `CD38`) | **Monitor claims** — recently granted continuation |
| **`US-20230414628-A1`** | `2022-06-24` / `2023-06-22` / `2023-12-28` | Ramesh Sanath Kumar | *Methods for treating diseases mediated by GPX4* (84 CIDs; `GPR139` `124274`; 0 `CD38`) | **Low / incidental** — broad library/combination mention; review dependent claims |
| **`WO-2024259358-A2`** *(also `A3`, `2025-05-08`)* | `2023-06-16` / `2024-06-14` / `2024-12-19` | Fred Hutchinson Cancer Center (Bullman et al.) | *Modulation of Fusobacterium nucleatum subsp. animalis clade 2 microbes* (96 CIDs; 0 `CD38`, 0 `GPR139`) | **Incidental** — microbiome/oncology screening co-occurrence |

- **Broader IP landscape:** PubChem SphinxQL indexes **137 patents** mentioning `GPR139` (notably 4-oxo-3,4-dihydro-1,2,3-benzotriazine series, priority `2014-11-20`, e.g. `DK-3221298-T3`). Zero patents returned for `"TC-O-9311"` or `"444932-31-4"` text search in PubChem. **No composition-of-matter barrier is evident** for this legacy vendor compound (`CAS 444932-31-4`), and **`CD38`/aging repositioning appears white-space**; however, **formal FTO requires counsel inspection of full claims + Markush acylsemicarbazide searches**. Composition-of-matter IP strength for a *new* asset will instead require **novel scaffold redesign** (see `CHEMBL1730500` below).

---

## 3. Complete ChEMBL (`1,044` Rows) & PubChem (`64` Assays) Profiling — Missed Hits & Selectivity

Contrary to the sparse prior summary, `CHEMBL3633893` (`EUB0000870`) has **1,044 ChEMBL activity rows across 10 documents** and **64 PubChem BioAssays**:

- **Confirmed Primary Off-Target — `GPR139` (`CHEMBL3632455`):** `EC50 = 43.0 nM` (`pChEMBL = 7.37`), **`Emax = 125.0%`** vs L-Trp (`CHEMBL3632607`, `PMID:26396690`, `AID:1255328`/`1255329`; benchmark glycine benzamide **7c**, `CHEMBL3633720`, gives `EC50 = 16.0 nM`, `Emax = 138%`). Independently reproduced as an active GPR139 agonist in `[35S]GTPγS`, Ca²⁺ mobilization, and `[3H]JNJ-63533054` displacement (`PMID:29599718`, `PMID:30774960`, `PMID:30971885`).
- **NEW — Secondary Dose-Response Hit — `FFAR4` / `GPR120` (`CHEMBL5339`):** **`EC50 = 3,000.42 nM` (`pChEMBL = 5.52`)** in EUbOPEN PRESTO-Tango **antagonist mode** (`CHEMBL5442687`, `AID:2039495`). `APLNR` (`CHEMBL1628481`) followed up at `IC50 > 10,000 nM` (`AID:2039492`).
- **NEW — Widespread PRESTO-Tango Interference / Promiscuity Pattern (`CHEMBL5209801`):** Across 49 `%Inhib (Mean)` entries (0.4–10 µM), **10 unrelated GPCRs** (Class A, B, and Adhesion) displayed **strongly negative `%Inhib`**: `FFAR4` **-228.19%** / **-161.5%** (10 µM), **-140.64%** (2 µM), **-107.33%** (0.4 µM); `APLNR` **-106.97%** / **-73.43%** (10 µM); `ADGRF1` **-97.97%** (`%Max 23.22%`); `GLP1R` **-86.44%** / **-63.31%**; `GPR119` **-76.68%** (0.4 µM); `CX3CR1` **-75.14%**; `AGTR1` **-61.43%**; `ADRB2` **-51.79%** (0.4 µM); `C5AR1` **-46.37%** (0.4 µM); `FPR2` **-45.64%**; plus **`S1PR1` `%Max = 46.06%`** (10 µM). Because PRESTO-Tango (`PMID:25895059`) uses a **tTA-dependent luciferase reporter**, this uniform signal strongly indicates **either luciferase/reporter stabilization artifact or broad GPCR allostery**. If `FFAR4` antagonism is real, it is **mechanistically counterproductive for healthy aging**, as `FFAR4` drives anti-inflammatory macrophage and insulin-sensitizing omega-3 signaling (`PMID:20813258`).
- **Benign Cytotoxicity / Enzyme Panel Subset:** EUbOPEN Multiplex (`CHEMBL5303300`, 912 rows across 48 conditions) shows mean Healthy Nuclei `76.81%` vs DMSO `74.96%`, Membrane Permeable `2.42%` vs `2.79%`, Mitochondrial phenotype `3.71%` vs `3.54%`, with slight mean cell-count dip (`441.94` vs `528.17`; worst: U2OS `CHEMBL4689853` ratio `0.53` [49/92 cells], HEK293T `CHEMBL4689846` ratio `0.83` [2,017/2,439]). Inactive/weak against SARS-CoV-2 Caco-2 (`11.84%` @ 10 µM, `CHEMBL4303101`), Vero-E6 (`0.32%`, `CHEMBL4495565`), 3CL-Pro (`17.36%` @ 20 µM, `CHEMBL4495564`), HDAC6 (`9.39%` / `-0.28%`, `CHEMBL4808148`), and 10 DNA glycosylases (`-8.62%` to `+11.61%`, `CHEMBL5665443`).
- **Critical Data Gaps (Zero Experimental Records):** **0 `CD38` (`CHEMBL4660`)**, **0 `BST1`**, **0 `hERG`/`KCNH2`**, **0 `CYP`**, **0 `Ames`**, **0 `DILI`/`BSEP`**, **0 `solubility`/`LogD`/`microsomal stability`/`PPB`/`PK`** assays exist in ChEMBL or PubChem.

### Close-Analog SAR (`≥ 0.70` Tanimoto in ChEMBL)

| Compound (`CID`) | Tanimoto | Structure Key Diff | MW / ALogP / TPSA / QED | Alerts | Patents | Bioactivity Profile |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL3633893`** (`3376937`) | `100%` | 1-acyl-4-(1-naphthyl)**semicarbazide** | `365.4 / 3.32 / 88.7 / 0.62` | **5** | 7 (0 CD38) | `GPR139 EC50 = 43 nM` (`Emax 125%`); `FFAR4 EC50 = 3.0 µM` |
| **`CHEMBL1730500`** (`770377`) | **`78.6%`** | Simple **benzamide** (no `–NH–C(=O)–NH–`) | `307.4 / 4.11 / 47.6 / 0.79` | **`0`** | **`0`** | 4 **inconclusive** qHTS rows (`CHEMBL1201862`: uPA `4.0 µM`, TDP-43 `8.9 µM`, ATAD5 `23.1 µM`, TDP1 `23.1 µM`); **no GPR139 or CD38 data** |

*(Next closest ChEMBL neighbors are `0.50–0.67`, e.g., `CHEMBL1333536` `67.3%`, `CHEMBL1412356` `65.2%`, `CHEMBL1311062` `63.3%`.)* Deleting the acylsemicarbazide linker eliminates all 5 structural alerts and raises QED from `0.62` to `0.79`, making **`CHEMBL1730500`** the priority clean chemical-series comparator (monitor higher `ALogP = 4.11`).

---

## 4. Structural Alerts, Reactive Metabolites & Translational Safety

Although `PAINS = 0`, ChEMBL's `compound_structural_alert` flags **5 non-PAINS toxicophore alerts** (0 `drug_warnings` because unapproved):

1. **Glaxo `R17 acylhydrazide` (`alert_id 17`, priority 8)** — `[N;R0][N;R0]C(=O)`
2. **Dundee `Oxygen-nitrogen single bond` (`alert_id 127`, priority 4)** — `[OR0,NR0][OR0,NR0]` *(acyclic `N–N` bond)*
3. **MLSMR `Hetero_hetero` (`alert_id 1064`, priority 3)**
4. **MLSMR `hydrazine` (`alert_id 1067`, priority 3)**
5. **MLSMR `acyl hydrazine` (`alert_id 1068`, priority 3)**

- **Reactive Metabolite & Genotoxicity Risk:** Hydrolytic or amidase/CYP cleavage of the **1-acyl-4-(1-naphthyl)semicarbazide** linker can yield **(a) acylhydrazide/hydrazine species** (associated with DILI, oxidative stress, and mutagenicity alerts; cf. `PMID:42898726`) and **(b) 1-naphthylamine (`α-naphthylamine`) / 1-naphthyl isocyanate**, an aromatic amine class bioactivated via N-hydroxylation to DNA-reactive **arylnitrenium ions** (`PMID:21688801`, `PMID:38765463`). Under **ICH M7**, bacterial mutagenicity (Ames ± S9) and metabolite ID are mandatory before repeated dosing.
- **Physiological `GPR139` On-Target Safety (Chronic Aging Use):** `GPR139` is a CNS/pituitary `G_q`-coupled **anti-opioid receptor** (`PMID:31416932`, *Science* 2019) co-expressed with **DRD2** in mesolimbic, nigrostriatal, and tuberoinfundibular pathways (`PMID:30971885`) and interacting with **MC3R/MC4R/MC5R** (`PMID:29599718`). Chronic agonism in older adults risks **attenuated endogenous/exogenous analgesia, neuroendocrine (prolactin/HPA) shifts, and dopaminergic/affective effects**. Benchmark clinical GPR139 agonist **`TAK-041` / `NBI-1065846`** (`CHEMBL4779773`, `EC50 = 22 nM`, `Ki = 119 nM`, human `t1/2 = 170–302 h`, `PMID:35277995`) was broadly tolerated in Phase 1 (`NCT02748694`, `n=114`) with headache/fatigue/somnolence/chest pain in Phase 2 (`NCT03319953`, `n=23`) and **1 SAE (suicide attempt)** in Phase 2 MDD/anhedonia (`NCT05165394`, `n=93`; arm not parsed).

---

## 5. Free-Concentration (`Cmax,u`) Selectivity Math & Chronic vs Pulse Feasibility

Because **`TC-O-9311` has no measured `CD38 IC50/Ki`, no `f_u,p`, and no PK**, translational viability must be bounded by reverse pharmacology against **`GPR139 EC50 = 43 nM`** (MW `365.39 g/mol`). Using typical unbound plasma fraction `f_u,p = 0.01–0.05` for a neutral lipophilic (`ALogP 3.32`) diaryl acylsemicarbazide:

$$\text{Target Coverage Ratio} = \frac{C_{\max,u}}{\mathrm{IC}_{50,\mathrm{CD38}}} \ge 3\times \;(75\%\text{ reversible occupancy}); \quad \text{GPR139 Activation Limit} = \frac{C_{\max,u}}{43\text{ nM}} \le 0.1\times \;(<10\%\text{ activation})$$

| Hypothetical `CD38 IC50` | Required `Cmax,u` (`3× IC50`) | `Cmax,u / GPR139 EC50 (43 nM)` | `Cmax,u / FFAR4 EC50 (3,000 nM)` | Est. `Cmax,tot` @ `f_u,p = 0.05` | Est. `Cmax,tot` @ `f_u,p = 0.01` | `LE` / `LLE` (`ALogP 3.32`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.43 nM`** *(selectivity threshold)* | `4.3 nM` | **`0.10×`** *(safe cap)* | `0.001×` | `0.086 µM` (`31 ng/mL`) | `0.43 µM` (`157 ng/mL`) | `0.45 / 5.52` |
| **`10 nM`** | `30 nM` | **`0.70×`** *(~41% GPR139)* | `0.01×` | `0.60 µM` (`219 ng/mL`) | `3.00 µM` (`1,096 ng/mL`) | `0.41 / 4.68` |
| **`50 nM`** | `150 nM` | **`3.5×`** *(~78% GPR139)* | `0.05×` | `3.00 µM` (`1,096 ng/mL`) | `15.0 µM` (`5,481 ng/mL`) | `0.37 / 3.98` |
| **`100 nM`** | `300 nM` | **`7.0×`** *(~88% GPR139)* | `0.10×` | `6.00 µM` (`2,192 ng/mL`) | `30.0 µM` (`10,962 ng/mL`) | `0.36 / 3.68` |
| **`500 nM`** | `1,500 nM` | **`34.9×`** *(full sat.)* | `0.50×` | `30.0 µM` (`10,962 ng/mL`) | `150 µM` (`54,808 ng/mL`) | `0.32 / 2.98` |
| **`1,000 nM`** | `3,000 nM` | **`69.8×`** *(full sat.)* | **`1.00×`** *(50% FFAR4!)* | `60.0 µM` (`21,923 ng/mL`) | `300 µM` (`109,617 ng/mL`) | `0.30 / 2.68` |

- **Benchmark comparison (`78c`, `CHEMBL3426034`, `PMID:25828863`, `PMID:29719225`):** Human CD38 `IC50 = 7.3 nM` / `Ki = 0.3 nM`, mouse `IC50 = 1.9 nM`, solubility `≥ 364 µM`, MDCK `162 nm/s`, mouse IV `CL = 21 mL/min/kg`, `Vdss = 1.3 L/kg`, `T1/2 = 5.3 h` (IV) / `3.5 h` (PO, 30 mg/kg), `F = 87%`, `Cmax = 26,116 nM` PO (elevates NAD⁺ >5× liver, >1.2× muscle).
- **Docking optimism warning:** `-10.491 kcal/mol` implies `Kd,app ≈ 20.4 nM` (`LE = 0.389 kcal/mol/HA`), yet rigid docking commonly over-predicts polar acylsemicarbazide potency by **2–4 orders of magnitude** due to desolvation (`TPSA = 88.69 Å²`), conformational entropy, and missing `GLU226` engagement.
- **Chronic vs. Pulse Feasibility:** **Poor for chronic dosing** without a CNS-excluded, non-cleavable redesign — `CD38` NAD⁺ restoration generally requires sustained ecto-enzyme suppression (as in `78c` models), whereas chronic `TC-O-9311` would continuously expose patients to **GPR139 activation + acylsemicarbazide/1-naphthylamine metabolites**. Intermittent *pulse* dosing would still fail to protect against genotoxic metabolite accumulation (`ICH M7`).

---

## 6. Consolidated FTO & Liability Matrix + Go/No-Go Plan

| Risk Domain | Rating | Key Verified Evidence | Required Gate / Mitigation |
| :--- | :---: | :--- | :--- |
| **FTO / Patents** | **Low–Mod** | 0 CD38 patents; 7 non-CD38 PubChem links (`US-12042496-B2`, `US-12303511-B2`, `WO-2020081538-A1`, `US-20230414628-A1`, `WO-2024259358-A2`) | Counsel review of full granted claims + Markush acylsemicarbazide search |
| **CD38 Target Validation** | **Critical** | `0` wet-lab CD38 data; `GLU226` missing from docking contacts; `78c` bar is `IC50 = 7.3 nM` / `Ki = 0.3 nM` | Recombinant human/mouse CD38 NADase + cyclase IC50 (non-fluorescent LC-MS/HPLC **plus** orthogonal ε-NAD) vs `78c` & `CHEMBL1730500` |
| **Primary Off-Target (`GPR139`)** | **High** | Confirmed `EC50 = 43 nM`, `Emax = 125%` (`PMID:26396690`); anti-opioid (`PMID:31416932`) & DRD2 crosstalk (`PMID:30971885`) | Need **`CD38 IC50 ≤ 1.43 nM`** *or* peripheral restriction (`Kp,uu < 0.05`) / dial-out SAR |
| **GPCR / Assay Interference** | **Mod–High** | `FFAR4 EC50 = 3.0 µM` (`CHEMBL5442687`) + 10 negative `%Inhib` PRESTO-Tango hits (`-45%` to `-228%`); `S1PR1` `%Max = 46%` | Orthogonal non-luciferase `FFAR4`/`S1PR1` β-arrestin/Ca²⁺ + DLS aggregation + fluorescence quench controls |
| **Reactive Met. / Ames / DILI** | **High** | 5 ChEMBL alerts (Glaxo R17 acylhydrazide p8, Dundee N–N p4, MLSMR hydrazine p3); 1-naphthylamine/hydrazine risk | Plasma/buffer stability (pH 2/7.4), human/mouse hepatocytes + GSH trap, **Ames ± S9**, MetID for 1-naphthylamine |
| **hERG / QT / CYP / ADME** | **Unknown** | `0` experimental hERG, CYP, solubility, LogD, PPB (`f_u,p`), or PK records | Kinetic solubility, `f_u,p`, hERG patch-clamp (`IC50 > 30 µM` / `>30× Cmax,u`), CYP1A2/2C9/2C19/2D6/3A4 + TDI |

**Bottom Line:** Deprioritize `TC-O-9311` as a direct repurposing lead; keep only as a **Tier-3 low-cost biochemical triage test** (`≤ 10 µM` orthogonal CD38 LC-MS NADase assay alongside alert-free **`CHEMBL1730500`**). Advance only if **`CD38 IC50 < 100 nM` is confirmed** *and* chemistry immediately replaces the acylsemicarbazide linker to eliminate the `N–N` toxicophore and dial out `GPR139` (`≥ 30–100×` selectivity). Otherwise, **NO-GO** and benchmark directly against `78c` (`CHEMBL3426034`).