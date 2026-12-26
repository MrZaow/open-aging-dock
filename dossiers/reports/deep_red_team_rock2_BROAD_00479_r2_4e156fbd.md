<!-- task_key=deep_red_team:rock2_BROAD_00479:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 Deep Red-Team Dossier: Aticaprant (`rock2_BROAD_00479`)

**Verdict: `DOWNGRADE_RISK`** *(Downgraded from Round 1 `PROMISING_NOVEL`; high near-term FTO friction, severe KOR-selectivity inversion, non-hinge docking risk, Pfizer 3/75 & GSK 4/400 physicochemical flags, reproducible clinical pruritus, and major undisclosed safety/PK datasets)*

**Identity & Target Verification**
- **Candidate:** Aticaprant (`BROAD_00479`, `CHEMBL1921847`, PubChem `CID 44129648`, DrugBank `DB12341`, CAS `1174130-61-0`, InChIKey `ZHPMYDSXGRRERG-DEOSSOPVSA-N`)
- **Synonyms (ChEMBL):** `LY2456302`, `CERC-501`, `JNJ-67953964`, `JNJ-67953964-AAA`, `JSPA-0658` (*(S)*-enantiomer, USAN 2020, stem `-caprant`)
- **SMILES:** `Cc1cc(C)cc([C@@H]2CCCN2Cc2ccc(Oc3ccc(C(N)=O)cc3F)cc2)c1` (`C26H27FN2O2`, MW `418.51 Da`)
- **Target:** Human Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`, kinase domain aa `92-354`)
- **Round 1 Claims Audited:** `consensus_kcal = -10.569`, `STABLE_BINDER` (MD RMSD `1.352 Å`, `-37.73 kcal/mol`), `max_tanimoto = 0.2222`, `QED = 0.561`. **Correction:** Round 1 cited `F = 25%` as human PK and Phase 2/3 safety as "clean"; ChEMBL/PubMed audits prove **`F = 25.4%` is *rat* PO bioavailability (10 mg/kg)** (`CHEMBL3259577`), not verified human absolute `F`, and Phase 3 trials reveal reproducible pruritus, diarrhoea, and March 2025 efficacy termination.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

| IP / Asset Layer | Patent / Application | Assignee & Lineage | Priority / Filing | Status & Expiry | FTO / Repurposing Impact |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Composition of Matter (PCT)** | `WO2009094260A1` | Eli Lilly (→ licensed Cerecor 2015 → Janssen/J&J) | Filing `2009-01-13` | Published family | Discloses `(S)-3-fluoro-4-[4-[2-(3,5-dimethylphenyl)pyrrolidin-1-ylmethyl]phenoxy]benzamide` for mood/addiction/ethanol disorders. |
| **Composition of Matter (US)** | `US7709522B2`, `US8173695B2` | Eli Lilly | Filing `2009-01-13` | **In force**; anticipated/adjusted expiry **`2029-01-13`** (excl. PTE/pediatric) | **Active near-term block** (~2 yrs remaining from Dec 2026) on commercial API/salt use without license. |
| **Composition of Matter (EU)** | `EP2252581B1` | Eli Lilly | Filing `2009-01-13`; granted `2012-06-20` | **Granted / in force**; max expiry **`2029-01-13`** (renewal-dependent) | Parallel EU block until Jan 2029 (excl. SPC). |
| **Solid Forms / Polymorphs & MDD** | `US11998524B2` (granted Jun 2024), `WO2023170547`, `WO2023170550` | Janssen Pharmaceuticals | Priority `2022-03-07` (US Prov. 63/317,475) | **Active**; est. base expiry **`2042-03-07`** | Claims **crystalline Forms I, II, III** (XRPD-defined), amorphous forms, and MDD/anhedonia methods. Forces salt/polymorph work-around post-2029. |
| **ROCK2 / Aging / Fibrosis MoU** | None identified (0 EuropePMC/web hits) | — | — | Clear white space | No prior-art block for ROCK2, fibrosis, or senescence indications (`PMID` novelty confirmed: 0 hits for ROCK2/ROCK1 in EuropePMC). |

**FTO Verdict:** Not a permanent `PATENT_BLOCK` for post-2029 repurposing (no ROCK2/aging MoU claims; CoM expires `2029-01-13`), **but** immediate commercial translation is blocked without a Janssen/Lilly license, and Janssen's `2042` polymorph estate (`US11998524B2`) constrains standard solid-state formulations.

---

## 2. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto) & Target Liability

Twelve ChEMBL entries matched at Tanimoto `>= 0.70` (`CHEMBL1921847` query); **zero** carry ROCK2 (`CHEMBL2973`), ROCK1, or any human kinase assay record. All quantified potency sits exclusively in the opioid GPCR family (`CHEMBL237` KOR, `CHEMBL233` MOR, `CHEMBL236` DOR):

| ChEMBL ID | Tanimoto | Stereochemistry / Note | Human KOR (`CHEMBL237`) | Human MOR (`CHEMBL233`) | Human DOR (`CHEMBL236`) | Ref Doc / PMID |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL1921847`** | **1.00** | **Aticaprant *(S)*** (Ph3) | `Ki = 0.597–0.949 nM`; `Kb = 0.81–0.813 nM`* | `Ki = 16.4–22.7 nM`; `Kb = 17.4 nM` | `Ki = 122–166 nM`; `Kb = 110 nM`* | `CHEMBL1921714` (`PMID:21958337`), `CHEMBL2321730` (`PMID:23360448`) |
| `CHEMBL1921848` | 1.00 (2D) | *(R)*-enantiomer | `Ki = 14.0 nM`; `Kb = 44.8 nM` | `Ki = 101 nM`; `Kb = 69.6 nM` | `Ki = 165 nM`; `Kb = 220 nM` | `CHEMBL1921714` (`PMID:21958337`) |
| `CHEMBL4063074` | 1.00 (2D) | Racemate `(±)LY2456302` | `Ki = 11.9–14.0 nM`; `IC50 = 6.68–7.7 nM` | `Ki = 90.9–93.7 nM`; `IC50 = 22.6–29.4 nM` | `Ki = 91.5–105.2 nM` | `CHEMBL4049389` (`PMID:28237793`), `CHEMBL4619756` |
| `CHEMBL4069892` | 0.897 | F-regioisomer (racemic) | `Ki = 29.4 nM` | `Ki = 62.8 nM` | `Ki = 266.6 nM` | `CHEMBL4049389` (`PMID:28237793`) |
| `CHEMBL4062024` | 0.862 | Di-F analog (racemic) | `Ki = 42.7 nM` | **`Ki = 27.9 nM`** *(MOR>KOR)* | `Ki = 429.3 nM` | `CHEMBL4049389` (`PMID:28237793`) |
| `CHEMBL4090064` | 0.823 | Cl/F analog (cmpd 1c) | `Ki = 15.7 nM`; `IC50 = 9.32 nM` | `Ki = 220 nM` | `Ki = 191.4 nM` | `CHEMBL4049389` (`PMID:28237793`) |
| `CHEMBL4082214` | 0.774 | Cl analog (racemic) | `Ki = 37.6 nM` | **`Ki = 32.3 nM`** *(MOR>KOR)* | `Ki = 489.4 nM` | `CHEMBL4049389` (`PMID:28237793`) |
| `CHEMBL1921845` | 0.762 | *(R/S)* 3-F-Ph (cmpd 25) | `Ki = 0.565 nM`; `Kb = 1.57 nM` | `Ki = 35.8 nM`; `Kb = 21.3 nM` | `Ki = 211 nM`; `Kb = 293 nM` | `CHEMBL1921714` (`PMID:21958337`) |
| `CHEMBL1921844` | 0.762 | Racemic 3-F-Ph | `Ki = 0.617 nM`; `Kb = 3.52 nM` | `Ki = 41.1 nM`; `Kb = 63.5 nM` | `Ki = 187 nM`; `Kb = 525 nM` | `CHEMBL1921714` (`PMID:21958337`) |
| `CHEMBL1921846` | 0.762 | Opposite enantiomer | `Ki = 53.7 nM`; `Kb = 88.7 nM` | `Ki > 500 nM` | `Ki > 500 nM` | `CHEMBL1921714` (`PMID:21958337`) |
| `CHEMBL5499267` / `CHEMBL5409676` | 0.727 | 3-Pyridyl / `[18F]` PET tracer | Tracer scaffold (no ROCK data) | — | — | ChEMBL analog record |

