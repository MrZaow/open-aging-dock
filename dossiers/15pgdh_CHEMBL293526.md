# OpenAgingLab Tier 1 Primary Audit — REGLITAZAR (`CHEMBL293526`) vs 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` for human aging repurposing; **strictly restricted to *in vitro* biochemical probe validation** if academic SAR profiling is desired)

---

## 1. Executive Summary

Reglitazar (`JTT-501`, `PNU-182716`, `reglixane`; CAS `170861-63-9`; `DB04971`) is a discontinued **Phase 2** racemic `(4RS)` 1,2-oxazolidine-3,5-dione bioisostere of the 2,4-thiazolidinediones (TZDs), originated by Japan Tobacco and licensed to Pharmacia/Pfizer for type 2 diabetes (`PMID:9599241`, `PMID:30060458`). Although it shows strong docking to human 15-PGDH (`-10.215 kcal/mol`) and has **no direct experimental 15-PGDH assay record** in PubMed, ChEMBL, or PubChem, it **fails translational repurposing on four converging grounds**:

1. **Safety & Class Attrition:** Positive **rodent DILI** signal in Fourches et al. (`AID:588212`, `PMID:20014752`), **discontinued Phase 2 glitazar** status (zero glitazars approved globally due to **rodent carcinogenicity, congestive heart failure [CHF], and CV mortality**, `PMID:30060458`, `PMID:33165133`, `PMID:37627329`), potent full PPARγ agonism (`EC50 = 83 nM`) carrying the TZD FDA **Boxed Warning for CHF**, and a primary qHTS **GPX4 inhibition hit** (`AC50 = 14.13 µM`, `AID:1845192`).
2. **Mechanistic Paradox:** On-target **PPARγ agonism (`83 nM`) transcriptionally *upregulates* 15-PGDH** and *lowers* PGE₂ (`PMID:17412838`, `PMID:34485865`), directly **opposing** the anti-aging 15-PGDH-inhibition phenotype (elevating PGE₂ for muscle/cartilage regeneration, `PMID:26068857`, `PMID:33303683`, `PMID:41308124`).
3. **Scaffold Non-Novelty:** Direct 15-PGDH inhibition by the closely matched **2,4-TZD class** has been known since 2002 (`PMID:12220539`), with optimized TZD analogs reaching **`IC50 = 8–51 nM`** (`CHEMBL1800139`, `CHEMBL599406`). Reglitazar's pipeline `max_tanimoto = 0.2877` reflects fingerprint divergence from non-TZD leads (e.g., SW033291), not chemical class novelty.
4. **Missing Human PK & Likely Exposure Gap:** Zero entries on ClinicalTrials.gov, zero FDA/EMA labels, and **no publicly disclosed human `%F`, `Cmax`, `AUC`, `t1/2`, or `fu`**. Scenario math using typical acidic-PPARγ protein binding (`fu ≈ 0.01`) and the lone published human LC-MS-MS calibration range (`5–10,000 ng/mL`, `PMID:12888209`) indicates PPARγ activation (`83 nM`) would dominate far below any realistic non-benzylidene TZD-like 15-PGDH `IC50` (`2.7–28.2 µM`).

---

