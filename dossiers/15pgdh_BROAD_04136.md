# OpenAgingLab Tier 1 Primary Audit: SU014813 (`SU-014813` / `CHEMBL1721885`) vs 15-PGDH (`CHEMBL1293255`)

## 1. Executive Verdict & Regimen Classification
- **Verdict:** **`REJECTED_CLINICAL_SAFETY`**
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is pharmacologically or toxicologically viable)*
- **Core Rationale:** Although SU014813 has **zero prior publications or bioassay records** linking it to 15-PGDH (`HPGD`, UniProt `P15428`), it is a **discontinued, unapproved Pfizer/Sugen multi-targeted receptor tyrosine kinase (RTK) inhibitor** and direct structural analog of **sunitinib (`CHEMBL535`)**. It hits **240/442 kinase assays at `Kd ≤ 3 µM`** (61/442 at `Kd ≤ 100 nM`; Davis et al. 2011, `PMID:22037378`), exhibits **sub-nanomolar to single-digit-nanomolar inhibition of essential homeostatic RTKs** (`PDGFRB` 0.29 nM, `FLT3` 0.54 nM, `KIT` 0.68 nM, `PDGFRA` 1.1 nM, `VEGFR2` 2.3 nM, `CSF1R` 3.6 nM), and carries **severe clinical oncology toxicities** (64% fatigue, 61% diarrhea, 42–44% nausea/anorexia/vomiting, hypertension, neutropenia) plus sunitinib class-level black-box hepatotoxicity, cardiotoxicity, QT prolongation, and impaired wound healing. Free-concentration math shows an **inverted selectivity ratio** (`28–421×` weaker implied 15-PGDH docking `Kd` vs primary RTKs), reaching only **8.5–19% predicted 15-PGDH occupancy** at MTD-like exposures while saturating anti-angiogenic/myelosuppressive RTKs (`83–99%`). A newly identified **WDR12 molecular glue degrader** liability (`PMID:42363820`) and **CYP3A4 inhibition** (`AID 1645841`, 6.74 µM) further disqualify it for aging/healthspan repurposing.

---

## 2. Chemical Identity, Stereochemistry & Physicochemical Profile
- **Primary Name / Synonyms:** SU014813, SU-014813, SU14813, SU-14813, `NSC-800936`
- **CAS Disambiguation (Verified via PubChem `CID 10138259`):**
  - **`452105-23-6`** — Stereospecific **`(S,Z)`** isomer; uniquely maps to `CID 10138259` / `CTNPALGJUAXMMC-PMFHANACSA-N` (confirmed by FDA GSRS `UNII: ZZ6VH5MZ17`, EPA DSSTox `DTXSID701025698`, and ChemIDplus `0452105236`).
  - **`627908-92-3`** — Non-stereospecified CAS RN widely used on commercial vendor catalogs (e.g., Selleckchem `S0504`, MedChemExpress, MedKoo; maps to 5 stereoisomeric PubChem records including `CID 10138259`, `10138260`, `67367781`, `87217390`, `66965363`).
- **Database IDs:** PubChem `CID 10138259` | ChEMBL `CHEMBL1721885` (`max_phase = 2.0`, `first_approval = None`) | InChIKey `CTNPALGJUAXMMC-PMFHANACSA-N`
- **IUPAC:** `5-[(Z)-(5-fluoro-2-oxo-1H-indol-3-ylidene)methyl]-N-[(2S)-2-hydroxy-3-morpholin-4-ylpropyl]-2,4-dimethyl-1H-pyrrole-3-carboxamide`
- **Formula / SMILES:** `C23H27FN4O4` | `Cc1[nH]c(/C=C2\C(=O)Nc3ccc(F)cc32)c(C)c1C(=O)NC[C@H](O)CN1CCOCC1` *(POST lookup to PubChem confirms exact resolution to `(S,Z)` `CID 10138259`)*
- **Structural Relation to Sunitinib (`CHEMBL535`):** Identical `5-[(Z)-(5-fluoro-2-oxoindolin-3-ylidene)methyl]-2,4-dimethyl-1H-pyrrole-3-carboxamide` core; differs only at the amide solubilizing tail: **`(S)-2-hydroxy-3-morpholinopropyl`** (SU014813) vs **`2-(diethylamino)ethyl`** (sunitinib).