*\*Note QA outliers in `CHEMBL2321730` (`KOR Kb = 264 nM`, `DOR Kb = 2.12 nM`, `MOR Kb = 40.1 nM`) contradict primary `CHEMBL1921714` & `PMID:24071566` (>21–30× KOR selectivity over MOR, >135× over DOR). In rat midbrain slices, `JNJ-67953964` blocked U-69,593 at `IC50 = 3.0 ± 4.6 nM` and partially blocked DAMGO (MOR) and DPDPE (DOR) at `10 nM` (`PMID:33373369`). Only non-opioid ChEMBL bioassay: SARS-CoV-2 `IC50 > 20,000 nM` (`CHEMBL4651402`).*

**Critical Structural Red Flag — Non-Hinge ROCK2 Pose (UniProt `O75116` Audit):**
Docking contacts (`ILE98, GLY99, ARG100, GLY101, ALA102, GLY104, ALA119, ASP218, ALA231, ASP232`) map strictly to the **G-loop/P-loop** (`98-106`, `IGRGAFGEV`), β3 floor (`ALA119`), catalytic loop `ASP218` (distinct from active-site proton acceptor `ASP214`), and `DFG-1/DFG-Asp` (`ALA231–ASP232`). **Zero canonical hinge residues (`GLU170–TYR171–MET172`) are contacted.** Canonical ATP-competitive ROCK2 drugs (belumosudil `CHEMBL4802130`, literature `IC50 ~60–105 nM`, `Ki ~41 nM`; Y-27632 `CHEMBL1994526`, `Ki = 79.43 nM`; fasudil `CHEMBL541388`, `IC50 = 508.8 nM`, `CHEMBL4340557`) anchor via hinge H-bonds. A lipophilic flexible molecule (`aLogP = 5.67`, 3 aromatic rings, 6 RTB) burying under the P-loop without hinge H-bonding is a classic **docking false-positive motif**. *(Plus: stereoselectivity is 15–55× at KOR; the `*(R)*`-enantiomer `CHEMBL1921848` would be an essential enantiomer-pair counter-screen!)*