## 2. Compound Identity, Physicochemical Properties & Access

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| Name / INN / Codes | Reglitazar (INN/JAN), `JTT-501`, `JT-501`, `JTT-501.BETA.`, `PNU-182716`, `Reglixane` | PubChem `CID:154000`, ChEMBL `CHEMBL293526` |
| Identifiers | CAS **`170861-63-9`**; UNII `P9UTN18JVV`; DrugBank `DB04971`; KEGG `D01971`; HMDB `HMDB0257136`; `DTXSID00870109` | PubChem `CID:154000` |
| InChIKey / Formula | `QBQLYIISSRXYKL-UHFFFAOYSA-N` / `C22H20N2O5` (racemic at oxazolidinedione C4) | PubChem / ChEMBL |
| SMILES | `Cc1oc(-c2ccccc2)nc1CCOc1ccc(CC2C(=O)NOC2=O)cc1` | Task / PubChem `CID:154000` |
| MW / Exact Mass | `392.41 g/mol` / `392.1372 Da` | ChEMBL / PubChem |
| Lipophilicity / TPSA | `ALogP = 3.02` (ChEMBL), `XLogP = 4.0` (PubChem) / `TPSA = 90.66 Å²` | ChEMBL / PubChem |
| HBD / HBA / RTB / Ro5 | `1` / `6` / `7` / `0` Ro5 violations; `3` aromatic rings; `29` heavy atoms; `QED = 0.62` | ChEMBL / PubChem |
| Clinical / Regulatory Status | **Phase 2 discontinued** (Japan Tobacco originator; Pfizer/Pharmacia); **0** approvals, **0** ClinicalTrials.gov records, **not** OTC, **not** generic | ChEMBL (`max_phase=2.0`), `PMC6121873`, CT.gov |
| Research Vendor Access | **RUO only** (67 PubChem SIDs; depositors include **AKos Consulting & Solutions**, **MolPort**, **Excenen Pharmatech**; catalog synonyms `HY-101637`, `CS-0021743`, `AKOS040749279`, `EX-A9422`, `GTPL2670`) | PubChem `CID:154000` SIDs/synonyms |

---

## 3. Target Novelty, Structural Docking & SAR Comparison

### 3.1 Literature & Bioassay Novelty Check (`15-PGDH`, `CHEMBL1293255`, UniProt `P15428`)
- **Direct evidence:** **0** ChEMBL records for `CHEMBL293526` vs `CHEMBL1293255`; **absent** from classic HPGD qHTS PubChem BioAssays (`AID:894`, `1468`, `1471`, `2003` return 404); **0** experimental PubMed papers linking reglitazar/`JTT-501` to 15-PGDH enzyme inhibition.
- **Single co-mention:** `PMID:21354647` (`PMC3075310`, *Lung Cancer* 2011) cites `JTT-501` (`PMID:9932726`) and `15-PGDH` (`PMID:17412838`) in separate paragraphs describing PPARγ ligands vs PGE₂ catabolism — **not** direct inhibition.
- **Opposing transcriptional biology:** Both pioglitazone and rosiglitazone **upregulate 15-PGDH** and decrease PGE₂ in NSCLC cells (`PMID:17412838`, PPARγ-independent in A427/A549), while rosiglitazone **PPARγ-dependently upregulates 15-PGDH** to suppress GH/IGF-1 in pituitary adenoma and liver (`PMID:34485865`). *(Note: `PMID:22787115` on pioglitazone/15-PGDH/CYP19 was **retracted**, `PMID:35652223`, and is excluded.)*

### 3.2 Structural Docking vs Active Site (`P15428`, PDB `2GDZ`, `8CVN`, `8CWL`, `9PFL`, `9PFM`)
- **Predicted affinity (298.15 K, `ΔG = RT ln Kd`):** Consensus **`-10.215 kcal/mol` → formal `Kd = 32.5 nM`** (`conf1 = -10.571 kcal/mol`, `17.8 nM`; `conf2 = -9.860 kcal/mol`, `59.2 nM`; `19` contacts, `3` polar; MD **not** yet run).
- **Contact audit (all verified in `P15428`, 266 aa):** Contacts include substrate-binding **`Q148`** (also essential for PGE₂ and SW033291 binding, `PMID:34641449`), catalytic-helix neighbors **`L139`, `A140`, `M143`** (flanking substrate residue `S138`), **`G184`** (immediately adjacent to the **`F185`** lid-closing hinge and **`V186–N187–T188`** NAD⁺ motif, `PMID:36774348`), **`N95`**, and hydrophobic channel residues **`I190`, `L191`, `I194`, `I210`**. However, **no direct contact** is listed with the catalytic proton acceptor **`Y151`**, **`S138`**, or lid hinge **`Y217`**.
- **Scoring-bias & SAR warning:** Vina-like scores overpredict flexible (`RTB = 7`), lipophilic (`XLogP = 4.0`) aromatic heterocycles. Crucially, Cho & Tai (`PMID:12220539`) established that **5-benzylidene (planar `sp²` C=C)** geometry and free acidic `NH` are required for nanomolar 15-PGDH inhibition (CT-8: noncompetitive vs NAD⁺, uncompetitive vs PGE₂; `N`-methylation abolishes activity). Reglitazar carries a **saturated `sp³` benzyl methylene** (`–CH₂–`), matching **weak µM non-benzylidene TZDs** (ciglitazone, rosiglitazone) rather than nM probes.

