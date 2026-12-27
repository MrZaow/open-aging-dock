<!-- task_key=deep_red_team:cd38_CHEMBL59397:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL59397` (`cd38_CHEMBL59397`)

**Verdict:** `DOWNGRADE_RISK` | **Target:** Human CD38 (`CHEMBL4660`, UniProt `P28907`) | **Review Round:** 3  
**Identity:** `4-[4-(2-oxo-3,4-dihydroquinolin-1-yl)piperidine-1-carbonyl]benzamide` | `CID 14969530` | `SCHEMBL27302473` | `BDBM50045159` | `InChIKey`: `DKQSFOJXTNEPGS-UHFFFAOYSA-N` | `C22H23N3O3`  
**SMILES:** `NC(=O)c1ccc(C(=O)N2CCC(N3C(=O)CCc4ccccc43)CC2)cc1`  
**Prior Round:** `PROMISING_NOVEL` (Consensus `-10.579 kcal/mol`, MD `STABLE_BINDER`, RMSD `2.114 Å`, `E_int = -24.71 kcal/mol`, `QED 0.89`, `ALogP 2.37`, `max_tanimoto 0.1875`).

---

## Executive Summary & Red-Team Thesis

`CHEMBL59397` is **not blocked by active composition-of-matter (CoM) patents**—its sole compound-level patent link (`CN-1036394-C`) belongs to Otsuka's expired 1989–1990 `OPC-21268` vasopressin V1 antagonist family. However, deep red-teaming **downgrades `CHEMBL59397` from `PROMISING_NOVEL` to `DOWNGRADE_RISK`** on four convergent grounds:

1. **Zero experimental CD38 potency & holo-cofactor docking artifact:** Neither `CHEMBL59397` nor any of its 79 core analogs has experimental CD38 data. All 9 reported binding contacts map 1-for-1 onto PDB `4XJT` chain A (`41Z` + co-crystallized `NA7402_A`, a high-B-factor `2'-phospho-ADPR` fragment), omitting catalytic nucleophile `Glu226` (`P28907`).
2. **Lack of the dominant modern CD38 warhead mechanism:** Every potent (`Ki/IC50 < 10 nM`), in vivo-active small-molecule CD38 inhibitor class (`78c`, `MK-0159`, `CHEMBL5410644`, `CVN14`, `A-8531`) forms a **covalent base-exchange ADPR adduct** via a nucleophilic heteroaromatic nitrogen (`thiazole`, `pyrazole`, `imidazole`). `CHEMBL59397` has **zero basic or nucleophilic ring nitrogens** and can bind only non-covalently.
3. **Privileged GPCR/CNS core liabilities:** While `CHEMBL59397` itself shows weak rat V1a activity (`IC50 = 11 µM`, `CHEMBL1126733`) and species translation likely softens human V1a risk (`OPC-21268` is ~440–1,600× weaker at human vs rat V1a), its `1-(piperidin-4-yl)-3,4-dihydroquinolin-2(1H)-one` core (`n = 79` ChEMBL analogs) exhibits nanomolar **oxytocin (`OTR`), `μ-/κ-opioid`, `NOP`, `Cathepsin S`, `α1A-adrenergic`**, and **`5-HT2B` (`Ki = 500 nM`, valvulopathy flag)** affinities.
4. **Total safety/PK data vacuum & NCE IP loss:** Zero `hERG`, `CYP`, `AMES`, `DILI`, `QT`, `fu`, or rodent/human PK measurements exist across all 79 core analogs, and prior-art status precludes NCE CoM patent protection.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

