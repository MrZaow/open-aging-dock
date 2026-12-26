<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL2103991 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical PK & Safety Audit: Balaglitazone (`CHEMBL2103991`) → 15-PGDH (`HPGD`)

## Executive Summary & Verdict

| Field | Assessment |
| :--- | :--- |
| **Candidate → Target** | **Balaglitazone** (`CHEMBL2103991`, `DRF-2593`, `NN-2344`) → **15-PGDH / `HPGD`** (`CHEMBL1293255`, `UniProt:P15428`) |
| **Stage / Regulatory** | **Phase 3 completed & discontinued (2011)**; not FDA/EMA-approved (openFDA `404`; ChEMBL `max_phase: 3.0`, `withdrawn_flag: False`) |
| **Docking / Bioassay** | Consensus `−9.947 kcal/mol` (in silico only; **0** ChEMBL `HPGD` records) |
| **Verdict** | **`PK_SAFETY_BLOCK`** *(secondary flags: **`PK_LOW_EXPOSURE`**, undisclosed human PK, PPARγ/15-PGDH paradox)* |

**Core Basis:** Balaglitazone is a 2,4-thiazolidinedione (TZD) PPARγ partial agonist originated by Dr. Reddy's Laboratories (licensed to Novo Nordisk 1997–2004, Rheoscience 2005–2010; returned 2010, stopped 2011; `PMID:28464443`, `DOI:10.1002/cmdc.201700043`). Three converging blockers disqualify it for chronic aging/geroprotection: (1) **safety-linked Phase 3 discontinuation** (`CHEMBL2103991` `mec_id: 5233` citing `PMID:22404217`; `PMID:20932114`; `PMID:36291082`), residual human fluid retention/edema even at `10 mg QD` (`NCT00515632`, `PMID:21328517`, `PMID:27631136`), and **FDA Boxed Warnings for CHF** across approved TZDs; (2) **zero disclosed human quantitative PK** (`%F`, `Cmax`, `AUC`, `t1/2`, `fu`, `Vd`, `CL/F`, CYP, BBB) with TZD-scaled `Cmax,u` (`~3.2–50.6 nM`) far below marketed TZD 15-PGDH potency (`2.7–28.2 µM`); and (3) a **PPARγ induction paradox**, wherein TZD agonists upregulate 15-PGDH expression and lower PGE2 (`PMID:17412838`, `PMID:34485865`).

---

## 1. Identity, Physicochemistry & ChEMBL Pharmacology

- **IDs:** `CHEMBL2103991` | `PubChem CID:9889200` | `CAS:199113-98-9` | `UNII:4M1609828O` | `DrugBank:DB12781` | `InChIKey:IETKPTYAGKZLKY-UHFFFAOYSA-N` | Codes: `DRF-2593`, `NN-2344`, `NNC-61-0645`, `NNC-61-2344`
- **SMILES:** `Cn1c(COc2ccc(CC3SC(=O)NC3=O)cc2)nc2ccccc2c1=O` (`C20H17N3O4S`)
- **Key Patents (`SRC:PAT`):** `WO03078425` (K+ salt), `WO2006002255` (formulation), `WO2005000299` / `US2009312350` (combos), `WO2011073788` (bone-loss reduction).
- **ChEMBL Activity:** PPARγ (`CHEMBL235`) partial agonist **`EC50 = 1,350.0 nM`** (`pChEMBL 5.87`, HEK293 Gal4-PPARγ; `CHEMBL6134847`, `PMID:40186327`). Inactive at HDAC6 (`CHEMBL1865`: `−41.45%`/`6.76%`), SARS-CoV-2 (`CHEMBL4303835`: `−0.11%`–`0.18%` @ `10 µM`), and 3CL-Pro (`CHEMBL4523582`: `10.66%` @ `20 µM`).

