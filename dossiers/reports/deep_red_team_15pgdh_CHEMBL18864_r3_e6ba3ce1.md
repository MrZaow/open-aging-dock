<!-- task_key=deep_red_team:15pgdh_CHEMBL18864:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL18864` (`CHEMBL18864`)

**Verdict:** `DOWNGRADE_RISK` (reversing Round 2 `PROMISING_NOVEL`)  
**Target:** Human 15-hydroxyprostaglandin dehydrogenase `[NAD(+)]` (15-PGDH / *HPGD*, `CHEMBL1293255`, `UniProt P15428`)  
**Compound:** `CHEMBL18864` | PubChem `CID 9948371` | `SCHEMBL9212940` | `BDBM50013523` | Nikkaji `J271.769G` | InChIKey `ASTFJODCVHJWJI-UHFFFAOYSA-N` | IUPAC: `2-[[3-(2H-tetrazol-5-yl)phenoxy]methyl]quinoline` | CAS: none listed in PubChem  
**SMILES:** `c1cc(OCc2ccc3ccccc3n2)cc(-c2nn[nH]n2)c1` | **Formula / MW:** `C17H13N5O`, `303.32 Da` (exact mass `303.1120`)  
**Computational Profile (Unvalidated In Silico):** Consensus docking `-10.027 kcal/mol`; MD `STABLE_BINDER` (RMSD `1.23 Å`, interaction `-35.8 kcal/mol`); max Tanimoto to known 15-PGDH ligands `0.2029`; residues `GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD301_A, PHE185_A, SER138_A, SER248_A, THR246_A`.  
**Clinical / Experimental 15-PGDH Status:** **0** of `26,086` ChEMBL `CHEMBL1293255` activity records; **0** PubMed hits linking `CHEMBL18864`/`CID 9948371` to 15-PGDH; **0** ClinicalTrials.gov records.

---

## 1. Executive Summary & Overturn of Prior Review

The prior review rated `CHEMBL18864` as `PROMISING_NOVEL` (*"clean STABLE_BINDER ... with safe CysLT1 (Ki 115 nM)"*). Multi-source verification across ChEMBL, PubChem PUG-View, EuropePMC, PubMed, OpenFDA, and ClinicalTrials.gov **refutes that risk framing**:

1. **Zero Experimental Target Validation:** `CHEMBL18864` has **0/26,086** ChEMBL bioactivities on 15-PGDH (`CHEMBL1293255`). Public qHTS tetrazoles tested against `CHEMBL1293255` (`CHEMBL1201862`) show only weak potency (`707.9 nM` for `CHEMBL1446149`, mostly `15.8–31.6 µM`), whereas top benchmark thiazolidinediones (`CHEMBL1156934`, `PMID:20122835`, DOI `10.1016/j.bmc.2010.01.016`) reach `31–60 nM` (`CHEMBL590265`) and `SW033291` (`CID 3337839`) achieves `Ki = 0.1 nM` (`PMID:28398755`). Notably, the docking pose lacks explicit contact with catalytic **`TYR151`** (`PMID:16828555`, `PMID:29414038`, `PMID:34641449`).
2. **`CysLT1 Ki = 115 nM` Is Primary Pharmacology, Not "Safe":** `115 nM` (`pChEMBL 6.94`, `LE = 0.41 kcal/mol/HA`) is potent ligand-efficient receptor antagonism. Across all `15` other ChEMBL analogs at `>= 0.70` Tanimoto (`16` total including parent), **`13/14` measured analogs are more potent** (`Ki = 2.2–85 nM`, up to **52× stronger**), with **zero** non-CysLT off-target data in ChEMBL.
3. **New Matched-Pair Peroxisomal / PPAR & Metabolic Liabilities:** **`RG 7152`** (`CID 129968`), the direct `-O(CH2)3-` homolog from the **exact same medicinal chemistry report** (`PMID:2157009`), induces hepatic peroxisomal β-oxidation and PBE in mice, rats, guinea pigs, and monkeys (`PMID:7982537`), mirroring the rodent hepatocarcinogen `LY171883` (`CID 3969`, `PMID:3840108`, `PMID:8313527`). Patent `US-6635655-B1` / `US-RE40558-E` (Aventis/Sanofi) explicitly links `CHEMBL18864` and `CHEMBL19136` to **PPAR ligand binding**. The clinical sibling **`RG 12525`** (`CID 129044`) exhibits `>99.9%` human plasma protein binding, `CYP3A4 Ki = 0.5 µM` (`PMID:11269571`), and **human/monkey-specific tetrazole N2-glucuronidation** via `UGT1A1/1A3` (`PMID:11181497`).
4. **FTO Is Nuanced (Not `PATENT_BLOCK`, Not Clean):** All compound-level patents covering `CHEMBL18864` (`CID 9948371`) are **expired** (Rorer `1986–1987` LTD4 filings; Aventis/Sanofi `2000` PPAR filing). Thus **composition-of-matter (CoM) is unpatentable** (public domain, weak sponsor moat), while **broad active 15-PGDH method-of-use patents** held by Case Western Reserve / UT / UK and Stanford (`EP-3295940-B1`, `EP-3267995-B1`, `EP-3057973-B1`, `EP-4106748-A1`, `EP-4232026-A1`, `EP-4419658-A1`) create **substantial indication-level FTO overhang** requiring formal claim-scope counsel before any muscle/aging/fibrosis/renal program.

---

## 2. Patent, Prior-Art & Freedom-to-Operate (FTO) Audit

PubChem records **23** patent cross-references for `CID 9948371` (`CHEMBL18864`) and **18** overlapping cross-references for sibling `CHEMBL19136` (`CID 9948863`). Representative family members verified via PubChem PUG-View and EuropePMC:

| Patent / Pub. No. | Assignee (Origin) | Priority / Filing | Grant / Pub. | Subject Matter & Link to Candidate | Est. Status (Dec 2026) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`US-4839369-A`** (fam. `EP-0200101-A2`) | Rorer Pharmaceutical Corp (US) | `1985-04-16` / `1986-03-13` | `1989-06-13` | Aryl/heteroaryl ethers for hypersensitivity (`CID 9948371` xref) | **Expired** (~2006) — blocks CoM novelty |
| **`US-4874769-A`** (`WO-1987005510-A1`, `EP-0260305-A1`) | Rorer Pharmaceutical Corp (US) | `1985-04-16` / `1987-03-11` | `1989-10-17` | **Quinolinyl ether/thioether tetrazoles** (LTD4/5-LO; `CID 9948371` xref) | **Expired** (~2006–2007) — blocks CoM novelty |
| **`EP-0375452-B1` / `EP-0385662-B1`** | Girodeau / Crawley et al. | `1988–1989` / `1989–1990` | `1990+` | Cycloalkane derivatives / 5-LO heterocycles (`CID 9948371` xref) | **Expired** (~2009–2010) |
| **`US-6635655-B1`** & reissue **`US-RE40558-E`** | Aventis Pharma GmbH / Sanofi Aventis (DE) | `1999-04-28` / `2000-09-14` (RE `2005-10-20`) | `2003-10-21` (RE `2008-10-28`) | Di-aryl acid derivatives as **PPAR ligand receptor binders** (`CID 9948371`, `9948863` xref) | **Expired** (20-yr term `2020-09-14`; confirm PTA=0) |
| **`US-7705041-B2`** / `US-2011014250-A1` | L'Oréal (Michelet & Commo) | `2003` / `2005-08-12` | `2010` | 15-PGDH inhibitors (incl. tetrazole class) for **skin/hair pigmentation** | **Likely expired/narrow** (cosmetic only; check PTA) |
| **`EP-3295940-B1`** | Case Western Reserve / UT / Univ. Kentucky | `2012-04-16` / `2013-04-16` | `2026-06-10` | Modulating **15-PGDH activity** (broad mechanism/method family) | **Active** (~2033) — **Method FTO risk** |
| **`EP-3057973-B1`** | Case Western Reserve / UT | `2013-10-15` / `2014-10-15` | `2019-09-04` | **15-PGDH inhibitors for wound healing** | **Active** (~2034) — **Method FTO risk** |
| **`EP-3267995-B1`** | Case Western Reserve Univ. | `2015-03-08` / `2016-03-08` | `2025-10-08` | SDR/15-PGDH inhibitors for **treating fibrosis** | **Active** (~2036) — **Method FTO risk** |
| **`EP-4106748-A1`** | Case Western Reserve / Inje Univ. | `2020-02-21` / `2021-02-22` | `2022-12-28` | **15-PGDH inhibitors for renal injury** | **Pending/Active** (~2041) — **Method FTO risk** |
| **`EP-4232026-A1`** | Leland Stanford Junior Univ. (Blau/Palla) | `2020-10-23` / `2021-10-22` | `2023-08-30` | **15-PGDH inhibition for mitochondrial biogenesis/function** | **Pending/Active** (~2041) — **Direct aging FTO risk** |
| **`EP-4419658-A1`** | Leland Stanford Junior Univ. (Blau/Wang) | `2021-10-19` / `2022-10-19` | `2024-08-28` | **15-PGDH inhibition for neuromuscular junction (NMJ) aging** | **Pending/Active** (~2042) — **Direct aging FTO risk** |

**FTO Verdict:** No active patent claims `CHEMBL18864` composition-of-matter (`PATENT_BLOCK` not triggered on CoM), **but** 1986–1990 prior art (`US-4839369-A`, `US-4874769-A`, `PMID:2157009`, `PMID:2104935`) destroys CoM novelty, and **active broad 15-PGDH method patents** overhang virtually every major aging indication (muscle/NMJ, mitochondria, fibrosis, wounds, kidney). Commercial viability requires a **novel, scaffold-hopped CoM analog** plus FTO claim clearance against Case Western/Stanford estates.

---

## 3. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto) & Matched-Pair SAR

All `16` ChEMBL compounds at `>= 0.70` Tanimoto to `CHEMBL18864` (plus `79` at `>= 0.50`) belong to Rorer/Wyeth 1990 LTD4/CysLT1 series (`CHEMBL1124743`, `CHEMBL1124744`, `CHEMBL1124940`). **Target breakdown across the entire `>= 0.70` neighborhood:** `40× CHEMBL369` (*Cavia porcellus* in vivo/ex vivo), `14× CHEMBL5645` (CysLT1, `UniProt Q2NNR5`), `2× CHEMBL2094254` (mapped to *H. sapiens* CysLT group, **though assay `CHEMBL685586`/`AID 77996` is actually guinea pig lung parenchymal strip**, `PMID:2157009`). **Zero** kinase, GPCR panel, CYP, hERG, PPAR, or 15-PGDH entries exist.

| ChEMBL ID / Ref | Sim. (%) | MW / ALogP / QED | CysLT1 `Ki` (nM) | Functional `IC50` (nM) | In Vivo Oral Efficacy (Guinea Pig) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL18864`** (`CID 9948371`) | `100.0` | `303.3 / 2.99 / 0.63` | **`115.0`** (`pChEMBL 6.94`) | **`200.0`** (LTD4) | Anaphylaxis PO `ED50 = 145 mg/kg`; IG `13%` @ `3 mg/kg`, `<89%` @ `25 mg/kg`; ID `90%` @ `25 mg/kg` |
| `CHEMBL18833` | `89.6` | `409.5 / 4.57 / 0.42` | **`5.3`** (`8.28`) | `20.0` (LTC4) | Wheal PO `ED50 = 28 mg/kg` |
| `CHEMBL18564` | `85.7` | `409.5 / 4.57 / 0.42` | **`16.0`** (`7.80`) | ND | Anaphylaxis PO `83%` |
| `CHEMBL279770` | `84.0` | `407.5 / 4.78 / 0.42` | **`17.0`** (`7.77`) | `20.0` (LTC4) | Anaphylaxis PO `ED50 = 24 mg/kg` |
| `CHEMBL18381` | `82.4` | `405.5 / 5.16 / 0.39` | **`8.5`** (`8.07`) | `20.0` (LTC4) | Wheal PO `15%` |
| `CHEMBL18918` | `80.0` | `409.5 / 4.57 / 0.42` | **`2.2`** (`8.66`) | **`2.0`** (LTC4) | Wheal PO `ED50 = 2.0 mg/kg` (**52× parent**) |
| `CHEMBL418002` | `80.0` | `409.5 / 4.57 / 0.42` | **`10.0`** (`8.00`) | `12.0` (LTC4) | Wheal `6.5` / Anaphylaxis `10.0 mg/kg` PO |
| `CHEMBL276136` | `76.9` | `409.5 / 4.57 / 0.42` | **`2.9`** (`8.54`) | `14.0` (LTC4) | Anaphylaxis PO `-9%` |
| `CHEMBL81578` (*para*) | `76.6` | `303.3 / 2.99 / 0.63` | ND | ND | LTD4 bronchoconstriction `<28%` ID |
| `CHEMBL279849` | `74.5` | `439.5 / 4.58 / 0.38` | **`7.0`** (`8.15`) | `6.3` (LTC4) | Wheal PO `ED50 = 38 mg/kg` |
| `CHEMBL18589` | `73.2` | `439.5 / 4.58 / 0.38` | **`4.3`** (`8.37`) | `9.0` (LTC4) | Anaphylaxis PO `45%` |
| `CHEMBL18600` | `73.2` | `439.5 / 4.58 / 0.38` | **`10.0`** (`8.00`) | ND | ND |
| `CHEMBL18413` | `73.1` | `409.5 / 4.57 / 0.42` | API timeout | — | — |
| `CHEMBL18081` (`-OCH2-tet`) | `71.4` | `333.4 / 2.91 / 0.58` | **`85.0`** (`7.07`) | `140.0` (LTD4) | Anaphylaxis PO `67%` |
| `CHEMBL277831` | `70.7` | `439.5 / 4.58 / 0.38` | **`16.0`** (`7.80`) | `36.0` (LTC4) | Anaphylaxis PO `9%` |
| `CHEMBL18339` | `70.6` | `409.5 / 4.57 / 0.42` | **`31.0`** (`7.51`) | `44.0` (LTC4) | Wheal PO `ED50 = 8.0 mg/kg` |
| Sibling `CHEMBL19136` | `<0.70` | `317.4 / 2.92 / 0.61` | `275.0` (`6.56`) | `1000.0` (LTD4) | IG `90%` @ `25 mg/kg`, `4%` @ `3 mg/kg` (`PMID:2104935`) |
| Homolog **`RG 7152`** (`CID 129968`) | — | `361.4 / XLogP 3.6` | **`38 ± 6`** (`PMID:2157009`) | — | Anaphylactic death PO `ED50 = 16 mg/kg` |
| Clinical **`RG 12525`** (`CID 129044`) | — | `423.5 / XLogP 4.7` | **`3.0 ± 0.3`** (`PMID:2539543`) | `KB = 3 nM` | Anaphylactic death PO `ED50 = 2.2 mg/kg` |

