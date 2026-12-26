<!-- task_key=deep_red_team:nlrp3_CHEMBL21401:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 Deep Red-Team Dossier: `nlrp3_CHEMBL21401` (`CHEMBL21401`)

**Verdict:** `DOWNGRADE_RISK` (revises Round 1 `PROMISING_NOVEL`)  
**Target:** NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`) — Putative NACHT/CRID3 pocket (`PDB: 7PZC`, cryo-EM `3.9 Å`)  
**Known Primary Target:** 5-Lipoxygenase / ALOX5 (`CHEMBL215`, UniProt `P09917`), Human Whole Blood `IC50 = 100.0 nM` (`pChEMBL = 7.00`)  
**Canonical SMILES:** `CC(=O)C1(c2cccc(OCc3ccc4c(ccc(=O)n4C)c3)c2)CCOCC1` (`C24H25NO4`, MW `391.47`, InChIKey `ZDOHTEDHUXUXQF-UHFFFAOYSA-N`)

---

## 1. Executive Audit & Prior-Round Corrections

Round 1 advanced `CHEMBL21401` as a *"non-toxic NLRP3 STABLE_BINDER ... matched ZD2138-class analog to CHEMBL21841/21908."* Multi-source API auditing (ChEMBL, EuropePMC, DailyMed, ClinicalTrials.gov, RCSB PDB, UniProt, patent records) reveals **four material corrections** that require downgrading this candidate to `DOWNGRADE_RISK`:

1. **Chemical Identity Correction:** `CHEMBL21401` is **NOT** ZD2138 (`CHEMBL20403`, `SLZBEPLWGGRZAY-UHFFFAOYSA-N`, `C23H24FNO4`, MW `397.45`, **3-fluoro, 4-methoxy** THP; ChEMBL Tanimoto `59.42%` to `CHEMBL21401`). It is the **des-fluoro, 4-acetyl (methyl ketone)** analog (`6-[[3-(4-acetyltetrahydro-2H-pyran-4-yl)phenoxy]methyl]-1-methylquinolin-2(1H)-one`, compound 29b in `PMID:8289184`). Likewise, `CHEMBL21841` (3-F, 4-OH THP, `IC50 = 1,100 nM`) falls below the `≥0.70` Tanimoto gate (`63.64%`).
2. **Zero Experimental NLRP3 Evidence & Severe Pathway Confounding:** Across all `2,478` ChEMBL records for `CHEMBL1741208` (NLRP3), **0** entries match `CHEMBL21401`, `CHEMBL20403`, or any of the 11 similarity-`≥0.55` analogs (**0/18** core substructure hits). Moreover, `CHEMBL21401` is an experimentally validated `100 nM` human whole-blood 5-LOX inhibitor, and **5-LOX directly drives NLRP3-dependent pyroptosis and IL-1β release** (e.g., `PMID:41067520`, 2026). Cellular inflammasome readouts cannot distinguish direct NACHT engagement from upstream 5-LOX inhibition without orthogonal biophysical assays or `ALOX5`-KO controls.
3. **"Non-Toxic" Claim Is Unsupported:** `CHEMBL21401` has **1 total ChEMBL bioactivity record** (5-LOX only), **0 ClinicalTrials.gov entries**, **0 AMES/hERG/DILI/CYP/QT/phototoxicity/PK records**, and triggers an **MLSMR `Ketone` alert (`[#6]-C(=O)-[#6]`)** absent in `CHEMBL20403`. `PAINS = 0` does not establish safety.
4. **Physicochemical & Clinical Translation Risk:** Closest clinical comparator `ZD-2138` (`CHEMBL20403`, Phase I/II discontinued) suffers **very low measured aqueous solubility (`3.2 µM` = `1.27 µg/mL` at pH 7.4, `LogD7.4 = 3.52`)**, carries a newly flagged **`300 nM` CysLT1 receptor hit** (`CHEMBL5645`, 2023), and **failed Phase II allergen-induced asthma** and chronic monkey airway inflammation despite `82%` ex vivo LTB4 suppression (`PMID:8091317`; `PMID:8821778`).

*Computational Docking Caveat:* MD metrics (`-9.258 kcal/mol`, RMSD `1.246 Å`, `-37.94 kcal/mol` interaction) engage the canonical MCC950/CRID3 NACHT site (`ALA227/228, PRO352, MET408, ILE411, PHE575, ARG578, GLN624, LEU628, GLU629`). However, `PDB: 7PZC` is a **3.9 Å cryo-EM decamer** (limited side-chain precision), and `CHEMBL21401` has low Tanimoto (`0.2237`) to known NLRP3 ligands (including sulfonylurea `MCC950`, `CHEMBL3183703`, human MDM/THP-1 `IC50 = 5.0–8.1 nM`). Note that `CHEMBL21401` lacks any acidic/hydrogen-bond-donor motif (`HBD = 0`, vs `MCC950 HBD = 3`) typically anchoring `ARG578`/`ALA227`–`ALA228` Walker A interactions—requiring strict experimental validation before crediting the docked pose.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

* **No Active Composition-of-Matter (CoM) Patent Block:** Foundational ICI/Zeneca (now AstraZeneca) diaryl ether / tetrahydropyran 5-LOX patent families are expired or lapsed:
  * **`US5137913`** (*Diaryl ether cyclic ethers*, T.G.C. Bird & P.N. Edwards; granted `1992-08-11`) — **expired `2000-08-16`** (non-payment of maintenance fees).
  * **`US5208259`** (*Diaryl ether heterocycles*, T.G.C. Bird & P.N. Edwards; granted `1993-05-04`) — **expired `1997-05-07`** (non-payment of maintenance fees).
  * **`EP0385662`** (ICI, published `1990-09-05`), **`EP0409413`** (ICI, published `1991-01-23`), and **`EP0462813`** (ICI/Zeneca THP family) — **expired** (>20-year statutory term elapsed).
* **Prior-Art Bar to CoM Exclusivity:** `CHEMBL21401` (4-acetyl ketone, 29b) is explicitly disclosed in `J. Med. Chem. 1994, 37(1):113–124` (`PMID:8289184`, `DOI:10.1021/jm00027a014`, `CHEMBL1127840`). Compound-per-se CoM claims lack novelty; **only narrow method-of-use (NLRP3/aging) or novel optimized analog CoM claims** would be patentable.
* **Method-of-Use (MoU) Risk:** Active NLRP3 patent families (e.g., Novartis **`WO2020021447`**, sulfonylurea/fused-heterocycle chemotypes) do not specifically disclose `CHEMBL21401` or the `1-methylquinolin-2-one`–phenoxymethyl–`4-acetylTHP` scaffold. However, broad Markush heterocycle language plus published `5-LOX → NLRP3` crosstalk (`PMID:41067520`) creates **obviousness / narrow-claim prosecution risk** rather than an FTO block. *Caveat:* PubChem PatentID cross-references returned **HTTP 429** during automated lookup; run exact-structure CAS/SciFinder + SureChEMBL legal-status clearance on `ZDOHTEDHUXUXQF-UHFFFAOYSA-N` before commercial investment.

---

## 3. ChEMBL Close-Analog SAR & Selectivity (`≥ 0.70` Tanimoto + Key Comparators)

All **7** ChEMBL neighbors with `≥ 0.70` Tanimoto similarity (plus `CHEMBL21401` itself) are des-fluoro `1-methylquinolin-2-one` phenoxymethyl-THP congeners from `CHEMBL1127840` (`PMID:8289184`, 1994) or `CHEMBL1125479` (`PMID:1321908`, 1992).

| ChEMBL ID | Tanimoto | R(4-THP) / Ar-F | MW / ALogP / QED | 5-LOX HWB `IC50` (`pChEMBL`) | Non-5-LOX Targets in ChEMBL | Structural Alerts (ChEMBL) |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL21401`** | `1.000` | `C(=O)Me` / des-F | `391.5 / 3.75 / 0.66` | **`100 nM` (`7.00`)** | **None tested (0)** | **MLSMR: Ketone** |
| `CHEMBL20749` | `0.810` | `CO2Et` / des-F | `421.5 / 3.73 / 0.57` | `70 nM` (`7.16`) | None tested (0) | MLSMR: Ester |
| `CHEMBL21908` | `0.767` | `Me` / des-F | `363.5 / 4.19 / 0.70` | `440 nM` (`6.36`) | None tested (0) | None |
| `CHEMBL20448` | `0.758` | `CH2OH` / des-F | `379.5 / 3.16 / 0.74` | `2,300 nM` (`5.64`) | None tested (0) | None |
| `CHEMBL316091` | `0.742` | `OMe` / des-F | `379.5 / 3.77 / 0.68` | `30 nM` (`7.52`)¹ | None tested (0) | None |
| `CHEMBL21383` | `0.742` | `Et` / des-F | `377.5 / 4.58 / 0.65` | `150 nM` (`6.82`) | None tested (0) | None |
| `CHEMBL277212` | `0.730` | `CHO` / des-F | `377.4 / 3.36 / 0.64` | `9,900 nM` (`5.00`) | None tested (0) | **Dundee/BMS/MLSMR: Aldehyde** |
| `CHEMBL21764` | `0.719` | `CH2OMe` / des-F | `393.5 / 3.81 / 0.64` | `170 nM` (`6.77`) | None tested (0) | None |
| `CHEMBL21841` | `0.636` | `OH` / 3-F | `383.4 / 3.25 / 0.75` | `1,100 nM` (`5.96`) | None tested (0) | None |
| **`CHEMBL20403` (`ZD-2138`)** | **`0.594`** | `OMe` / **3-F** | `397.5 / 3.91 / 0.66` | **`20–83 nM` (`7.08–7.70`)**² | COX-1/2 `>100 µM`; TxB2 `>500 µM`; **CysLT1 `300 nM` (`CHEMBL5645`)**³ | None |

*¹`CHEMBL316091` rat ex vivo `ED50`: `1.5 mg/kg` PO (blood, 3 h), `3.0 mg/kg` PO (exudate, 3 h).*  
*²`CHEMBL20403` (ZD-2138) also: rhu5-LOX `330 nM`, HPMN `10 nM`, mouse macrophage `3 nM`, rat ex vivo blood `ED50 = 0.9–1.0 mg/kg` PO, exudate `0.3 mg/kg` PO (`PMID:1321908`; `PMID:8709092`), COX-1/2 `>100 µM` (`PMID:15566290`).*  
*³Guinea pig LTD4 CysLT1 receptor `IC50 = 300.0 nM` (`pChEMBL = 6.52`, cited in `CHEMBL5346900` / `PMID:36731273`, 2023; verify in primary human CysLT1/2 radioligand assay).*

**Critical Selectivity & Reactive-Metabolite Findings:**
* **100% Off-Target Blind Spot (`≥0.70` Tanimoto):** Zero kinase, GPCR, hERG/Nav/Cav, CYP, 12-/15-LOX, FLAP, or NLRP3 data exist across all 8 close analogs. The `300 nM` **CysLT1** entry on `ZD-2138` sits only **3×** above `CHEMBL21401`'s 5-LOX `IC50` (`100 nM`), warranting human CysLT1/2 counter-screening.
* **Ketone Alert & Chiral Metabolite Risk:** `CHEMBL21401`'s quaternary-carbon methyl ketone is far less electrophilic than aldehyde `CHEMBL277212` (no Schiff-base alert comparable to an aldehyde), **yet** it is a metabolic soft spot for **carbonyl reductases / aldo-keto reductases (CBR1/AKR1C)** generating a **chiral `1-hydroxyethyl` secondary alcohol metabolite** (stereoisomers with unknown NLRP3, 5-LOX, hERG, and lens-tox profiles; note polar `CH2OH` analog `CHEMBL20448` drops `23×` on 5-LOX). Secondary soft spots include `N`-demethylation of `1-methylquinolin-2-one`, benzylic ether cleavage, and potential cytosolic **aldehyde oxidase (AO)** oxidation.
* **Assay Interference / Aggregation Risk:** `ALogP = 3.75`, `TPSA = 57.5 Å²`, `HBD = 0`, `Fsp3 = 0.333`, and `3` aromatic rings mirror `ZD-2138` (`LogD7.4 = 3.52`, solid-state pH 7.4 solubility = **`3.2 µM`** / `1.27 µg/mL`, `CHEMBL3301361`). Above `~3–10 µM` in aqueous biochemical buffers, **precipitation/colloidal aggregation** is highly likely; quinolin-2-one UV fluorescence/quenching also requires detergent-control (`0.01% Triton X-100`) and orthogonal non-optical assays.

---

## 4. PK, Unbound `Cmax` Math & Safety Pharmacology

| Parameter | `CHEMBL21401` (Candidate) | `ZD-2138` (`CHEMBL20403`, Analog) | `Zileuton` (`CHEMBL93`, FDA `ZYFLO`) |
| :--- | :--- | :--- | :--- |
| **Max Phase / Status** | Catalog (`0` trials) | Phase I/II discontinued (`0` NCTs) | Approved (`4.0`, 600 mg QID PO) |
| **MW / ALogP / `Fsp3`** | `391.47 / 3.75 / 0.333` | `397.45 / 3.91 / 0.348` | `236.30 / 2.73` / N-hydroxyurea |
| **LE / LLE / BEI (5-LOX)** | `0.33 / 3.25 / 17.88` | `0.36 / 3.79 (LLED 4.18) / 19.37` | Lower (`HWB IC50 ≈ 5,120 nM`) |
| **pH 7.4 Solubility** | **Not measured** *(est. low µM)* | **`3.2 µM` (`1.27 µg/mL`)** (`CHEMBL3301361`) | Higher *(sol. adequate for 600 mg)* |
| **Human Dose / `t1/2`** | **Not measured** | `200–350 mg` PO; **`t1/2 = 12 h`** (`CHEMBL612558`, 200 mg)¹ | `600 mg` PO; `t1/2 = 2.5 h`, `Tmax = 1.7 h` |
| **`Cmax,tot` / `PPB` (`fu`)** | **Unreported** | **Unreported** *(inferred `fu ≈ 0.04–0.15`²)* | **`4.98 µg/mL` (`21.1 µM`)**; `93%` (`fu = 0.07`) |
| **`Cmax,u` (free)** | **Unreported** | **Est. `~1–60 nM`** *(model-bound only)* | **`1.48 µM` (`1,475 nM`)** |
| **Free Margin vs 5-LOX** | Target 80% HWB block ≈ **`400 nM` total** | `350 mg`: `72–82%` HWB block (`~100–400 nM` tot) | `Cmax,u / HWB 5,120 nM = 0.29×` (`0.82–1.99×` vs PMN/enz `740–1,800 nM`) |
| **DILI / Hepatic Induction** | **Untested** | Rat `200 mg/kg ×14 d`: **no liver wt↑**, no EROD/PROD/CYP↑; `CRed/p-NOD`↑ only (`PMID:11509739`) | **`ALT ≥3× ULN: 1.9% vs 0.2% pbo`** (DailyMed); rat hypertrophy + pan-MFO↑ |
| **Ocular / Cataract Risk** | **Untested** | **Negative in vivo** in rat (`PMID:31231834`); false+ ex vivo lens | Not primary class flag |
| **hERG / QT / AMES / Phototox** | **Untested (all 4)** | Not publicly disclosed | No boxed QT/AMES warning |

*¹Literature reports tolerability up to `1,000 mg` single dose and `t1/2 ≈ 12–16 h` (`PMID:8091317`/`8091318`: `350 mg` protected aspirin asthma, `FEV1` fall `4.9%` vs `20.3%` placebo, yet failed allergen asthma).*  
*²Non-measured bound inferred strictly from ZD-2138 potency shift: plasma-free mouse macrophage `3 nM` / HPMN `10 nM` vs HWB `20–83 nM` (`6.7–27.7×` shift vs macrophage → `fu ≈ 0.036–0.15`; `2.0–8.3×` vs HPMN).*

**Quantitative Free-Concentration Math (Scenario Stress Test for `CHEMBL21401`):**
* **Zileuton Verified Anchor (DailyMed `ZYFLO`):** `Cmax,tot = 4.98 µg/mL ÷ 236.30 Da = 21.07 µM`; `Cmax,u = 21.07 µM × 0.07 = 1.48 µM` (`1,475 nM`).
* **`CHEMBL21401` 5-LOX Coverage:** At `IC50,HWB = 100 nM` (`3.7–5.0×` weaker than `ZD-2138`), achieving `80–90%` HWB 5-LOX blockade (`4–9× IC50`, Hill = 1) requires **`Cmax/Cavg,tot ≈ 400–900 nM` (`0.16–0.35 µg/mL`)**—requiring `≥350 mg`-class dosing if PK mirrors `ZD-2138`, approaching solubility-limited absorption risks (`~3 µM` ceiling).
* **`CHEMBL21401` NLRP3 Coverage:** Even at optimistic `Cmax,tot = 1.0–5.0 µM` and high-lipophile `fu = 0.01–0.05`, **`Cmax,u = 10–250 nM`**. To achieve useful target engagement (`Cmax,u / IC50,u ≥ 1–3×`), `CHEMBL21401` **must hit human NLRP3 at `IC50,u ≤ 10–80 nM`**. If `IC50,u(NLRP3) > 100 nM`, NLRP3 will be unengaged in vivo while **chronic 5-LOX blockade exceeds `>90–98%`**, risking suppression of **aspirin-triggered lipoxin (`15-epi-LXA4`) / pro-resolving lipid mediators** (`PMID:12890715`) and host-defense impairment.
* **Chronic vs Pulse Feasibility:** Analog `t1/2 ≈ 12 h` favors QD chronic exposure, **not** pulse dosing. Chronic daily `≥200–350 mg` oral doses heighten **idiosyncratic DILI exposure burden** (>100 mg/day rule-of-thumb) and **lens cholesterol biosynthesis (LCB) >40% inhibition cataract risk** (`CJ-12,918` class liability, `PMID:31231834`), demanding formal in vivo derisking for aging/geroprotection.

---

## 5. Structured FTO & Liability Matrix

| Dimension | Risk Rating | Evidence Basis | Mandatory De-Risking Action / Gate |
| :--- | :---: | :--- | :--- |
| **FTO — CoM Patents** | **Low** | `US5137913`, `US5208259`, `EP0385662`, `EP0409413` expired/lapsed | Confirm exact-structure `ZDOHTEDHUXUXQF-UHFFFAOYSA-N` in SciFinder/SureChEMBL |
| **CoM Novelty / MoU IP** | **High** | `CHEMBL21401` disclosed in `PMID:8289184` (1994); `WO2020021447` area crowded | Cannot claim CoM; redesign novel analogs or pursue data-driven MoU |
| **Target Validation / Confounding** | **Critical** | `0/2,478` ChEMBL NLRP3 hits; `100 nM` 5-LOX drives pyroptosis (`PMID:41067520`) | SPR/DSF/TSA direct NACHT binding + `ALOX5`-KO macrophage IL-1β (`IC50,u ≤ 80 nM`) |
| **Off-Target Selectivity (`≥0.70`)** | **High (Gap)** | `0` non-5-LOX assays; `ZD-2138` CysLT1 `IC50 = 300 nM` (`PMID:36731273`) | SafetyScreen44 + human **CysLT1/2**, 12-/15-LOX, FLAP, COX-1/2 panel |
| **Solubility / Assay Artifacts** | **High** | `ZD-2138` sol. `3.2 µM` (`LogD7.4 3.52`); `HBD 0`, `Fsp3 0.333` | Kinetic/thermodynamic pH 7.4 sol., DLS aggregation, Triton-X100 control |
| **Metabolism / Reactive Alert** | **Moderate–High** | MLSMR `Ketone` alert; AKR/CBR reduction → chiral alcohol (`23×` 5-LOX shift risk) | HLM/hepatocyte `CLint`, MetID + chiral metabolite synthesis, AO check, GSH trap |
| **AMES / hERG / QT / Phototox** | **High (Untested)** | `0` safety records; planar `1-methylquinolin-2-one` + lipophilic core | Mini-AMES (`±S9`), manual hERG patch-clamp (`IC50 >30× Cmax,u`), 3T3 NRU phototox |
| **DILI / Chronic LCB Cataract** | **Moderate–High** | `ZD-2138` cleaner than zileuton (`1.9%` ALT≥3×); `CJ-12,918` LCB cataract | Primary human hepatocyte tox/BSEP/CYP induction; **2-day rat LCB** (`<40%` inhib.) |

---

## 6. Red-Team Disposition & Next-Step Gates

**Decision: `DOWNGRADE_RISK`.** Retain only as a **Tier 3 experimental hypothesis** pending a lean kill/go package (do **not** advance in vivo or cite as non-toxic):
1. **Direct biophysical proof** of NLRP3 NACHT binding (SPR/DSF/ITC with `MCC950` positive control) and `ALOX5`-KO macrophage IL-1β `IC50` (kill if `IC50,u > 250 nM` or strictly 5-LOX-dependent).
2. **Head-to-head SAR check** vs `CHEMBL316091` (`4-OMe`, des-F, no ketone alert, `30 nM` 5-LOX) and `CHEMBL20403` (`ZD-2138`) to verify whether the MLSMR ketone moiety adds genuine NLRP3 affinity.
3. **ADME/Safety Gate:** pH 7.4 solubility (`>20 µM` target), human/rat `fu` & hepatocyte MetID (quantify AKR ketone reduction), CysLT1/2, hERG, mini-AMES, and 2-day rat LCB assay (`<40%` inhibition) before any aging efficacy study.

**Verified Primary Sources:** `PMID:8289184` (`J Med Chem 1994`), `PMID:1321908` (`J Med Chem 1992`), `PMID:8709092` (`J Med Chem 1996`), `PMID:8091317`/`PMID:8091318` (`Thorax 1994`), `PMID:8821778` (`Inflamm Res 1996`), `PMID:11509739` (`Toxicol Sci 2001`), `PMID:31231834` (`J Appl Toxicol 2019`), `PMID:15566290` (`J Med Chem 2004`), `PMID:36731273` (`Eur J Med Chem 2023`), `PMID:41067520` (`Neuropharmacology 2026`), `PMID:12890715` (`Br J Pharmacol 2003`); DailyMed `ZYFLO` (`aee65202-fddb-497f-9f11-17cc727cb157`); ChEMBL `CHEMBL21401`, `CHEMBL20403`, `CHEMBL93`, `CHEMBL3183703`, `CHEMBL1741208`, `CHEMBL3301361`; `PDB: 7PZC`; Patents `US5137913`, `US5208259`, `EP0385662`, `EP0409413`, `WO2020021447`.