### 3.3 Quantitative Pharmacology & Matched-Pair SAR Table

| Compound (ID) | Scaffold Class | Human PPARγ `EC50` / `Ki` | Human PPARα / δ `EC50` | **15-PGDH `IC50` / `Ki`** | Key Citation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Reglitazar** (`CHEMBL293526`) | `sp³` 3,5-isoxazolidinedione | **`83 nM`** (`pChEMBL 7.08`, full agonist; `280 nM` in `PMID:9932726`); 3T3-L1 **`110 nM`** | `1,900 nM` (`pChEMBL 5.72`) / `>10 µM` (mPPARγ `89`, mPPARα `4,300 nM`) | **Untested** (docking formal `Kd = 32.5 nM`) | `CHEMBL1133093`, `CHEMBL1147472`, `PMID:10691680`, `PMID:15177462` |
| **AD-5061 / BM-131246** (`CHEMBL59132`) | Exact **`sp³` 2,4-TZD isostere** (CAS `103787-97-9`) | `Ki = 4.27 nM`; `EC50 = 3.16 nM`; 3T3-L1 `0.45 nM`; KKAy `ED25 = 0.05 mg/kg/d` | NR | **Untested** (`0` ChEMBL records) | `CHEMBL1131422`, `CHEMBL1131234` |
| **Ciglitazone** (`CHEMBL7002`) | `sp³` 2,4-TZD | `3,000–22,909 nM` | NR | **`2,700 nM`** (`pChEMBL 5.57`) | `CHEMBL3102731`, `CHEMBL5260805`, `PMID:24360556` |
| **Rosiglitazone** (`CHEMBL121`) | `sp³` 2,4-TZD | `20–160 nM` | NR | **`28,184 nM`** (qHTS potency, `pChEMBL 4.55`) | `CHEMBL1201862` |
| **Pioglitazone** (`CHEMBL595`) | `sp³` 2,4-TZD | `580–970 nM` | NR | `0` ChEMBL records | `CHEMBL1133093` |
| **CT-8** (`CHEMBL599406`) | `sp²` benzylidene 2,4-TZD | Weak/non-TZD-like | NR | **`51 nM`** (`50.9–51.0 nM`) | `PMID:12220539`, `PMID:20122835`, `CHEMBL1156934` |
| **`CHEMBL1800139` / `140` / `138`** | `sp²` benzylidene 2,4-TZD | NR | NR | **`8 / 19 / 25 nM`** (Cpd 17: `45 nM`, `PMID:25458900`) | `PMID:21650226`, `CHEMBL1799939` |
| **SW033291** (`CID:3337839`) | Non-TZD thienopyridine | N/A | N/A | **`Ki = 0.1 nM`** (`AID:1482410`); `IC50 = 2.2 nM` (`AID:1482373`) | `PMID:26068857`, `PMID:34641449`, `PMID:33303683` |
| **`CHEMBL6151495` / `6170291`** | Modern 15-PGDHi | N/A | N/A | **`0.22–0.30 nM`** (recombinant); **`0.05 nM`** (A549) | `CHEMBL6115043` |

*Notable selectivity:* Unlike six tested TZDs (troglitazone `-61%`, pioglitazone `-43%`, rosiglitazone `-22%`), JTT-501 did **not** acutely inhibit skeletal-muscle mitochondrial fatty-acid oxidation (`-5 ± 7%`, NS; `PMID:11574413`), suggesting the oxazolidinedione ring avoids that TZD-specific mitochondrial effect.

---

## 4. Pharmacokinetics, Bioavailability & Free-Concentration Math