*Key medicinal-chemistry takeaway:* `CHEMBL18864` is a **weakly-optimized, poorly orally active early lead** (`ED50 = 145 mg/kg` PO) sitting directly in the core of a **low-nanomolar CysLT1 pharmacophore**. Any lipophilic extension aimed at filling the hydrophobic 15-PGDH PGE2 channel risks driving CysLT1 potency into the **2–10 nM** regime while simultaneously elevating `ALogP` to `4.6–5.2` (worsening solubility, PPB, CYP, and hERG).

---

## 4. Physicochemistry, Structural Alerts & Assay-Interference Audit

- **Automated alerts:** ChEMBL `compound_structural_alerts = []` (`0` alerts), matching prior `PAINS = 0`.
- **Unflagged Medicinal Chemistry Liabilities:**
  - **Extreme planarity (`Fsp3 = 1/17 = 0.059`):** `16` aromatic sp² carbons + `1` benzylic `-CH2-`, **`4` aromatic rings**, `TPSA = 76.58 Å²`, `HBD = 1`, `HBA = 5`, `RotB = 4`. High flatness creates risks of **crystal-packing insolubility**, **colloidal aggregation** at `>= 10 µM` in detergent-free 15-PGDH biochemical assays, **π-stacking/CYP promiscuity**, and fluorescence interference.
  - **Tetrazole Metabolic & Toxicity Flags:** While aryl-tetrazoles avoid acyl glucuronides, **`RG 12525` forms a dominant tetrazole N2-glucuronide in humans and monkeys via `UGT1A1/1A3`** (`Km = 16.6–21.1 µM`, low in rat → major rodent-to-human species gap; `PMID:11181497`). Furthermore, replacing a carboxylate with a **tetrazole bioisostere in diclofenac analogs induced strong hepatocyte cytotoxicity** in cryopreserved human hepatocytes (`PMID:33376898`). Note also `UGT1A1` competition risk (hyperbilirubinemia).
  - **Quinoline Ring Oxidation:** Unsubstituted quinolin-2-ylmethoxy ethers can undergo hepatic **N-oxidation, aldehyde/quinoline-2-one formation, and O-debenzylation** (yielding quinoline-2-carbaldehyde / phenolic metabolites) — uncharacterized in public data for `CHEMBL18864`.
  - **PPAR / Peroxisome Proliferator Risk:** Direct homolog **`RG 7152`** (`-O(CH2)3-tetrazole`) caused significant hepatic peroxisomal β-oxidation/PBE induction in rats, mice, guinea pigs, and monkeys (`PMID:7982537`), and `US-6635655-B1` / `US-RE40558-E` place `CHEMBL18864` in a PPAR-binding claim family. Note `LY171883` (`CID 3969`) induced rodent hepatomegaly and proliferative lesions with H-ras codon 61 activation (`PMID:3840108`, `PMID:8313527`).