| Property | SU014813 (`CHEMBL1721885`) | Sunitinib (`CHEMBL535`) | Source / Interpretation |
| :--- | :--- | :--- | :--- |
| MW (g/mol) | `442.49` | `398.48` | ChEMBL / PubChem |
| ALogP / XLogP | `1.69` / `0.9` | `3.33` / — | More polar (`ΔALogP = −1.64`) |
| Measured `LogD7.4` | **`2.22`** | — | AstraZeneca DMPK (`CHEMBL3301361`) |
| Aqueous Solubility (pH 7.4) | **`22.4 µM` (`9.91 µg/mL`)** | — | Low–moderate (`CHEMBL3301361`) |
| TPSA (Å²) | **`106.7`** (`107` PubChem) | `77.2` | `ΔTPSA = +29.5 Å²`; BBB penalty |
| HBD / HBA / RotB | `4` / `5–6` / `6` | `3` / `3` / `7` | HBD = 4 flags poor passive CNS entry |
| QED / Ro5 Violations | `0.51` / `0` | `0.63` / `0` | Passes Lipinski; moderate drug-likeness |

---

## 3. Target Novelty, Literature Audit & Docking Pose Critique
- **15-PGDH Target Biology:** `HPGD` (`UniProt P15428`, 266 aa, NAD⁺-dependent SDR enzyme; `PDB:2GDZ` [NAD⁺], `8FD8` [NADH], `8CVN`/`8CWL` [cryo-EM with SW209415/SW222746], `9PFL`/`9PFM`, `12YV`). Validated gerozyme for aged skeletal muscle (`PMID:33303683`), neuromuscular synapses (`PMID:37820010`), cartilage regeneration (`PMID:41308124`), GLP-1 weight-loss muscle recovery (`PMID:42228536`), and tissue repair (`PMID:26068857`, SW033291).
- **PubMed / PMC / ChEMBL Novelty Check:**
  - **Direct target novelty:** **0 hits** in PubMed, **0 hits** in PMC full-text, and **0 records** in ChEMBL `CHEMBL1293255` (26,086 total bioactivities) for `SU014813`, its stereoisomers (`CHEMBL4303700`, `CHEMBL5527885`, `CHEMBL5303414`, `CHEMBL5188438`), or sunitinib (`CHEMBL535`). Only **7 PubMed records** exist overall for SU014813 (`PMID:16891463`, `18389098`, `20042641`, `20605934`, `21439816`, `22072801`, `42363820`).
  - **Dehydrogenase cross-reactivity check:** Inactive (`Kd > 30,000 nM`) across 5 non-kinase dehydrogenases/oxidoreductases (`ACAD10`, `ACAD11`, `ACADVL`, `NDUFA13`, `NQO2`) in Klaeger et al. 2017 (`PMID:29191878`, `CHEMBL3991601`) and inactive in PubChem qHTS for `ALDH2` (`AID 2061308`), `ALDH1A3` (`AID 2061315`), and `ALDH1A2` (`AID 2202376`; `ALDH3A1` `AID 2202377` inconclusive).
- **Structural Critique of Docking Pose:**
  - Input score: consensus **`−9.811 kcal/mol`** (`conf1 −9.897`, `conf2 −9.725`), **17 contacts**, **only 1 polar contact**, `max_tanimoto = 0.2021` (low scaffold similarity to known 15-PGDH inhibitors).
  - Contacted residues: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.
  - **Binding-site red flag:** Per `UniProt P15428`, catalytic/substrate residues are **`Ser138`, `Gln148`, `Tyr151` (proton acceptor), and `Lys155`**, with NAD⁺ motifs at `Gly12–Ala20`, `Asp36–Thr37`, `Asp63–Val65`, `Asn91`, `Tyr151–Lys155`, and `Pro186–Thr188`. SU014813 contacts **only `Gln148`** among annotated catalytic/substrate residues, sits along the hydrophobic tunnel (`Leu139/Ala140/Met143/Ile190/Leu191/Ile194/Met213`) near `Asn95`/`Gly184`, and makes **only 1 polar contact despite 4 HBDs and `TPSA = 107 Å²`**, indicating a substantial uncompensated desolvation penalty and high false-positive docking risk.
  - **Potency gap vs 15-PGDH benchmarks:** `ΔG = −9.811 kcal/mol` implies `Kd = 64.3 nM` (298 K) or **`122.1 nM` (310 K)** — **`643×–1,221×` weaker** than `SW033291` (`CHEMBL4061483`, `Ki = 0.1 nM`, `IC50 = 0.76–2.53 nM` across `CHEMBL4049436`/`CHEMBL5214995`/`CHEMBL5726493`/`CHEMBL5726509`) and `>400×` weaker than next-generation 15-PGDH leads (`CHEMBL6151495`/`CHEMBL6170291`, biochemical `IC50 = 0.22–0.30 nM`, cellular `0.05–0.06 nM`).

