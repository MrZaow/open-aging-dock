# Primary Audit Dossier: Troglitazone (`CHEMBL408`) vs. 15-PGDH (`CHEMBL1293255`)

**Task ID:** `15pgdh_CHEMBL408` | **Audit Tier:** Tier 1 `primary_audit`  
**Verdict / Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**  
*(Disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens)*

---

## 1. Executive Summary

Troglitazone (formerly **Rezulin**, CAS **`97322-87-7`**, `CHEMBL408`) is a **first-generation thiazolidinedione (TZD) PPARγ agonist** withdrawn worldwide in **2000** (UK market pull December 1997; US FDA withdrawal March 2000) due to **severe, unpredictable idiosyncratic drug-induced liver injury (DILI) and fatal acute liver failure** (`PMID:12681458`). Although consensus docking predicts high affinity for human NAD⁺-dependent 15-hydroxyprostaglandin dehydrogenase (15-PGDH; `CHEMBL1293255`, UniProt `P15428`, EC `1.1.1.141`) at **`-10.067 kcal/mol`** (`Kd ≈ 41.8 nM` at 298 K; `80.6 nM` at 310 K), multi-source verification decisively disqualifies this repurposing hypothesis on **four independent grounds**:

1. **Disqualifying clinical hepatotoxicity:** **94 FDA-reported liver failure cases** (89 acute, 5 chronic; **67% female** in acute cases; only **13%** recovered without liver transplant or death, `PMID:12681458`), with post-marketing reviews citing **~63 fatalities** and **1.9%** ALT >3× ULN in clinical trials (vs. 0.6% placebo).
2. **Severe docking overestimate & lack of scaffold novelty:** TZDs are a **well-published 15-PGDH inhibitor class** since 2002 (`PMID:12220539`). Experimentally, troglitazone is an ultra-weak inhibitor of human 15-PGDH (**50% inhibition at `0.34 mM` / `340 µM`**, BRENDA `EC 1.1.1.141`) — **~8,130-fold weaker** than the docking-derived `Kd` (`~5.3 kcal/mol` scoring error).
3. **Unbridgeable unbound PK gap (`>4,500-fold`):** Despite `40–50%` oral bioavailability, **>99% plasma protein binding** (`fu < 0.01`) limits unbound `Cmax,u` to **`<31.7–49.8 nM`** at 400 mg/day (**`<74.7 nM`** at max 600 mg/day) — **4,550× to 10,700× below** the experimental human 15-PGDH `IC50` (`340 µM`), while total hepatic concentrations squarely engage **BSEP/ABCB11** and **bile acid amidation** toxicity targets (`0.23–6.9 µM`).
4. **Mechanistically opposing primary pharmacology:** Troglitazone potently activates **PPARγ** (`CHEMBL235`, `Ki = 302 nM`), which **transcriptionally upregulates 15-PGDH expression** (e.g., rosiglitazone, `PMID:34485865`), directly counteracting the pro-regenerative PGE₂ elevation sought in geroscience (`PMID:33303683`).

---

## 2. Structural Identity, Chemical Properties & Target Novelty

| Property | Verified Value | Source |
| :--- | :--- | :--- |
| **Preferred Name / Former Brands** | Troglitazone (*Rezulin*, *Romozin*, *Prelay*; `CS-045`, `CI-991`, `GR-92132X`) | ChEMBL `CHEMBL408` |
| **CAS Number / FDA NDA** | **`97322-87-7`** / **`NDA 020720`** (approved Jan/Mar 1997; withdrawn Mar 2000) | FDA / literature |
| **Molecular Formula / MW** | `C24H27NO5S` / **`441.55 g/mol`** (freebase; 31 heavy atoms) | ChEMBL `CHEMBL408` |
| **SMILES** | `Cc1c(C)c2c(c(C)c1O)CCC(C)(COc1ccc(CC3SC(=O)NC3=O)cc1)O2` | Task / ChEMBL |
| **Physicochemical Profile** | `ALogP 4.37`, `TPSA 84.86 Å²`, `HBD 2`, `HBA 6`, `RTB 5`, `Ro5 violations: 0`, `QED 0.72` | ChEMBL (`0.7166` task) |
| **Regulatory Status** | **`withdrawn_flag: true`**, `max_phase: 4.0` *(Note: ChEMBL encodes `black_box_warning: 0` due to historical withdrawal overriding current label status; FDA mandated a Boxed Warning in late 1997 prior to withdrawal)* | ChEMBL / FDA |
| **NP-Likeness / Origin** | Fully synthetic TZD bearing a vitamin-E-like α-tocopherol chromanol moiety (`np_likeness_score: 1.04`; ChEMBL tags `natural_product: 1`) | ChEMBL |