---

## 5. PK, Unbound `Cmax` (`Cmax,u`) Selectivity Math & Safety / Liability Matrix

**Human PK Class Benchmarks (No human PK exists for `CHEMBL18864`):**
- **Montelukast (`CID 5281040`, FDA label & `PMID:8692739`):** `10 mg` PO → `Cmax = 385 ng/mL` (males, `656.8 nM`) / `350 ng/mL` (females, `597.1 nM`); **`>99%` PPB (`fu < 0.01`) → `Cmax,u < 6.0–6.6 nM`**; `F = 58–66%`, `Vss = 9.6–10.5 L`, `t1/2 = 4.4–5.1 h`, biliary excretion, **CYP2C8-mediated** clearance. **FDA Boxed Warning:** serious neuropsychiatric events.
- **Zafirlukast (`CID 5717`, FDA label & `PMID:11888331`):** `20–40 mg` BID; **`>99%` PPB**, `t1/2 = 10 h`, **CYP2C9** clearance, inhibits **CYP2C9 & CYP3A4** near clinical total concentrations (warfarin DDI). **FDA Warning:** **life-threatening hepatic failure**.
- **`RG 12525` (`CID 129044`, direct quinolinylmethoxy-tetrazole sibling, `PMID:8154635`, `PMID:11181497`, `PMID:11269571`):** Dosed `25–200 mg` PO (asthma) and `100–600 mg qd` (T2D); **`>99.9%` PPB (`fu < 0.001`)**, `CYP3A4 Ki = 0.5 µM` (in vivo midazolam AUC ratio `98.4–110.6%` due to extreme PPB), UGT1A1/1A3 N2-glucuronidation.