| Domain | Identifier / Source | Assignee / Priority | Status (as of 2026) | Red-Team FTO Assessment |
| :--- | :--- | :--- | :--- | :--- |
| **Exact compound** | `CN-1036394-C` (PubChem `CID 14969530` xref; `SCHEMBL27302473`) | Quinolone vasopressin antagonists (Otsuka family; priority `1989-02-10`, filed `1990-02-10`, granted `1997-11-12`) | **Expired** (`2005-02-10` in CN record) | **Open FTO**, but establishes 1989/1990 prior art barring NCE CoM claims on `CHEMBL59397`. |
| **Sister analog family** | `EP-0382185-A2/B1`, `DE-69009785-T2`, `CN-1046529-A`, `US-5225402-A`, `US-5356904-A`, `US-5436254-A`, `US-5652247-A` | Otsuka `1-(4-piperidyl)-3,4-dihydro-2(1H)-quinolinone` series (exemplified on `CHEMBL59567`, `CHEMBL60736`, `CHEMBL293863`) | **Expired** (1989/1990 priority; pre-URAA terms lapsed by mid-2010s) | **Open FTO** for practicing unsubstituted core; check national SPCs (none expected >35 yr post-priority). |
| **Academic prior art** | `CHEMBL1126733` (`PMID:8393113`, `DOI:10.1021/jm00066a010`, *J Med Chem* 1993) | Ogawa et al. (Otsuka) | Public domain | Anticipates `CHEMBL59397` as a disclosed chemical entity (novelty bar for CoM). |
| **Active CD38 competitor IP** | `US-20230025807-A1`, `WO-2021087087-A1` (`MK-0159`, `CID 156339417`) | Active CD38 inhibitor patent estate | **Active / Pending** | Distinct scaffold (`pyrrolo[2,3-b]pyridine` + `1,3-thiazole`). **No CoM overlap**, but watch broad CD38 *method-of-use* claims (aging/myopathy/I-R). |
| **CD38 exact search** | Google Patents query `DKQSFOJXTNEPGS` | — | `0` hits | No compound-specific CD38/aging filings found. (Note: Google Patents XHR returned 503 during extended family queries; run formal EPO/WIPO Markush search pre-IND.) |

**Commercial Verdict:** **No `PATENT_BLOCK`**, but **weak investability**. Any IP protection would require **novel scaffold-hopped analogs** (not `CHEMBL59397` itself) or narrow formulation/aging method-of-use claims, where the field is already crowded (`PMID:42033923`, 2026 review). Note also `OPC-21268` (`CID 114904`) has 665 patent xrefs (secondary uses/combinations/formulations), underscoring the need to verify **no overlapping method-of-use claims** if pursued for aging/vascular indications.

---

## 2. Structural & Mechanistic Red-Team (Why the Docking Score May Be Inflated)

### 2.1 Physicochemical Profile & Structural Alerts (Verified)

| Property | `CHEMBL59397` | `78c` (`CHEMBL3426034`) | `MK-0159` (`CID 156339417`) | `CHEMBL5410644` |
| :--- | :--- | :--- | :--- | :--- |
| **Formula / MW** | `C22H23N3O3` / `377.44` | `C22H27N3O3S` / `413.54` | `C20H24N4O3S` / `400.5` | `C14H10FN5O` / `283.27` |
| **ALogP / XLogP** | `2.37` / `1.8` | `4.05` / — | — / `2.4` | `2.05` / — |
| **TPSA (Å²) / HBD / HBA** | `83.71` / `1` / `3` | `65.38` / `1` / `7` | `117` / — / — | `72.70` / `1` / `5` |
| **RTB / QED / `Fsp3`** | `3` / `0.89` / `0.32` (7/22) | `7` / `0.59` / — | — | `3` / `0.80` / — |
| **Basic amine (`pKa > 5`)** | **0 (neutral)** | Weak (`thiazole`/`aniline`) | Weak (`thiazole`/`azaindole`) | Weak (`imidazole`) |
| **CD38 Potency** | **Not tested** | `Ki = 0.3 nM`, `IC50 = 7.3 nM` (h), `1.9 nM` (m) | `IC50 = 3 nM` (m) | `IC50 = 0.3 nM` (h, ε-NAD) |
| **Mechanism** | Assumed **non-covalent** | **ADPR covalent adduct** (`PDB 8D0M`) | Likely **thiazole-ADPR adduct** | **Imidazole** warhead (`PMID:37696000`) |

* **Structural alerts:** `PAINS = 0` (consistent with prior review). Manual functional-group audit identifies **zero Michael acceptors, hydrazines, nitroaromatics, or anilines** (contrast `CHEMBL64520` aniline and `CHEMBL61688` nitro analog in `CHEMBL1126733`). Two metabolic soft spots remain:
  1. **Primary aryl carboxamide (`-CONH2`)** hydrolysis by amidases/carboxylesterases → carboxylic acid **`CHEMBL59567`** (`MW 378.43`, `ALogP 2.97`, inactive at V1a `>100 µM`), introducing potential **acyl-glucuronide** formation (idiosyncratic DILI alert) and disrupting neutral H-bonding.
  2. **3,4-Dihydroquinolin-2(1H)-one lactam/piperidine ring** oxidative metabolism (CYP-mediated α-hydroxylation / N-dealkylation / *N*-acetylhemiaminal-like intermediates documented for `OPC-21268` in `CHEMBL1126531`).