### PubMed / EuropePMC & ChEMBL Novelty Check vs. 15-PGDH (`CHEMBL1293255`)
- **Pre-existing TZD class precedent (Low Novelty):** Cho & Tai (`PMID:12220539`, *Arch Biochem Biophys* 2002) established **2,4-thiazolidinediones** as a canonical class of NAD⁺-dependent 15-PGDH inhibitors. Analog **CT-8** (5-[4-(cyclohexylethoxy)benzylidene]-2,4-TZD) displayed **non-competitive inhibition vs. NAD⁺** and **uncompetitive inhibition vs. PGE₂**, occupying an allosteric/cofactor-adjacent site where *N*-methylation abolished activity.
- **ChEMBL 15-PGDH benchmarking (`CHEMBL1293255`, UniProt `P15428`):**
  - **Troglitazone (`CHEMBL408`):** **0 records** directly in `CHEMBL1293255` across `1,061` ChEMBL activities.
  - **BRENDA (`EC 1.1.1.141`, *Homo sapiens*):** Troglitazone achieves **50% inhibition at `0.34 mM` (`340 µM`)** *(note: a separate `0.15 mM` entry for rabbit 15-PGDH corresponds to Zn²⁺, not troglitazone)*.
  - **Ciglitazone (`CHEMBL1398683`):** `Potency = 4,466.8 nM` (`pChEMBL 5.35`, `CHEMBL1201862`).
  - **Rosiglitazone (`CHEMBL121`):** `Potency = 28,183.8 nM` (`pChEMBL 4.55`, `CHEMBL1201862`).
  - **Pioglitazone (`CHEMBL595`):** 0 records in `CHEMBL1293255`.
  - **Optimized benzylidene-TZDs:** `PMID:21650226` (`CHEMBL1799939`, *J Med Chem* 2011) achieved **`IC50 = 8, 19, 25 nM`** (e.g., `CHEMBL1800138` = `25 nM`, `CHEMBL599406` = `51 nM`); `PMID:25458900` (2014) reached **`IC50 = 45 nM`**, increasing cellular PGE₂ ~8-fold.
  - **Benchmark geroscience probe `SW033291` (`CHEMBL4061483`):** **`Ki = 0.1 nM`**, **`IC50 = 2.2 nM`** (`CHEMBL4049436`, `CHEMBL5214995`), rejuvenating aged skeletal muscle mass and strength in vivo (`PMID:33303683`, *Science* 2021; reviewed `PMID:43176735`, *Molecules* 2026).
- **Geroscience mechanistic conflict:** Beyond direct weak inhibition, TZD **PPARγ agonism** transcriptionally **induces *HPGD*/15-PGDH** in multiple cell lineages (e.g., rosiglitazone in pituitary adenoma and liver, `PMID:34485865`, *iScience* 2021), which *accelerates* PGE₂ clearance—opposite to the therapeutic objective of inhibiting the "gerozyme" 15-PGDH.

---

## 3. Structural Pose & Docking-vs-Experiment SAR Analysis

- **Docked metrics:** `consensus = -10.067 kcal/mol` (`conf1 = -10.526`, `conf2 = -9.608 kcal/mol`), `18` contacts, only `2` polar contacts, `max_tanimoto = 0.2625` (low fingerprint similarity reflects the bulky 2,5,7,8-tetramethylchroman-6-ol ring vs. planar benzylidene-TZDs or thienopyridines like SW033291).
- **Contact mapping against UniProt `P15428` catalytic/cofactor sites:**
  - Reported contacts: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`.
  - **Verified UniProt `P15428` annotation:** Catalytic proton acceptor = **`TYR151`**; substrate-binding = **`SER138`**, **`GLN148`**; NAD⁺-binding = `12–20, 36–37, 63–65, 91, 151–155, 186–188`.
  - Thus, the pose contacts substrate residue **`GLN148`** and packs alongside **`NAD302_A`** and the hydrophobic channel (`LEU139`, `MET143`, `ILE190`, `LEU191`, `ILE194`, `MET213`), adjacent to `SER138`/`GLY184–188`, **but lacks key polar anchoring to catalytic `TYR151`/`SER138`** (`2` polar contacts total vs. 18 total).
- **Why docking overestimates affinity by `~8,130-fold` (`~5.3 kcal/mol`):** Lipophilic scoring bias (`ALogP 4.37`, 31 heavy atoms) rewards buried nonpolar contacts with the chroman tail while under-penalizing desolvation of the chromanol OH and TZD imide, absence of an *exo*-benzylidene linker (`C5=C` required for planar tight fit in `PMID:12220539`), and dynamic/allosteric NAD⁺-coupled enzyme conformational states.

---

## 4. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL408`)