---

## 4. ChEMBL Pharmacology & Off-Target Liability Matrix
Across **1,061 ChEMBL bioactivities** (`CHEMBL1721885`), SU014813 is an extraordinarily promiscuous Type-I ATP-competitive kinase inhibitor: in **Davis et al. 2011 (`PMID:22037378`, `CHEMBL1908390`)**, it binds **`61/442` kinase domain/variant assays at `Kd ≤ 100 nM`** and **`240/442` (`54.3%`) at `Kd ≤ 3 µM`** (corroborating `S(3 µM) = 0.542` in `PMC5837613`; comparator sunitinib `CHEMBL535`: `93/442 ≤ 100 nM`, `264/442 ≤ 3 µM`). Overall, **9 unique targets show `Kd ≤ 10 nM`, 48 `≤ 100 nM`, and 152 `≤ 1,000 nM`**.

| Target (ChEMBL ID) | Potency / Assay Value | Source | Selectivity vs Implied 15-PGDH `Kd` (`64` / `122 nM`) |
| :--- | :--- | :--- | :--- |
| **`KIT(V559D,V654A)` (`CHEMBL1936`)** | `Kd = 0.25 nM` | `CHEMBL1150977` (`PMID:18183025`) | **`257×` / `488×` stronger** |
| **`PDGFRB` (`CHEMBL1913`)** | `Kd = 0.29 nM` | `CHEMBL1150977` (`PMID:18183025`) | **`222×` / `421×` stronger** |
| **`FLT3` WT / ITD (`CHEMBL1974`)** | `Kd = 0.54 nM` / `1.8 nM` (cell `IC50 = 50 nM`) | `CHEMBL1150977` / `PMC13373645` | **`119×` / `226×` stronger** |
| **`KIT` WT (`CHEMBL1936`)** | `Kd = 0.68 nM` (D816V `340 nM`) | `CHEMBL1782045` (`PMID:21429632`) | **`95×` / `180×` stronger** |
| **`PDGFRA` (`CHEMBL2007`)** | `Kd = 1.1 nM` | `CHEMBL1150977` (`PMID:18183025`) | **`58×` / `111×` stronger** |
| **`VEGFR2 / KDR` (`CHEMBL279`)** | `Kd = 2.3 nM` (cell `IC50 = 40 nM`) | `CHEMBL1150977` / `PMC13373645` | **`28×` / `53×` stronger** |
| **`CSF1R` (`CHEMBL1844`)** | `Kd = 3.6 nM` | `CHEMBL1150977` (`PMID:18183025`) | **`18×` / `34×` stronger** |
| **`HUNK` (`CHEMBL1795165`) / `FLT1` (`CHEMBL1868`)** | `Kd = 3.7 nM` / `4.7 nM` | `CHEMBL1908390` / `CHEMBL1150977` | **`14–17×` / `26–33×` stronger** |
| **`STK35` (`CHEMBL5651`) / `FLT4` (`CHEMBL1955`)** | `Kd = 8.2 nM` / `50 nM` | `CHEMBL1908390` / `CHEMBL1150977` | `7.8×` / `15×` (STK35) |
| **`WDR12` (molecular glue degrader)** | `BLI KD = 993 nM`, `EC50 = 2.63 µM`, **`DC50 = 7.13 µM`** | `PMID:42363820` (`PMC13337114`) | Off-target ribosomal protein degradation |
| **`CYP3A4` (luciferase cell qHTS)** | **Active antagonist, `6.74 µM`** (69.6% eff., R²=0.964) | PubChem `AID 1645841` | `CYP2D6/2C9/3A7` inactive |
| **`HEK293` / `RD` cell cytotoxicity** | Inconclusive `20.6–29.1 µM` / `CC50 = 26.35 ± 6.09 µM` | `AID 1296008` / `PMC11542593` | Moderate cytotoxicity at µM |
| **`15-PGDH` (`CHEMBL1293255`)** | **Untested experimentally** (`−9.811 kcal/mol`) | Docking only (`0` wet-lab rows) | Implied `64` / `122 nM` |

---