* **Assay-interference risk:** **Low-to-moderate.** Non-chromophoric, `ALogP 2.37`, neutral molecule with `Fsp3 = 0.32` (low fluorescence-quenching or redox-cycling risk), though `4-benzamide` piperidines can still form **colloidal aggregates** above `10–30 µM`—detergent (`0.01% Triton X-100`) counter-screening is mandatory.

### 2.2 Critical PDB `4XJT` / `NA7402_A` Artifact & Adduct-Mechanism Gap

Direct inspection of PDB **`4XJT`** (`PMID:26267483`, `4-[(2,6-dimethylbenzyl)amino]-2-methylquinoline-8-carboxamide`, ligand `41Z`) confirms an **exact 9/9 match** to the candidate's contact list:
* `4XJT` `41Z` (≤4.5 Å, chain A): `ASP155_A, ASP156_A, GLU146_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, SER220_A, SER224_A, THR221_A, TRP125_A, TRP189_A, VAL185_A, VAL225_A`.
* **`NA7402_A` is NOT a metal ion:** it is co-crystallized **`NA7` (residue 402, chain A, `C15H24N5O16P3`, `2'-phospho-ADPR`)** carrying a high crystallographic B-factor (**`PA = 97.97 Å²`**).
* **Catalytic nucleophile `Glu226` (UniProt `P28907`) is absent** from `CHEMBL59397`'s contacts. Docking energy (`-10.579 kcal/mol`) and MD stabilization (`-24.71 kcal/mol`) therefore likely depend on bridging contacts to the static `NA7` triphosphate—which does not mirror dynamic physiological `NAD+` hydrolysis or `cADPR` cyclization.
* **Warhead mismatch with 2022–2026 X-ray benchmarks:** Modern sub-10 nM CD38 inhibitors—`78c` (`8D0M`, ligand `Q2C`, `PMID:36087583`), pyrazole `compound 9` (`8P8C`, ligand `X5T`), `CVN14` (`9SXI`, `PMID:41704394`), and `A-8531` (`9Z7M`, `PMID:42178680`)—all intercept the catalytic cycle via **uncompetitive covalent conjugation of a heteroaromatic nitrogen (`thiazole N3`, `pyrazole N1`, `imidazole`) to C1' of ADPR**. `CHEMBL59397`'s three nitrogens are a primary benzamide, a tertiary benzamide, and a tertiary benzolactam (`anilide`)—none is nucleophilic enough for base-exchange adduct formation.

---

## 3. ChEMBL Close-Analog (`≥0.70`) & Core Substructure (`n = 79`) Selectivity Audit

### 3.1 `≥0.70` Tanimoto Analogs (`n = 21`, all `CHEMBL1126733`, Ogawa 1993)

**CD38 activity count: `0 / 21`.** All 46 records measure **rat liver V1a (`CHEMBL2868`)** and **rat kidney V2 (`CHEMBL3766`)** binding (plus in vivo rat diastolic blood pressure [DBP] inhibition). Key SAR trends demonstrate that **minor para-position edits radically boost V1a affinity (up to 52×)**:

| ChEMBL ID | Tanimoto | para-Substituent | Rat V1a `IC50` (nM) | Rat V2 `IC50` (nM) | Notable In Vivo / Flag |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **`CHEMBL59397`** | `100.0%` | **`-CONH2`** | **`11,000`** | `>100,000` | Query candidate (`pChEMBL 4.96`) |
| `CHEMBL64520` | `83.0%` | `-NH2` | `3,700` | `>100,000` | **Aniline alert** (mutagenicity risk) |
| `CHEMBL59947` | `82.2%` | `-H` | `1,900` | `>50,000` | 5.8× stronger V1a than parent |
| `CHEMBL60054` | `80.9%` | `-OH` | `1,300` | `>100,000` | Phenol glucuronidation soft spot |
| `CHEMBL59567` | `80.9%` | `-COOH` | `>100,000` | `>100,000` | Predicted amide-hydrolysis metabolite |
| `CHEMBL59896` | `79.2%` | `-Me` | `500` | `>100,000` | `23%` AVP-induced DBP inhibition |
| `CHEMBL431159` | `79.2%` | `-Br` | `500` | `73,000` | Weak V2 binding emerges |
| `CHEMBL64811` | `79.2%` | `-Cl` | `1,200` | `78,000` | Weak V2 binding emerges |
| `CHEMBL60323` | `74.5%` | `-OMe` | `620` | `>100,000` | 18× stronger V1a |
| `CHEMBL61906` | `74.5%` | `-NMe2` | `470` | `>100,000` | Aniline-class metabolic alert |
| `CHEMBL293184` | `74.5%` | `-Et` | `500` | `80,000` | 22× stronger V1a |
| `CHEMBL61688` | `73.1%` | `-NO2` | `2,000` | `>100,000` | **Nitroaromatic AMES alert** |
| `CHEMBL293863` | `71.7%` | `-nPr` | **`330`** | `>100,000` | **`86%` AVP-DBP inhibition in vivo** |
| `CHEMBL64046` | `71.7%` | `-OAc` | `490` | `>100,000` | Hydrolyzes to `CHEMBL60054` |
| `CHEMBL60736` | `70.4%` | `-OEt` | **`210`** | `>100,000` | **52× stronger V1a; `75%` DBP inhibition** |

### 3.2 Exact Core Substructure (`O=C1CCc2ccccc2N1C1CCNCC1`, `n = 79`, `468` activities, `19` docs)

Widening below `0.70` Tanimoto uncovers a **rich, promiscuous GPCR/protease pharmacology** anchored to the `1-(piperidin-4-yl)-3,4-dihydroquinolin-2(1H)-one` core:

* **Nearest clinical-tool analog `OPC-21268` (`CHEMBL296908`, `CID 114904`, `61.3%` sim):** Rat `V1a Ki = 23.5–32 nM` vs **human `V1a Ki = 14,000–52,000 nM`** (`CHEMBL1133519`, `CHEMBL1128191`, `PMID:8392086`—440–1,600× weaker in human!). However, **`OPC-21268` binds human oxytocin receptor (`OTR`, `CHEMBL2049`) at `Ki = 170 nM`** (rat `OTR Ki = 230 nM`, `CHEMBL1250454`).
* **Potent off-targets across the 79-member core set:**
  * `hV1a` (`CHEMBL2016428`): `Ki = 1.7 nM` (`CHEMBL2017867`, `PMID:22425346`)
  * `hOTR` (`CHEMBL2049`) / `rOTR` (`CHEMBL2016427`): `Ki = 5.7 nM` (`CHEMBL2017868`) / `2.9 nM` (`CHEMBL2017869`); `hV2 Ki = 580 nM`
  * **`5-HT2B` (`CHEMBL1833`)**: **`Ki = 500 nM`** (`CHEMBL2424668`, `PMID:23978650`) — **cardiac valvulopathy flag** (must verify agonist vs antagonist)
  * `α1A-adrenergic` (`CHEMBL229`): **`Ki = 80 nM`**; `5-HT6`: `187 nM`; `5-HT1B`: `700 nM`; `M4`: `1,270 nM`; `D3`: `6,790 nM` (`CHEMBL2424668`)
  * `μ-opioid` (`CHEMBL233`): **`Ki = 7.62 nM`** (`CHEMBL2387198`, `50.0%` sim, `PMID:23623415`); `NOP`: `18.66 nM` (`CHEMBL2387199`); `κ-opioid`: `27.69 nM` (`CHEMBL2387200`)
  * `Cathepsin S` (`CHEMBL2954`): `IC50 = 13 nM` (`CHEMBL377684`, `PMID:16458510`)
* **Safety pharmacology gap:** **`0` recorded assays** across all `79` core analogs for **`hERG` (`CHEMBL240`), `CYP3A4` (`CHEMBL340`), `CYP2D6` (`CHEMBL289`), `CYP2C9` (`CHEMBL3397`), `CYP2C19` (`CHEMBL3622`), or `CYP1A2` (`CHEMBL3356`)**.

---

## 4. Clinical PK, Unbound `Cmax` Math & Safety / Toxicity Liability Matrix