| PK / ADME Parameter | Reglitazar (`JTT-501`) — Verified Status | Class Comparator: Pioglitazone (FDA Label; **NOT** reglitazar data) |
| :--- | :--- | :--- |
| Oral Bioavailability (`%F`) | **Not publicly reported in humans** (orally active in KKAy mice `ED25 = 38 mg/kg/d`, rats `3–100 mg/kg/d`, dogs `30 mg/kg/d`; `PMID:9886766`, `PMID:10408254`, `PMID:10909996`) | Rapid absorption; `Tmax <2 h` (fasted), `3–4 h` (fed); AUC unchanged by food |
| Human Dose Regimen | **Not publicly disclosed** (discontinued Phase 2) | `15–30 mg` (up to `45 mg`) PO QD |
| First-Pass Metabolism | **Active conversion to main circulating metabolite `JTP-20604`** confirmed in human plasma (`PMID:12888209`); specific CYP/UGT/SULT enzymes **unreported** | Extensive **CYP2C8** > CYP3A4 (+ CYP1A1) oxidation + glucuronide/sulfate conjugation; active metabolites M-III/M-IV (`75–80%` total AUC) |
| Plasma Protein Binding (`fu`) | **Not publicly reported** | **`>99%`** bound (`fu < 0.01`, albumin; M-III/M-IV `>98%`) |
| Total Human `Cmax` / Assay Range | **Measured `Cmax` unreported**; LC-MS-MS tolerability-study assay range: **`5–10,000 ng/mL` = `12.7–25,484 nM`** (`0.013–25.5 µM`, `MW = 392.41`, `PMID:12888209`) | Linear across `15–30 mg/d`; `Vd/F = 0.63 ± 0.41 L/kg`; `CL/F = 5–7 L/h` |
| Half-Life (`t1/2`) & Excretion | **Not publicly reported** | `3–7 h` (parent), `16–24 h` (M-III/M-IV); `15–30%` urine (metabolites/conjugates), mainly biliary |
| CNS / BBB Penetration | **Not measured**; `TPSA = 90.7 Å²` + acidic ring anion at pH 7.4 predict **low passive BBB entry** | Low/limited CNS exposure expected for acidic glitazones |