**Quantitative Unbound-Concentration Scenario Math for `CHEMBL18864` (`MW 303.32`, `CysLT1 Ki = 115 nM`):**

| Hypothetical 15-PGDH Potency / Target Occupancy | Req. `Cmax,u` (nM) | `Cmax,u / Ki(CysLT1)` | Est. CysLT1 Occ. | Req. `Cmax,total` @ `fu = 0.01` (`99%` PPB) | Req. `Cmax,total` @ `fu = 0.001` (`99.9%` PPB) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Ultra-optimistic `IC50 = 10 nM` (`LE 0.48`, 50% occ.) | `10` | `0.09×` | `8.0%` | `1.0 µM` (`0.30 µg/mL`) | `10.0 µM` (`3.03 µg/mL`) |
| Best-case hit `IC50 = 100 nM` (`LE 0.42`, 50% occ.) | `100` | **`0.87×`** | **`46.5%`** | `10.0 µM` (`3.03 µg/mL`) | `100.0 µM` (`30.33 µg/mL`) |
| Realistic hit `IC50 = 1,000 nM` (`LE 0.36`, 50% occ.) | `1,000` | **`8.70×`** | **`89.7%`** | `100.0 µM` (`30.33 µg/mL`) | `1,000 µM` (`303 µg/mL`) |
| Realistic hit `IC50 = 1,000 nM` (`4×`, 80% occ.) | `4,000` | **`34.78×`** | **`97.2%`** | **`400.0 µM` (`121.3 µg/mL`)** | **`4,000 µM` (`1.21 mg/mL`)** |
| Weak qHTS-like `IC50 = 10,000 nM` (`LE 0.30`, 50% occ.) | `10,000` | **`86.96×`** | **`98.9%`** | `1,000 µM` (`303.3 µg/mL`) | `10,000 µM` (`3.03 mg/mL`) |