No human clinical trials (`ClinicalTrials.gov = 0`), FDA/EMA labels, or rodent PK values exist for `CHEMBL59397`. To quantify exposure hurdles, **free-concentration math** is anchored to oral CD38 benchmark **`78c`** (`CHEMBL3426034`, `CHEMBL3425493`, `PMID:25828863`: mouse `30 mg/kg PO`, `F = 87%`, `CL = 21 mL/min/kg`, `Vdss = 1.3 L/kg`, `t1/2 = 3.5 h PO / 5.3 h IV`, `Cmax,total = 26,116 nM` [`26.1 µM`], solubility `≥364 µM`, `MDCK = 162 nm/s`, liver NAD `5.36×` / muscle `1.41×`). Assuming typical neutral-amide unbound fractions (`fu = 0.05–0.20`; unmeasured), target coverage (`Cmax,u / IC50 ≥ 4–9×` for ≥80–90% peak occupancy) yields:

| Scenario (`30 mg/kg PO` class proxy, `Cmax,total = 26.1 µM`) | `Cmax,u` (`fu = 0.05` / `0.20`) | Potency | `Cmax,u / IC50` (Target Engagement) | Margin vs Rat V1a (`11 µM`) | Margin vs Class `hOTR` (`0.17 µM`)* | Margin vs Class `5-HT2B` (`0.5 µM`)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Benchmark `78c`** (actual mouse PK) | `1.31 µM` / `5.22 µM` | `7.3 nM` (`Ki 0.3 nM`) | **`179×` / `715×`** (≫99%) | N/A | N/A | N/A |
| `CHEMBL59397` optimistic | `1.31 µM` / `5.22 µM` | `100 nM` (if achieved) | `13×` / `52×` (>92%) | `2.1×–8.4×` | **`0.03×–0.13×`** | **`0.10×–0.38×`** |
| `CHEMBL59397` realistic non-covalent | `1.31 µM` / `5.22 µM` | `1,000 nM` | `1.3×` / `5.2×` (56–84%) | `2.1×–8.4×` | **`0.03×–0.13×`** | **`0.10×–0.38×`** |
| `CHEMBL59397` weak HTS-like hit | `1.31 µM` / `5.22 µM` | `10,000 nM` | **`0.13×` / `0.52×`** (<35% — fails) | `2.1×–8.4×` | **`0.03×–0.13×`** | **`0.10×–0.38×`** |

*\*Class-analog reference values (`OPC-21268` `hOTR = 170 nM`; `CHEMBL2424668` `5-HT2B = 500 nM`) are upper-bound risk flags, not measured values for `CHEMBL59397`. Note also `Cmax,u` for `CHEMBL59397` is unmeasured; actual `fu` and `F%` could be substantially lower.*

### Integrated FTO, Safety & Chronic-Aging Liability Table

| Risk Axis | Evidence Status | Severity | Translational Implication / Required Counter-Screen |
| :--- | :--- | :---: | :--- |
| **FTO / NCE IP** | `CN-1036394-C` expired `2005-02-10`; `EP-0382185` family expired | **Medium** | Clear to operate, **zero NCE CoM patentability**; redesign core for IP. |
| **CD38 Potency / MoA** | `0` assays; `4XJT`/`NA7402_A` pose; no adduct warhead | **Critical** | Enzymatic `hCD38`/`mCD38` `IC50` ± `NAD+` preincubation, jump-dilution, and X-ray/SPR without `NA7`. |
| **AMES / Genotoxicity** | `0` data; no direct nitro/aniline alert (unlike analogs `CHEMBL64520`/`61688`) | **Medium** | Standard 5-strain Ames ± S9 required (verify no aniline release or impurity carryover). |
| **hERG / QT Prolongation** | `0` data across 79 core analogs; `0` basic amines (`pKa > 5`) | **Low–Med** | Neutral state reduces classic hERG risk, but manual patch-clamp `hERG IC50` (target `>30× Cmax,u`) required. |
| **DILI / Reactive Metabolites** | `0` data; primary amide → `CHEMBL59567` acid; lactam hemiaminal (`CHEMBL1126531`) | **Medium** | Hepatocyte MetID, GSH trapping, BSEP inhibition, and acyl-glucuronide check. |
| **GPCR Off-Targets (`5-HT2B`/`OTR`/`V1a`/`α1A`/opioid)** | Core hits `1.7–500 nM`; parent rat `V1a 11 µM` (`hV1a` likely weaker) | **High** | SafetyScreen44 + **mandatory `5-HT2B` agonist EC50**, `hV1a/hOTR/hV2`, `α1A`, and `μ-/κ-/NOP` functional assays. |
| **Chronic CD38 On-Target Toxicity** | `CD38-/-`: impaired neutrophil chemotaxis/bacterial clearance (`PMID:11689885`), defective oxytocin/social behavior (`PMID:17287729`) | **High** | `CHEMBL59397` (`TPSA 83.7`, `HBD 1`, neutral) risks **BBB entry**. Favor **peripheral restriction** and **pulsed/intermittent dosing** over continuous suppression; monitor infections & IgG (clinical CD38 mAb class benchmark: `daratumumab` `CHEMBL1743007`, `isatuximab` `CHEMBL3545131`). |