| Target (ChEMBL ID) | Assay / Metric | Potency | Translational / Safety Relevance |
| :--- | :--- | :--- | :--- |
| **15-PGDH (`CHEMBL1293255`)** | Human enzyme (BRENDA `EC 1.1.1.141`) | **`IC50 ≈ 340 µM`** (`0.34 mM`) | Primary audit target; ultra-weak, >4,500× above `Cmax,u` |
| **PPARγ (`CHEMBL235`)** | Binding `Ki` / Functional `EC50` | **`302 nM`** / `537–550 nM` | Primary pharmacology; *induces* 15-PGDH transcription |
| **3T3-L1 (`CHEMBL614510`)** | Cellular adipogenesis `EC50` | **`130 nM`** | Drives adipogenesis, fluid retention, weight gain |
| **BSEP / ABCB11 (`CHEMBL6020`)** | Human vesicle `IC50` (`AC50`) | **`2.7–6.9 µM`** (`5.01 µM`) | **Key DILI driver** (cholestasis); cell DHF `66.4 µM` |
| **Rat Bsep (`CHEMBL2073674`)** | Parent `Ki` / **`M1` sulfate `Ki`** | `1.3 µM` / **`0.23 µM`** | `M1` accumulates in liver (`IC50 = 0.4–0.6 µM`, `PMID:11557132`) |
| **BA Amidation (human hep.)** | CDCA / DCA conjugation `IC50` | **`5 µM` / `3 µM`** | Unique vs. pioglitazone; toxic BA retention (`PMID:28486596`) |
| **MAPK1 / ERK2 (`CHEMBL4040`)** | Biochemical `IC50` | **`1.24 µM`** | Off-target kinase modulation (`pChEMBL 5.91`) |
| **MGL / MAGL** | Human lysate NPA `IC50` | **`1.1 µM`** | Endocannabinoid hydrolysis inhibition (`PMID:20735405`) |
| **CYP2C9 (`CHEMBL3397`)** | Inhibition `IC50` | **`4.0 µM`** | Clinical DDI risk (e.g., warfarin, NSAIDs) |
| **CYP3A4 (`CHEMBL340`)** | Induction (`FC 5.5`; `<50% @ 10 µM`) | **Potent inducer** | Lowers statins, cyclosporine, oral contraceptives (`PMID:10496299`) |
| **FXR (`CHEMBL2047`)** | `AC50` (1 active / 3 inactive) | `3.7 µM` / `>30 µM` | Weak/inconsistent bile-acid receptor signal |
| **hERG (`CHEMBL240`)** | Channel block `IC50` / `AC50` | `<50% @ 10 µM` / `>30 µM` | Low direct QT/hERG risk |
| **Gαq (`GNAQ`)** | GTPγS nucleotide exchange `IC50` | **`~31.7 µM`** | Direct binding, blocks GDP release (`PMID:40706404`) |

---

## 5. Human Oral Pharmacokinetics, Delivery & Free-Concentration Math

| PK / Delivery Parameter | Value (Human, Oral) | Source / Notes |
| :--- | :--- | :--- |
| **Historical Clinical Dose** | `200–600 mg` PO once daily with meals | FDA `NDA 020720`; linear PK (`PMID:10496299`) |
| **Oral Bioavailability (`%F`)** | **`40–50%`** (food increases absorption **`+30–80%`**) | `PMID:10496299`; cholestyramine cuts absorption by `70%` |
| **First-Pass Metabolism** | Extensive hepatic **sulfation (`M1`, major)**, **oxidation to quinone (`M3`, major)**, **glucuronidation (`M2`, minor)** | Hepatic impairment raises parent `+30%`, `M1` **`4×`**, `M3` **`2×`** (`PMID:10496299`) |
| **Excretion / `t1/2` / `Vd/F` / `CL/F`** | `~88%` fecal / `~3%` urinary; **`t1/2 = 7.6–24 h`** (FDA label `16–34 h`); `Vd/F = 10.5–26.5 L/kg`; `CL/F = 461–558 mL/min` | FDA `NDA 020720` / `PMID:10496299` |
| **Plasma Protein Binding (`fu`)** | **`>99%`** bound (albumin); **`fu < 0.01`** | FDA `NDA 020720` |
| **Total `Cmax` (`400 mg` dose)** | Fasting `~1.1 µg/mL` (`2.49 µM`); typical/fed steady-state **`1.4–2.2 µg/mL`** (**`3.17–4.98 µM`**; mean `1.7 µg/mL` = `3.85 µM`) | `tmax = 2–3.3 h`; linear to `600 mg` (`~2.1–3.3 µg/mL` = **`4.76–7.47 µM`**) |
| **Unbound `Cmax,u` (`fu < 0.01`)** | `400 mg`: **`<31.7–49.8 nM`** (`<0.032–0.050 µM`); `600 mg`: **`<47.6–74.7 nM`** (`<0.048–0.075 µM`) | Computed using `MW = 441.55 g/mol` |
| **BBB / CNS Penetration** | Lipophilic (`ALogP 4.37`) but interacts with & inhibits **P-gp (`ABCB1`)** and **BCRP (`ABCG2`)**; no quantified human CSF `Kp,uu` | Delivery reformulation cannot solve intrinsic hepatic/BSEP toxicity |