## 5. Quantitative Human Oral PK, Free-Concentration Math & Delivery
Primary human PK derives from the Phase I Pfizer trial **`NCT00982267` (`PMID:20605934`, Fiedler et al. 2011, `n = 77`)** and Phase I docetaxel combination (`PMID:21439816`, `n = 24`). **Data gap noted:** Exact numeric `Cmax`, `AUC`, `Tmax`, `Vd`, human `fu`, and IV/PO mass-balance `%F` from `PMID:20605934` are **not in the PubMed abstract** (publisher PDF returned HTTP 403).

| PK Parameter | SU014813 (Observed / Reported) | Sunitinib (`CHEMBL535`, FDA Label) | Audit Notes |
| :--- | :--- | :--- | :--- |
| Clinical Dose / Regimen | **100 mg/day CDD MTD**; 200 mg/day 4/1 MTD; 50 mg/day + docetaxel | 50 mg/day (4 wks on / 2 wks off) | `NCT00982267` / `NCT00322517` (100 mg QD × 6 × 21d) |
| Oral Bioavailability (`%F`) | **`~40%`** *(secondary citation only)* | Not stated on label (`Tmax 6–12 h`, no food effect) | Quoted in `PMID:42363820` citing `PMID:16891463`/`20605934`; unverified in primary human IV/PO |
| Plasma Half-Life (`t1/2`) | **`9–34 h`** (mean terminal; steady state Day 8) | `40–60 h` parent; `80–110 h` active metabolite | Generally dose-proportional PK (`PMID:20605934`) |
| Metabolism / Active Metabolite | Claimed *"no detectable active metabolites"* *(secondary)* | CYP3A4 → active metabolite (23–37% of AUC); 61% feces / 16% urine | Unverified primary mass-balance; **SU014813 inhibits CYP3A4 (`6.74 µM`, `AID 1645841`)** |
| Plasma Protein Binding (`fu`) | **Not publicly disclosed** | `95%` bound (**`fu = 0.05`**); metabolite `90%` | Sensitivity modeled across `fu = 0.05–0.20` |
| Target Total Plasma Conc. | **`>100 ng/mL` (`>226 nM`)** ≥12 h at ≥100 mg/d; `100–200 ng/mL` (`226–452 nM`) in vivo RTK PD | `63–101 ng/mL` combined steady-state (14d) | `MW = 442.49` |
| BBB / CNS Penetration | **Predicted low** (unmeasured in humans) | Poor/efflux-limited (typical for class) | `TPSA = 107 Å²`, `HBD = 4`, `LogD7.4 = 2.22` |

### Free-Concentration (`Cmax,u`) vs Affinity & Target Occupancy Math
Using human target exposure of **`100–200 ng/mL` (`226–452 nM` total)** and docking-implied 15-PGDH `Kd(310 K) = 122.1 nM` (`Kd(298 K) = 64.3 nM`):
- **At sunitinib-like `fu = 0.05` (base case):**
  - `100 ng/mL`: **`Cmax,u = 11.3 nM`** → `Cmax,u / Kd(310 K) = 0.09` (**`8.5%` 15-PGDH occupancy**), vs **`PDGFRB = 97.5%`**, **`VEGFR2 = 83.1%`**.
  - `200 ng/mL`: **`Cmax,u = 22.6 nM`** → `Cmax,u / Kd(310 K) = 0.19` (**`15.6%` 15-PGDH occupancy**), vs **`PDGFRB = 98.7%`**, **`VEGFR2 = 90.8%`**.
- **Sensitivity (optimistic `fu = 0.10–0.20`):**
  - `100 ng/mL`: `Cmax,u = 22.6–45.2 nM` → **`15.6–27.0%` 15-PGDH occupancy** (`98.7–99.4%` `PDGFRB`).
  - `200 ng/mL`: `Cmax,u = 45.2–90.4 nM` → **`27.0–42.5%` 15-PGDH occupancy** (`99.4–99.7%` `PDGFRB`).
- **Gut CYP3A4 DDI Risk:** Nominal `Igut` for a 100 mg oral dose in 250 mL is `904 µM` (`134×` CYP3A4 `6.74 µM` potency); even capped at pH 7.4 equilibrium solubility (`22.4 µM`), **`Csat / IC50_CYP3A4 = 3.3×`**, signaling potential intestinal CYP3A4 inhibition (and higher if protonated in acidic GI fluid). Delivery formulations (phytosome/liposomal/sublingual) **cannot rescue** an intrinsically inverted systemic selectivity ratio.

---