**Structural Alerts, Metabolism & Assay Interference:**
- **ChEMBL Structural Alerts:** `0` matches (`compound_structural_alert` API = 0). No canonical PAINS/quinone/Michael-acceptor motif.
- **Physicochemical Toxicity Flags (MISSED in Round 1):** `aLogP = 5.67` (1 Ro5 violation; XLogP ~5.0–5.7), `MW = 418.51 Da`, `TPSA = 55.56 Å²`, `HBA = 3`, `HBD = 1`. **Fails Pfizer 3/75 rule** (`cLogP > 3` and `TPSA < 75` → elevated in vivo tox/promiscuity risk) **AND GSK 4/400 rule** (`cLogP > 4` and `MW > 400` → elevated ADMET/clearance/solubility risk).
- **hERG / CAD / Assay-Interference Risks:** Basic tertiary benzylic pyrrolidine amine + `aLogP 5.67` + 3 aryl rings = classic **hERG-channel pharmacophore & cationic amphiphilic drug (CAD) / phospholipidosis / lysosomotropism** alert. High lipophilicity risks **colloidal aggregation** in detergent-free ROCK2 biochemical assays (must run with `0.01%` Triton X-100 / Tween-20). No fluorophore quenching expected, but low aqueous solubility at `µM` dosing could cause precipitation artifacts.
- **Metabolic Soft Spots:** Benzylic N-dealkylation (tertiary amine → secondary amine + aldehyde), 3,5-dimethylphenyl benzylic hydroxylation, and diaryl-ether/benzamide oxidation. Note Janssen explicitly tracked major metabolite **`M3`** in its `14C` human ADME study (`NCT05197062`, results unposted).

---

## 3. Clinical PK, Free-Concentration Math & Selectivity Inversion

**Verified PK Parameters:**
- **Rat (10 mg/kg PO, `CHEMBL3259577` / `PMID:24071566`):** `F = 25.4%`, `Cmax = 227 nM` (`~95 ng/mL`), `AUC = 466 ng·h/mL`, `Tmax = 1–2 h`, `t1/2 = 3.8 h`; **1 mg/kg IV:** `CL = 89.3 mL/min/kg` (exceeds rat hepatic blood flow), `t1/2 = 1.8 h`, `AUC = 186 ng·h/mL`. Rat CNS KOR `ED50 = 0.33 mg/kg` PO (MOR/DOR `ED50 > 30 mg/kg`).
- **Human (`PMID:24619932`, `PMID:26628406`):** Single doses `2–60 mg`, multiple doses `2, 10, 35 mg QD`; rapid absorption, dose-proportional exposure, **`t1/2 = 30–40 h`** *(ChEMBL5360528 lists `21 h`—conflict noted)*, steady state `6–8 days`. **Absolute human `F%`, exact `10 mg QD Cmax (ng/mL)`, and exact human plasma protein binding (`fu,p`) are NOT disclosed in public abstracts** (reviews describe "high PPB").
- **Human PET KOR Occupancy (`PMID:26628406`, `11C-LY2795050`):** `10 mg` single dose **nearly saturates central KOR at `2.5 h`**. PK–RO `rmax = 93%`, total plasma **`IC50 = 0.58–0.65 ng/mL` (`1.39–1.55 nM`)** (or `0.83 ng/mL` / `1.98 nM` assuming `rmax = 100%`).