**Free-Concentration (`Cmax,u`) Scenario Math (Illustrative Sensitivity — NOT Measured Human PK):**
Assuming plausible steady-state total human plasma exposure of **`0.5–10 µM`** (`~196–3,924 ng/mL`, mid-upper zone of `PMID:12888209`'s validated assay) and acidic-TZD-like protein binding **`fu = 0.01`** (`99%` bound):
- **`Cmax,u = Cmax,total × fu = 5–100 nM`** (at the `25.5 µM` calibration ceiling, `Cmax,u ≈ 255 nM`; even if `fu = 0.05`, `Cmax,u = 25–500 nM`).
- **vs. Realistic `sp³` TZD-like 15-PGDH `IC50` (ciglitazone `2,700 nM` – rosiglitazone `28,184 nM`):** `Cmax,u / IC50 = 0.00018–0.037` (**27× to >5,600× shortfall** → negligible direct inhibition; at `25.5 µM` ceiling & `fu = 0.01`, still `0.009–0.094`).
- **vs. Docking formal `Kd` (`32.5 nM`):** `Cmax,u / Kd = 0.15–3.1` (only achievable if Vina has zero error — implausible without the 5-benzylidene motif).
- **vs. Primary Human PPARγ `EC50` (`83 nM`):** **`Cmax,u / EC50 = 0.06–1.2`** (up to `3.1` at ceiling), proving **PPARγ activation (with CHF/edema risk and potential 15-PGDH *upregulation*) occurs *before* direct 15-PGDH inhibition.**
- **vs. Human PPARα `EC50` (`1,900 nM`):** `Cmax,u / EC50 = 0.0026–0.053` (weak dual engagement).
- **Delivery note:** Poor oral absorption is **not** flagged as the bottleneck (Ro5 = 0, oral animal efficacy); no phytosome/liposomal workaround solves **mechanism/safety liabilities**.

---

## 5. Comprehensive Safety, Toxicology & Target-Risk Matrix

| Safety Domain | Verified Finding | Severity / Risk |
| :--- | :--- | :--- |
| **Phase 2 Discontinuation** | Terminated after Phase 2; `PMC6121873` (`PMID:30060458`) cites lower-than-expected efficacy (ref `PMID:17031537`), while noting **0 glitazars approved** due to animal cancer risk; `PMC10452531` (`PMID:37627329`) & `PMID:33165133` cite CV/CHF/mortality across glitazars | **HIGH (Red Flag)** |
| **Hepatotoxicity / DILI** | Fourches multi-species DILI (`CHEMBL1697861`, `PMID:20014752`): **Rodents (`AID:588212`) = `"drug-induced liver injury reported"`**; Humans (`AID:588211`) & non-rodents (`AID:588213`) = no DILI reported (limited exposure). Profiled vs troglitazone/ciglitazone/pio/rosi in rat hepatocytes & HepG2 (`PMID:17031537`; full text paywalled). Troglitazone (`CHEMBL408`) withdrawn 1997 for hepatic failure; pioglitazone has postmarketing liver failure reports | **HIGH (Red Flag)** |
| **Cardiovascular / Boxed Warning (Class)** | Parent `black_box_warning = 0` (never marketed), **but** FDA pioglitazone label carries **Boxed Warning: CONGESTIVE HEART FAILURE** (edema, rapid weight gain, NYHA III/IV contraindicated). **Rosiglitazone** EU-withdrawn 2010 (cardiotoxicity/CV events). In isolated rat hearts, JTT-501 showed no acute hemodynamic effect (`PMID:10913592`) | **HIGH (Class On-Target)** |
| **GPX4 / Ferroptosis Off-Target** | PubChem **`AID:1845192`** (NCGC qHTS, recombinant GPX4): **Active inhibitor, `AC50 = 14.13 µM`** (`LogAC50 = -4.85`, efficacy `95.1%`, Hill slope `1.1`, `R² = 0.9834`, partial curve class `-2.1`); **inactive** vs GPX1 (`AID:1845191`). Requires orthogonal confirmation (assay interference possible) | **MODERATE (Unconfirmed)** |
| **Cytotoxicity / Ion Channels / hERG** | **Inactive** in Huh7 (`AID:1479147`) and Vero E6 (`AID:1479150`, `AID:1645845`) counterscreens; `100 µM` inhibits vascular smooth-muscle `I_Ca`, `I_Kv`, `I_Kca` (`PMID:11438300`, >1,000× above expected `Cmax,u`). **No hERG `IC50` available.** | **LOW–MOD (Data Gap: hERG)** |
| **Carcinogenicity / Target-Level Risk** | Glitazar class halted largely for **rodent tumor risk** (`PMID:30060458`). Independently, **15-PGDH acts as a colon tumor suppressor**: SW033291 promoted **colon cancer liver metastasis** via EMT markers (`N-cadherin`, `Snail`, `Twist2`; `PMID:36288851`). | **HIGH (Chronic Systemic)** |
| **CYP / DDI / Repro-Endocrine** | Reglitazar CYP inhibition/DDI and repro/embryo data **unreported** (pioglitazone class: sensitive **CYP2C8** substrate; gemfibrozil raises AUC, rifampin lowers AUC). | **UNKNOWN (Data Gap)** |

---

## 6. Nuance & Translational Recommendation

- **Nuance:** Reglitazar itself was never withdrawn post-marketing and lacks confirmed *human* DILI or hERG data; its Phase 2 halt was attributed in `PMID:30060458` to insufficient efficacy alongside class-wide glitazar carcinogenicity/CV concerns.
- **Decision:** **`REJECTED_CLINICAL_SAFETY`** for human aging/geroscience repurposing. **Do NOT advance** to animal aging studies or human use. If the team wishes to exploit the 3,5-isoxazolidinedione bioisostere hypothesis purely for medicinal-chemistry learning, run a single cheap **cell-free recombinant human 15-PGDH `IC50`** (+ orthogonal GPX4 check) using RUO material (`CAS 170861-63-9`) alongside **`AD-5061` (`CHEMBL59132`)** and **`SW033291` (`CID:3337839`)** — strictly to decouple 15-PGDH binding from PPARγ agonism via **5-benzylidene / PPARγ-dead** redesign (and even then, favor intermittent/localized dosing to mitigate the EMT/metastasis liability, `PMID:36288851`).