## 6. Clinical Safety, Development Status & Disqualification Rationale
| Safety Domain | SU014813 Clinical / Preclinical Evidence | Sunitinib (`CHEMBL535`) Class Benchmark (OpenFDA) |
| :--- | :--- | :--- |
| **Phase 1/2 Trial Status** | `NCT00982267` (Ph1, `n=77`, 2003–2011, published); **`NCT00322517` (Ph2 MBC, `n=90`, 2006–2009, `hasResults: False`, unpublished)**; **no Phase 3**, discontinued | FDA-approved 2006 (RCC, GIST, pNET); `oral = True` |
| **Common / DLT Toxicities** | Fatigue **64%**, diarrhea **61%**, nausea **44%**, anorexia **43%**, vomiting **42%** (`PMID:20605934`); +docetaxel DLTs: **prolonged neutropenia, febrile neutropenia, fatigue, diarrhea**; rash, **hypertension**, **hair discoloration** (`PMID:21439816`) | Myelosuppression, fatigue, GI toxicity, hypertension, thyroid dysfunction, skin/hair depigmentation |
| **Hepatotoxicity / DILI** | Not quantified in abstract; class risk unexcluded | **FDA Black Box Warning: Severe / fatal hepatotoxicity**; LFT monitoring required |
| **Cardiotoxicity / QT / hERG** | No hERG data in ChEMBL/PubChem; in vitro hiPSC-CM beating assay **no effect at 3 µM** (`PMC5837613`, counter-evidence), but anti-VEGFR/PDGFR hypertension occurred clinically | **Heart failure, cardiomyopathy, MI, LVEF drop (incl. fatal); QT prolongation & Torsades de Pointes** |
| **Wound Healing / Tissue Repair** | Anti-angiogenic VEGFR/PDGFR blockade directly **opposes** 15-PGDH pro-regenerative biology | **Impaired wound healing**, hemorrhage/perforation (fatal), **osteonecrosis of the jaw** |
| **Non-Canonical Degrader Risk** | **WDR12 degradation** (`DC50 = 7.13 µM`, `PMID:42363820`) disrupts essential ribosome-biogenesis/PeBoW complex + CD276 immune checkpoint | Not reported |

**Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`**. Even low-dose pulse regimens cannot avoid `PDGFRB`/`FLT3`/`KIT`/`VEGFR2` engagement before any putative 15-PGDH inhibition begins, and chronic anti-angiogenic/myelosuppressive exposure in aging adults is medically unacceptable.

---

## 7. Commercial, Regulatory & OTC Access
- **Regulatory Status:** **Not FDA/EMA-approved**, **not OTC**, **not a generic**, and **no active clinical trials** (`OpenFDA`: 404/not found; `ClinicalTrials.gov`: 2 completed Pfizer trials, none since 2011).
- **Lab Vendor Availability:** Research-grade chemical reagent only (typically listed under non-stereospecified `CAS 627908-92-3`), e.g., **MedChemExpress (`HY-10501B`)**, **Selleckchem (`S0504`)**, **MedKoo**, **ChemScene (`CS-1159`)**, and NCI **`NSC-800936`**. Confirm `(S,Z)` stereochemical purity (`452105-23-6`) if ever used strictly as a negative-control kinase comparator.

## 8. Key Verified References & Identifiers
- **Primary SU014813 Papers & Trials:** `PMID:16891463` (Patyna 2006 *MCT*), `PMID:20605934` (Fiedler 2011 *Ann Oncol*, `NCT00982267`), `PMID:21439816` (de Jonge 2011 *EJC*), `PMID:22072801` (Hu-Lowe 2011 *MCT*), `NCT00322517` (Ph2 MBC, unpublished), `PMID:42363820` (`PMC13337114`, Pan 2026 *Adv Sci*).
- **Selectivity / DMPK / Tox Databases:** `PMID:18183025` (`CHEMBL1150977`), `PMID:22037378` (`CHEMBL1908390`), `PMID:29191878` (`CHEMBL3991601`), `PMID:21429632` (`CHEMBL1782045`), `CHEMBL3301361`, `PMC5837613`, `PMC11542593`, `PMC13373645`, `AID 1645841`, `AID 1296008`, OpenFDA Sunitinib Label (`CHEMBL535`).
- **15-PGDH Benchmarks:** `UniProt P15428`, `CHEMBL1293255`, `CHEMBL4061483` (SW033291), `PMID:26068857`, `PMID:33303683`, `PMID:37820010`, `PMID:41308124`, `PMID:42228536`, `PDB:2GDZ`/`8CVN`/`8CWL`/`8FD8`/`9PFL`/`9PFM`/`12YV`.