**Free-Concentration Sensitivity Analysis (`MW = 418.51 Da`; illustrative `fu,p = 0.005–0.05` because exact `fu,p` is unpublished):**

| Exposure Anchor (Total Plasma) | Total `nM` | `C_u` (`fu=0.05`) | `C_u` (`fu=0.02`) | `C_u` (`fu=0.01`) | `C_u` (`fu=0.005`) | `C_u / KOR Ki` (`0.81 nM`) | `C_u / Hypoth. ROCK2 IC50` (`100 nM`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| PET `IC50` (`0.58 ng/mL`, `rmax 93%`) | `1.39 nM` | `0.069 nM` | `0.028 nM` | `0.014 nM` | `0.007 nM` | `0.01–0.09×` | `0.0001–0.0007×` |
| PET `IC50` (`0.83 ng/mL`, `rmax 100%`) | `1.98 nM` | `0.099 nM` | `0.040 nM` | `0.020 nM` | `0.010 nM` | `0.01–0.12×` | `0.0001–0.0010×` |
| Illustrative `10 mg` peak (`10 ng/mL`)* | `23.9 nM` | `1.20 nM` | `0.48 nM` | `0.24 nM` | `0.12 nM` | `0.15–1.47×` | `0.001–0.012×` |
| Illustrative `10 mg` peak (`30 ng/mL`)* | `71.7 nM` | `3.58 nM` | `1.43 nM` | `0.72 nM` | `0.36 nM` | `0.44–4.42×` | `0.004–0.036×` |
| Rat `10 mg/kg` PO `Cmax` (`95 ng/mL`) | `227 nM` | `11.4 nM` | `4.54 nM` | `2.27 nM` | `1.14 nM` | `1.40–14.0×` | `0.011–0.114×` |

*\*Note: Illustrative `10–30 ng/mL` bounds bracket typical high-RO plasma peaks (~12–50× PET `IC50`), strictly parametric since published `Lowe 2014` tabular `Cmax` values are paywalled.*

**Selectivity Inversion Proof (Using Verified `KOR Ki = 0.807–0.949 nM`):**
Even if wet-lab testing shows impressive **10–100 nM** ROCK2 potency (matching belumosudil/Y-27632):
- At `Cmax,u = ROCK2 IC50 = 100 nM` (50% target engagement): **KOR occupancy = `99.1–99.2%`** (`105–124×` more potent on KOR) and MOR occupancy reaches `~81–86%`!
- Even at `ROCK2 IC50 = 10 nM`: **KOR occupancy = `91.3–92.5%`** (`11–12×` KOR bias).
- At `ROCK2 IC50 = 500 nM` (fasudil-like): **KOR occupancy = `99.8%`** (`527–620×` KOR bias).
- **Chronic vs Pulse Feasibility:** With human `t1/2 = 30–40 h` (`PMID:24619932`), **pulse/intermittent PK separation is impossible** — trough concentrations sustain near-complete KOR blockade across dosing intervals.

---

## 4. Clinical Safety, Phase 3 Termination & Preclinical Liability Matrix

| Liability Domain | Evidence Status & Key Quantitative Data | Risk Level |
| :--- | :--- | :--- |
| **FTO / Patents** | `US7709522B2`/`US8173695B2`/`EP2252581B1` in force to **`2029-01-13`**; `US11998524B2`/`WO2023170547`/`WO2023170550` to **`~2042-03-07`**; 0 ROCK2 patents. | **HIGH** (near-term CoM; post-2029 polymorph design-around) |
| **Primary-Target (KOR) Counter-Screen** | Human KOR `Ki = 0.60–0.95 nM` (`Kb = 0.81 nM`); saturates CNS KOR at `10 mg` PO; MOR `16–23 nM`, partial slice block at `10 nM` (`PMID:33373369`). | **CRITICAL / FATAL** unless ROCK2 `Ki < 1 nM` |
| **Phase 3 Clinical Efficacy (MDD)** | J&J **terminated VENTURA Mar 2025**: `NCT05455684` LSMD `-0.9` (`p=0.467`); `NCT05550532` LSMD `-0.5` (`p=0.670`); `NCT06514742`, `NCT05518149`, `NCT06635135` terminated early. | Contextual (asset shelf-available if de-risked, but non-reimbursed) |
| **Pruritus (KOR-Antagonist Class AE)** | Reproducible across **every** Phase 2/3 trial: `NCT05455684` **`31/253` (12.3%) vs `6/258` (2.3%)**; `NCT05550532` **`25/217` (11.5%) vs `9/223` (4.0%)**; `NCT06514742` `5/52` vs `1/49`; `NCT05518149` `72/870` (8.3%); `NCT03559192` `5/85` (5.9%) vs `0/84` (`PMID:38649428`). | **MODERATE–HIGH** (dose-limiting at >10 mg) |
| **GI / Diarrhoea / Gastric Biopsy** | Diarrhoea elevated (`14/253` vs `8/258`, `17/217` vs `9/223`, `8.2%` vs `2.4%` Ph2). **`NCT04185051`** ran 4-week `25 mg QD` gastroscopy + gastric biopsy (**no results posted!**). | **MODERATE / DATA GAP** |
| **Hepatobiliary / DILI / Pancreatitis** | No ALT/AST signal in CT.gov `>=5%` tables; however `NCT05518149` (`n=870`) had acute cholecystitis (`1`), bile duct stone (`1`), acute pancreatitis FU (`1`), and `NCT05455684` (`n=253`) had acute pancreatitis (`1`). BSEP/DILI in vitro data **unpublished**. | **LOW–MODERATE / DATA GAP** |
| **hERG / QTc / Cardiac** | Dedicated Thorough QT study **`NCT05387759`** completed (**no results posted!**). In vitro hERG `IC50` **unpublished**; basic amine + `aLogP 5.67` flags **CAD/hERG risk**. | **MODERATE–HIGH / DATA GAP** |
| **Psychiatric / Suicidality** | `NCT05518149` (`n=870` OL): `1` completed suicide, `2` suicidal ideation SAEs, `2` intentional overdose; `NCT05455684`: `1` suicidal behaviour SAE (MDD-confounded). | **LOW–MODERATE** (monitor in elderly/aging cohorts) |
| **AMES / Genotox / CYP DDI** | Public AMES/micronucleus, CYP3A4/2D6, P-gp/BCRP data **absent**; `NCT05197062` (`14C` ADME + `M3` metabolite) **no results posted**; ethanol DDI clean (`PMID:24619932`). | **DATA GAP** |
| **Physicochemical / Assay Interference** | `aLogP 5.67`, `TPSA 55.56 Å²`, `MW 418.51` — **fails Pfizer 3/75 & GSK 4/400**; colloidal aggregation risk at `µM`. | **MODERATE–HIGH** |

---

## 5. Required De-Risking Gates (Before Any In Vivo Work)

1. **Biochemical ROCK2/ROCK1 Assay (with Detergent):** Test `CHEMBL1921847` *(S)*, `CHEMBL1921848` *(R)*, and belumosudil/Y-27632 controls in ATP-Km ROCK2/ROCK1 enzymatic + NanoBRET cellular target-engagement assays **± `0.01%` Triton X-100** (rules out aggregation). **Hard Kill Gate:** drop immediately if `ROCK2 IC50 > 50 nM` (or even `> 5 nM` given `KOR Ki ~0.8 nM` unless a ROCK2-selective SAR series decoupling the basic amine/KOR pharmacophore is pursued).
2. **Enantiomer & Kinase-Panel Counter-Screen:** Compare *(S)* vs *(R)* eudismic ratio on ROCK2; confirm hinge-independent binding by **X-ray/cryo-EM or ATP-competition shift**; run Eurofins/DiscoverX kinome panel (`>=100` kinases including PKA/PKG/PRK2/LIMK).
3. **Safety/PK Gap Closure:** Measure patch-clamp **hERG `IC50`**, **human `fu,p` (equilibrium dialysis)**, **CYP3A4/2D6 inhibition + TDI**, **BSEP**, and **microsomal metabolite ID (`M3`)**, and retrieve CSR/summary disclosures for `NCT05387759` (TQT), `NCT04185051` (gastric biopsy), and `NCT05197062` (`14C` ADME) before any dose-escalation or repurposing licensing decision.
4. **IP Strategy:** If potent ROCK2 activity (`<50 nM`) is unexpectedly confirmed, execute **de novo medicinal chemistry** (reduce `cLogP` <3.5, abolish KOR basic-amine salt bridge, add hinge-binding moiety, escape `US7709522B2` / `US11998524B2` claims) rather than attempting direct repurposing of aticaprant.