| Property | Balaglitazone (`CHEMBL2103991`) | Pioglitazone (`CHEMBL595`) | Rosiglitazone (`CHEMBL121`) | Troglitazone (`CHEMBL408`) |
| :--- | :--- | :--- | :--- | :--- |
| **MW (Da)** | `395.44` (exact `395.0940`) | `356.45` | `357.44` | `441.55` |
| **ALogP / XLogP** | `2.41` (ChEMBL) / `2.7` (PubChem) | `3.16` | `2.49` | `4.37` |
| **PSA / TPSA (Å²)** | `90.29` (RDKit) / `113` (PubChem, incl. S) | `68.29` | `71.53` | `84.86` |
| **HBD / HBA / RotB** | `1` / `7` (`6` PubChem) / `5` | `1` / `5` / `7` | `1` / `6` / `7` | `2` / `6` / `5` |
| **Ro5 Viol. / QED** | `0` / `0.71` | `0` / `0.83` | `0` / `0.82` | `0` / `0.72` |
| **PPARγ `EC50` (`CHEMBL235`)** | `1,350 nM` (`pChEMBL 5.87`) | `580–970 nM` | `20–160 nM` | `537–2,235 nM` |
| **15-PGDH (`CHEMBL1293255`)** | **0 records** | 0 records* | `28,183.8 nM` (`pChEMBL 4.55`) | 0 records |
| **Status** | Phase 3 halted (2011) | Approved (CHF Boxed) | `withdrawn: True` (ChEMBL) | Withdrawn (hepatotoxicity) |

*\*Ciglitazone inhibits human placental 15-PGDH with `IC50 = 2.7 µM` (`PMID:12468268`).*

---

## 2. Human PK Parameters & FDA-Labeled TZD Comparators

Searches across PubMed (`n=13`), EuropePMC (`n=125`), ChEMBL (`0` ADME rows), PubChem (`CID:9889200`), openFDA (`404`), and ClinicalTrials.gov (`NCT00515632`, `hasResults: False`) found **no published human quantitative PK** for balaglitazone. Comparator values below are strictly **class anchors**, not balaglitazone measurements.

| PK Parameter | Balaglitazone (`DRF-2593`) | Rosiglitazone (openFDA AVANDAMET; `PMID:18261363`) | Pioglitazone (openFDA Label, §12.3) |
| :--- | :--- | :--- | :--- |
| **Oral Dose** | **`10` or `20 mg` PO QD** (`NCT00515632`; mouse `3 mg/kg/d`, `PMID:18761337`; rat `5–10 mg/kg/d`, `PMID:19595686`) | `4–8 mg` PO QD (PK row: `4 mg`) | `15, 30, 45 mg` PO QD |
| **`%F` (Abs.)** | **NR** | **`99%`** | NR in retrieved §12.3 |
| **Food Effect** | **NR** | AUC `↔`; `Cmax ↓22%`, `Tmax +1.5 h` | AUC `↔`; `Tmax` `2→3–4 h` |
| **`Tmax` (h)** | **NR** | `~1 h` (`0.57–0.95 h`) | `≤2 h` |
| **`Cmax,total`** | **NR** | `242–254 ng/mL` (`677–711 nM`, `4 mg`); `260–406` multi-ethnic (`PMID:18261363`); `410` (`8 mg` CAPD, `PMID:19138247`) | Not tabulated; linear `15–30 mg/d`; parent `30–50%` total |
| **PPB (`fu`)** | **NR** *(TZD class `>99%`, `fu<0.01`)* | **`99.8%`** (**`fu = 0.002`**) | **`>99%`** (**`fu < 0.01`**); M-III/IV `>98%` |
| **`Cmax,u` (`nM`)** | **NR** *(§3 scenarios)* | **`1.35–1.42 nM`** (`4 mg`) | NR (very low) |
| **`AUC0–∞`** | **NR** | `1,398–1,442 ng·h/mL` (`4 mg`) | Parent `20–25%` total; elderly `↑21%`; F `↑20–60%` |
| **`Vd/F` · `CL/F` · `t1/2`** | **NR** | `Vss/F=17.6 L`; `t1/2=3.95–4.26 h` (`[14C]` `103–158 h`) | `Vd/F=0.63±0.41 L/kg`; `CL/F=5–7 L/h`; `t1/2=3–7 h` (M-III/IV `16–24 h`) |
| **Metabolism** | **NR** | **CYP2C8** (minor 2C9); *N*-demeth., OH, conj. | **CYP2C8** (minor 3A4/1A1); M-III/IV; gemfibrozil `↑AUC 3.2×`, `t1/2 8.3→22.7 h` |
| **Excretion** | **NR** | `64%` urine / `23%` feces (`[14C]`; `0%` unch. urine) | `15–30%` urine; biliary/fecal |
| **BBB / CNS** | **NR — very low pred.** | Low expected (`fu=0.002`) | Low free brain; indirect effects (`PMID:36068789`) |