*Bottom line:* Unless `CHEMBL18864` achieves an extraordinarily unlikely **low-single-digit nanomolar `IC50` (`<= 1–3 nM`)** on 15-PGDH, any efficacious unbound exposure produces **47–99% CysLT1 blockade** and demands **10–4,000 µM total plasma exposure** — guaranteeing severe DDI/DILI/hERG liability. Note also that `CHEMBL18864` showed `ED50 = 145 mg/kg` PO in guinea pigs (vs `RG 12525` `2.2 mg/kg`), consistent with poor oral PK/first-pass clearance.

### Structured FTO & Liability Table

| Risk Domain | Rating | Evidence & Verified Citations | Required Gate / Counter-Screen |
| :--- | :---: | :--- | :--- |
| **Target Validation (15-PGDH)** | **CRITICAL** | `0/26,086` ChEMBL records (`CHEMBL1293255`); docking lacks `TYR151` (`PMID:34641449`, `16828555`); qHTS tetrazoles weak (`0.7–31.6 µM`) | Detergent-titrated (`0.01%` Triton X-100) rh15-PGDH `IC50`/`Ki`, DLS aggregation, SPR/ITC (`NAD+` + `PGE2` competitiveness) |
| **Primary Off-Target (`CysLT1/2`)** | **HIGH** | Parent `Ki = 115 nM`, `LE = 0.41`; `13/14` `sim>=0.70` analogs `Ki = 2.2–85 nM`; no *H. sapiens* binding data (`PMID:2157009`) | Human `CYSLTR1` (`Q9Y271`) & `CYSLTR2` (`Q9NS75`) radioligand + functional `IC50`; target `>=30–100×` free-exposure selectivity |
| **PPAR / Peroxisome Proliferation** | **HIGH** | Homolog `RG 7152` induces PBE/β-oxidation (`PMID:7982537`); `US-6635655-B1` / `US-RE40558-E` PPAR patent; `LY171883` tumors (`PMID:8313527`) | Human/rodent **PPARα/γ/δ** transactivation + primary hepatocyte peroxisomal β-oxidation & `ACOX1` |
| **DILI / Reactive Metabolites / UGT** | **HIGH** | Zafirlukast liver failure (`PMID:11888331`); tetrazole diclofenac hepatotoxicity (`PMID:33376898`); `RG 12525` `UGT1A1/1A3` N2-glucuronide (`PMID:11181497`) | Cryopreserved human + monkey + rat hepatocyte cytotoxicity, **MetID** (GSH trapping, N2-glucuronide, quinoline N-oxide/epoxide), `BSEP` |
| **CYP / DDI** | **MOD-HIGH** | `RG 12525` `CYP3A4 Ki = 0.5 µM` (`PMID:11269571`); zafirlukast `CYP2C9/3A4`; montelukast `CYP2C8` | Human CYP1A2/2C8/2C9/2C19/2D6/3A4 `IC50` + TDI, `UGT1A1` inhibition |
| **hERG / QT / Genotox (AMES)** | **UNASSESSED** | **0** public hERG, Nav/Cav, QT, or AMES data; low-`Fsp3` (`0.059`) planar heteroaromatic (`4` rings) + quinoline core | Patch-clamp **hERG** (target `IC50 > 30× Cmax,u`), `Mini-AMES ± S9`, micronucleus (4-ring flatness) |
| **CNS / Neuropsychiatric** | **MODERATE** | Montelukast FDA **Boxed Warning** (mechanism unclear; rat brain entry); anionic tetrazole should limit BBB, but neutral fraction exists | `MDCK-MDR1` efflux & rat `Kp,uu`; avoid CNS-penetrant analogs unless BBB-specific target (`PMID:40397680`) |
| **On-Target 15-PGDH Chronic Safety** | **HIGH** | *HPGD* loss causes **PHO** (clubbing, periostosis, `PMID:20406614`, `37705574`); tumor suppressor in CRC (`PMID:30931980`, `32814764`), HCC (`PMID:37500770`), ESCC (`PMID:41039452`) | **Pulse/intermittent or local dosing only** (e.g., OA intra-articular, `PMID:41308124`); avoid chronic systemic exposure in cancer-risk cohorts |
| **FTO / IP** | **MOD-HIGH** | CoM **expired** (`US-4839369-A`, `US-4874769-A`, `US-6635655-B1`); **active Case/Stanford 15-PGDH method IP** (`EP-3295940-B1`, `EP-3267995-B1`, `EP-4232026-A1`, `EP-4419658-A1`) | Formal US/EP claim-scope FTO opinion; redesign novel CoM scaffold if biochemical hit confirmed |

---

## 6. Chronic vs. Pulse Feasibility & Go/No-Go Plan

Given `HPGD`'s tumor-suppressor biology in colon, liver, and esophagus (`PMID:30931980`, `PMID:37500770`, `PMID:41039452`) and germline PHO syndrome (`PMID:20406614`, `PMID:37705574`), **chronic continuous systemic 15-PGDH inhibition is contraindicated for general geroprotection**. Translation—if any validated inhibitor emerges—should target **pulsed/short-course** (acute hematopoietic/renal/tissue repair, `PMID:26068857`, `PMID:40608981`) or **localized** dosing (osteoarthritis cartilage, `PMID:41308124`) rather than chronic oral dosing. **Go/No-Go Gate 1 (cheap kill experiment):** Run detergent-controlled rh15-PGDH biochemical `IC50` (with `SW033291` positive control) alongside human `CYSLTR1` `Ki` and `PPARα/γ` reporter. **Kill** `CHEMBL18864` immediately if `15-PGDH IC50 > 100 nM`, if `CYSLTR1/15-PGDH` selectivity `< 30×`, or if `PPARα` activation appears `< 10 µM`.