### Explicit Free-Concentration Margin Calculation
- **Experimental human 15-PGDH (`IC50 = 340 µM`):**
  - At `400 mg/day` (`Cmax,u < 0.0317–0.0498 µM`): `Cmax,u / IC50` = **`0.000093–0.000146`** (**`6,827×` to `10,726×` below `IC50`**).
  - At `600 mg/day` (`Cmax,u < 0.0747 µM`): `Cmax,u / IC50` = **`0.000220`** (**`4,552×` below `IC50`**).
- **Predicted docking (`Kd = 41.8 nM` at 298 K; `80.6 nM` at 310 K):** Even under the refuted docking value, `Cmax,u / Kd` at 400 mg would barely approach **`0.76–1.19`**, whereas **liver-concentrated parent + `M1` sulfate** exceed `BSEP` `Ki` (`0.23 µM`) by **orders of magnitude**, guaranteeing an inverted safety index.
- **Note on delivery:** Reformulation (phytosome/liposomal/sublingual) is **futile and contraindicated**: oral absorption is already `40–50%` (`+30–80%` with food), and systemic exposure directly feeds hepatic sulfation (`M1`) and quinone bioactivation (`M3`).

---

## 6. Comprehensive Clinical Safety & Regimen Assessment

| Safety Domain | Verified Finding | Regimen Impact |
| :--- | :--- | :--- |
| **Hepatotoxicity / DILI** | **Withdrawn globally (2000)**; `ALT >3× ULN` in `1.9%` (vs. `0.6%` placebo), `>10× ULN` in `0.5%`; **94 FDA liver failure cases** (89 acute, 5 chronic; only `13%` transplant-free survival, `PMID:12681458`). Delayed onset (~3 mo mean), failure of monthly LFT monitoring. Driven by BSEP (`PMID:11179459`), BA amidation blockade (`PMID:28486596`), reactive `M3` quinone, mitochondrial & immune-mediated IDILI (`PMID:25068506`, `PMID:38659594`, `PMID:38873410`, `PMID:39105737`, `PMID:33737635`). | **Absolute contraindication** |
| **Cardiovascular / hERG** | Low direct hERG block (`AC50 > 30 µM`, `CHEMBL240`), but **TZD class fluid retention, peripheral edema, and congestive heart failure** exacerbation. | Moderate–High |
| **CYP / DDI Liability** | **Strong CYP3A4 inducer** (reduces cyclosporine, atorvastatin, terfenadine, oral contraceptives, `PMID:10496299`); **CYP2C9 inhibitor** (`IC50 = 4.0 µM`, `CHEMBL3397`); P-gp/BCRP inhibitor. | High |
| **Carcinogenicity / Bone / Repro** | 104-week rodent bioassays: **hemangiosarcomas** and hepatocellular carcinomas at high doses; TZD class **fracture risk** (`NCT01055223`); historical FDA **Pregnancy Category B** (reduced fetal/offspring weight at maternally toxic doses; human use not recommended). | High (chronic) |
| **Clinical Trials Context** | `NCT00003058` (Phase 2 liposarcoma, completed); safety/class comparator studies (`NCT01055223`, `NCT02475499`, `NCT03492580`). | Historical only |

**Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** — Idiosyncratic fulminant hepatotoxicity occurs unpredictably despite monitoring, and **no safe intermittent pulse window** exists when hepatic `M1` sulfate/reactive-metabolite pathways drive cumulative bile-acid/immune injury.

---

## 7. Commercial Access & Actionable Recommendation

- **CAS:** `97322-87-7` | **OTC / Generic Status:** **None — globally withdrawn** from prescription and OTC human markets.
- **Research Reagent Availability:** Available strictly for *in vitro*/preclinical use (not for human use) from **Sigma-Aldrich** (`T2573`, `648469`), **Cayman Chemical** (`71750`), and **Selleckchem** (`S8432`). Note its widespread modern use as a **gold-standard positive control for DILI**, *not* a therapeutic candidate.
- **Recommendation:** **Halt progression immediately** for `15pgdh_CHEMBL408`. If pursuing 15-PGDH inhibition for sarcopenia/aging, prioritize **non-TZD, non-PPARγ-activating, liver-safe chemotypes** benchmarked against **`SW033291` (`CHEMBL4061483`, `Ki = 0.1 nM`)** or modern clinical-stage non-TZD scaffolds rather than any chroman-TZD derivative.