**BBB Assessment:** High polarity (`PSA = 90.29 Å²` RDKit; **`TPSA = 113 Å²`** PubChem), larger quinazolinone tail (`MW = 395.44 Da`), acidic 2,4-TZD NH (ionized at pH 7.4; cf. `PMID:34175538`), and anticipated `>99%` albumin binding predict **very poor free BBB entry (`Kp,uu,brain ≪ 1`)**, unsuitable for CNS 15-PGDH targets (`PMID:40397680`, `PMID:42398271`). Notably, unsubstituted quinazolinone 6/7 positions modulate CNS entry (`PMID:36770645`).

---

## 3. Free-Drug Target-Engagement Math (`Cmax,u / IC50`)

Formula: `Cmax,u (nM) = [Cmax,total (ng/mL) / MW] × 1000 × fu` (`MW = 395.44 Da` balaglitazone; `357.44 Da` rosiglitazone).

| Scenario | `Cmax,total` (`ng/mL`) | `Cmax,total` (`nM`) | `fu` | **`Cmax,u` (`nM`)** | `/ 100 nM` | `/ 1 µM` | `/ 10 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Verified: Rosiglitazone `4 mg`** | `254` | `710.6` | `0.002` | **`1.42`** | `0.014×` | `0.0014×` | `0.00014×` |
| Balaglitazone low (Rosi-scaled `10 mg`) | `625` | `1,580.5` | `0.002` | **`3.16`** | `0.032×` | `0.0032×` | `0.00032×` |
| Balaglitazone mid (`20 mg`, high PPB) | `1,500` | `3,793.2` | `0.005` | **`18.97`** | `0.190×` | `0.0190×` | `0.00190×` |
| Balaglitazone TZD-like (`10–20 mg`) | `1,000` | `2,528.8` | `0.010` | **`25.29`** | `0.253×` | `0.0253×` | `0.00253×` |
| Balaglitazone high (`20 mg`, `fu=0.01`) | `2,000` | `5,057.7` | `0.010` | **`50.58`** | `0.506×` | `0.0506×` | `0.00506×` |
| Sensitivity (`fu=0.05`, non-TZD-like) | `2,000` | `5,057.7` | `0.050` | **`252.88`** | `2.529×` | `0.2529×` | `0.02529×` |

Under realistic TZD albumin binding (`fu = 0.002–0.01`), peak `Cmax,u` (`3.2–50.6 nM`) falls **20–316× below `1 µM`** and **200–3,160× below `10 µM`**, and stays **sub-`IC50` (`0.03–0.51×`)** even at `100 nM`. Rosiglitazone `4 mg` vs its measured `HPGD` qHTS potency (`28,183.8 nM`, `CHEMBL1201862`) yields **`1.42 / 28,183.8 = 0.00005×`** (`~19,831-fold` shortfall). Steady-state `Cmin,u` would be even lower.

---

## 4. 15-PGDH SAR Paradox & Clinical Trial Landscape

- **Direct-Inhibition SAR:** Ciglitazone inhibits 15-PGDH (`IC50 = 2.7 µM`, noncompetitive vs `NAD+`, uncompetitive vs `PGE2`; `PMID:12468268`). Optimized benzylidene-TZDs reach nanomolar potency: `CT-8` (`IC50 = 51 nM`, `Ki ≈ 90 nM`; `PMID:12220539`, `PMC2970562`, `PMC3970110`), thiophene-ethoxy analogs (`IC50 = 8–25 nM`; `PMID:21650226`), and cmpd 17 (`IC50 = 45 nM`; `PMID:25458900`). ***N*-methylation of the 2,4-TZD NH abolishes activity** (`PMID:12220539`, `PMID:20122835`). Balaglitazone keeps an unsubstituted TZD NH, yet lacks the rigid benzylidene linker and remains untested.
- **PPARγ Paradox:** Approved PPARγ agonists (pioglitazone, rosiglitazone) **upregulate 15-PGDH expression** and *suppress* PGE2 in NSCLC (`PMID:17412838`) and pituitary/liver models (`PMID:34485865`), directly counteracting anti-aging 15-PGDH inhibition (benchmark inhibitors: `SW033291` `Ki,app = 0.1 nM`; `MF-300` `IC50 = 1.6 nM`, `PMC13860590`). *(Excluded: `PMID:22787115`, retracted in `PMID:35652223`.)*

| NCT ID | Agent / Phase | Indication (`n`) | Status / Relevance |
| :--- | :--- | :--- | :--- |
| **`NCT00515632`** | Balaglitazone `10/20 mg QD` vs pioglitazone `45 mg QD` / PBO; **Phase 3** | T2DM + insulin (`n=409`, 26 wk; Rheoscience) | Completed Jul 2009 (`hasResults: False`); HbA1c `−0.99%`, `−1.11%`, `−1.22%` (`p<0.0001`). `10 mg` caused less weight/fluid gain than pioglitazone **`45 mg`**, **still >placebo** (`PMID:21328517`); moderate-to-severe edema in low-endotrophin tertile (`PMID:27631136`); Pro-C3 ↓ (`PMID:27765759`). |
| **`NCT07613684`** | **`MF-300`** (15-PGDH inh.); **Phase 1** | Healthy (`n=100`, Epirium Bio) | Completed Oct 2025 (SAD/MAD/food effect). |
| **`NCT07921420`** | **`MF-300`**; **Phase 2** | **Sarcopenia in Elderly** (est. `n=225`) | Not yet recruiting (2027–2028). |
| **`NCT07751263`** | Observational biomarker | OA & ankylosing spondylitis | Not yet recruiting (15-PGDH). |
| **`NCT00923949`** | Pioglitazone; **Phase 2** | NSCLC surgery | Terminated. |

**Aging Trials (Balaglitazone):** **0**. *(Review discrepancy: `PMID:30060458` Table 5 lists "Phase II discontinued"; primary sources confirm **Phase 3** halted 2011.)*

---

## 5. Safety Discontinuation Rationale & Recommendation

- **Halted Development:** ChEMBL `mec_id: 5233` (`PMID:22404217`, `DOI:10.1111/j.1476-5381.2012.01938.x`), `PMID:20932114` (`PMC3246744`), and `PMID:36291082` (`PMC9601205`) report discontinuation due to safety concerns/adverse effects (inflammation, ROS, altered gene expression). DRL's sister compound ragaglitazar (`DRF-2725`) failed for rat bladder tumors (`PMID:28464443`).
- **Class Liabilities Block Dose Escalation:** Partial PPARγ agonism **attenuates rather than abolishes** fluid retention and adipogenesis (`PMID:18761337`, `PMID:21328517`, `PMID:42862481`). Approved TZDs carry **FDA CHF Boxed Warnings** (NYHA III/IV contraindicated), plus MI warning (rosiglitazone) and osteological/carcinogenic/hepatic class risks (`PMID:28816105`, `PMID:19595686`). Because **`10 mg QD`** already causes fluid retention, dose escalation to reach `µM` free 15-PGDH exposure is unsafe in elderly populations—especially versus selective oral `MF-300` (`NCT07921420`).
- **Recommendation:** **NO-GO (`PK_SAFETY_BLOCK`)** for repurposing. Any medicinal-chemistry follow-up must first measure recombinant human `15-PGDH` `IC50` vs `CT-8`/`SW033291`, strip out `PPARγ` agonism, and lower `TPSA`/acidity.

*Core Verified Refs:* `PMID:21328517` (`10.1002/dmrr.1187`) · `PMID:22372600` (`10.2174/138955712798995048`) · `PMID:22404217` (`10.1111/j.1476-5381.2012.01938.x`) · `PMID:20932114` (`10.2217/fca.10.86`) · `PMID:28464443` (`10.1002/cmdc.201700043`) · `PMID:27631136` (`10.1007/s00125-016-4094-1`) · `PMID:12220539` (`10.1016/s0003-9861(02)00352-1`) · `PMID:12468268` (`10.1054/plef.2002.0457`) · `PMID:17412838` (`10.1124/mol.106.033357`) · `PMID:21650226` (`10.1021/jm200390u`) · `PMID:34485865` (`10.1016/j.isci.2021.102983`) · `PMID:43176735` (`10.3390/molecules31234302`).