---

## 5. Actionable Go / No-Go Gating Plan

1. **Immediate Gate (Biochemical):** Acquire catalog `CHEMBL59397` (`SID 90321544` / DiscoveryGate) and run **detergent-supplemented (`0.01% Triton X-100`) `hCD38` & `mCD38` NADase assays** side-by-side with **`78c`** (`IC50 ~ 7 nM`), testing ± `NAD+` preincubation (competitive vs uncompetitive/adduct MoA) and `cADPR` cyclase inhibition. **Stop if `IC50 > 1 µM`.**
2. **Structural Re-validation:** Re-run docking/MD in **apo `P28907` (without `NA7402_A`)** and `NAD+`/`ADPR`-bound states (`8D0M`, `9SXI`, `4XJT`) to confirm engagement with catalytic `Glu226`.
3. **Selectivity & Early ADMET Gate (only if `IC50 < 500 nM`):** Screen `hV1a`, `hOTR`, **`5-HT2B` (agonist)**, `α1A`, `μ-opioid`, `Cathepsin S`, `hERG`, `CYP3A4/2D6/2C9`, Ames ± S9, mouse/human plasma `fu`, hepatocyte stability (tracking `-COOH` metabolite `CHEMBL59567`), and MDCK-MDR1 efflux (`B/A` ratio for CNS exposure control).
4. **IP Pivot:** Do **not** develop `CHEMBL59397` itself into IND; if active, initiate warhead-bearing or scaffold-hopped medicinal chemistry guided by `PMID:41704394` / `PMID:42178680` with peripheral/pulsed dosing to mitigate `PMID:11689885`/`PMID:17287729` on-target risks.

---

## Key Verified References

`PMID:8393113` (`DOI:10.1021/jm00066a010`, `CHEMBL1126733`) · `PMID:8392086` (`DOI:10.1172/jci116554`) · `PMID:1850553` (`DOI:10.1126/science.1850553`) · `PMID:25828863` (`DOI:10.1021/jm502009h`, `CHEMBL3425493`, `78c`) · `PMID:29719225` (`DOI:10.1016/j.cmet.2018.03.016`) · `PMID:35263032` (`DOI:10.1111/acel.13589`) · `PMID:26267483` (`DOI:10.1021/acs.jmedchem.5b00992`, PDB `4XJT`) · `PMID:35762533` (`DOI:10.1021/acs.jmedchem.2c00688`, `MK-0159`) · `PMID:37696000` (`DOI:10.1021/acs.jmedchem.3c00391`, `CHEMBL5365474`) · `PMID:36087583` (`DOI:10.1016/j.neuron.2022.08.017`, PDB `8D0M`) · `PMID:41704394` (`DOI:10.1021/acsmedchemlett.5c00727`, PDB `9SXI`) · `PMID:42178680` (`DOI:10.1021/acs.jmedchem.6c00171`, PDB `9Z7M`) · `PMID:42033923` (`DOI:10.1016/j.bmc.2026.118676`) · `PMID:11689885` (`DOI:10.1038/nm1101-1209`) · `PMID:17287729` (`DOI:10.1038/nature05526`) · `PMID:22425346` (`DOI:10.1016/j.bmc.2012.02.019`) · `PMID:23978650` (`DOI:10.1016/j.bmcl.2013.07.045`) · `PMID:23623415` (`DOI:10.1016/j.bmcl.2013.03.101`) · `PMID:16458510` (`CHEMBL1146958`) · `CN-1036394-C` · `EP-0382185-B1` · `US-5225402-A` · `US-5436254-A` · `US-5652247-A` · `WO-2021087087-A1` · `US-20230025807-A1`.