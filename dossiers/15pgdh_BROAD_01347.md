# OpenAgingLab Tier 1 Primary Audit — Darglitazone (`BROAD_01347`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable as either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, `UniProt: P15428`, 266 aa; `PDB: 2GDZ` [1.65 Å], `PDB: 8FD8` [3.3 Å])  
**Candidate:** Darglitazone (`CP-86325` / `CP-86,325`, Pfizer; free acid CAS `141200-24-0`, `CHEMBL55624`, `PubChem CID: 60870`, `DrugBank: DB14034`, `UNII: AVP9C03Z3K`, `InChIKey: QQKNSPHAFATFNQ-UHFFFAOYSA-N`; clinical sodium salt `CP-86,325-2`, CAS `141683-98-9`, `CHEMBL2106162`, `CID: 23707497`, `UNII: A1P35HS4XI`)  
**SMILES:** `Cc1oc(-c2ccccc2)nc1CCC(=O)c1ccc(CC2SC(=O)NC2=O)cc1` (racemic 2,4-thiazolidinedione; USAN 1993)

> **Executive Summary:** Darglitazone is a **discontinued Phase 2** ultra-potent PPARγ full agonist (~200× more potent than ciglitazone) of the 2,4-thiazolidinedione (TZD) class. Although darglitazone itself has not been experimentally tested against 15-PGDH, the **TZD chemotype is a well-known 15-PGDH inhibitor scaffold (since 2002)** that simultaneously triggers a **PPARγ-dependent transcriptional paradox** (upregulating 15-PGDH protein and suppressing PGE₂ synthesis). More decisively, darglitazone carries **unacceptable translational toxicity**: dose-dependent **life-threatening hydrothorax and mortality in primates**, **OXPHOS Complex IV mitochondrial inhibition** (clustering with withdrawn hepatotoxin troglitazone), **cancellous and cortical bone loss** (directly opposing musculoskeletal aging goals), **CYP2C9/2C19/3A4/3A7 inhibition**, and **TZD-class heart failure/edema liability**. First-principles unbound PK modeling at its tested human oral dose (25 mg QD) places `Cmax,u` at **2.7–42.5 nM** — **63× to >10,000× below** known TZD-class 15-PGDH `IC50` values (2.7–28.2 µM), while **fully saturating PPARγ** (`ID50 ≈ 10 nM`).

---

## 1. Literature Novelty, ChEMBL Pharmacology & Structural Assessment

### 1.1 Novelty vs. 15-PGDH (`HPGD`)
- **Direct molecule novelty (True but narrow):** Zero PubMed hits (`n = 0`) link `darglitazone`/`CP-86325` to `15-PGDH`/`HPGD`. One EuropePMC full-text hit (`PMID: 23158586`, *Genome Biol* 2012) is an unrelated *Chlamydomonas reinhardtii* algal phenotypic screen. `CHEMBL55624` lists **20 bioactivities total** (none on `CHEMBL1293255`), and `CHEMBL2106162` (sodium salt) lists **0**. Neither `CID 60870` nor `CID 23707497` appears active (or present in `AID 2429` output) in NCGC 15-PGDH qHTS screens (`AID 2429`, `2407`, `2427`, `1996`, `894`).
- **Chemotype novelty (LOW — established scaffold since 2002):** Cho & Tai demonstrated that **2,4-thiazolidinediones are direct NAD⁺-dependent 15-PGDH inhibitors** (`PMID: 12220539`, *Arch Biochem Biophys* 2002; 405:247-51; `PMID: 12468268`, *Prostaglandins Leukot Essent Fatty Acids* 2002; 67:461-5), acting **uncompetitively vs. PGE₂ and noncompetitively vs. NAD⁺** at a regulatory site overlapping imipramine. Free TZD `N–H` acidity is essential (N-methylation abolishes activity; `PMID: 12220539`, `20122835`).
- **Benchmarking in `CHEMBL1293255` (783 `IC50` records down to 0.05 nM, e.g., `CHEMBL6151495`, `CHEMBL6170291`):**

| Compound (ChEMBL / Ref) | Chemotype / Class | 15-PGDH Potency | PPARγ Potency (ChEMBL235 / Lit.) | Aging / Clinical Status |
| :--- | :--- | :--- | :--- | :--- |
| **Darglitazone** (`CHEMBL55624`) | Saturated 2,4-TZD (Pfizer) | Not measured *(docking `Kd` ≈ 38–74 nM est.)* | `ID50 ≈ 10 nM` (`β3-AR`, `PMID: 11118014`); ~200× ciglitazone (`PMID: 12626651`) | Phase 2 discontinued; never approved |
| **Ciglitazone** (`CHEMBL1398683`) | Saturated 2,4-TZD | `IC50 = 2.7 µM` (`PMID: 12468268`); qHTS `4.47 µM` (`CHEMBL1614038`, `pChEMBL 5.35`) | Prototype PPARγ agonist | Preclinical / abandoned (cataracts `PMID: 15523002`) |
| **Rosiglitazone** (`CHEMBL121`) | Saturated 2,4-TZD | qHTS `28.18 µM` (`CHEMBL1201862`) | `IC50 = 200–250 nM`; `EC50 = 20–160 nM` | Restricted/withdrawn 2010 (CV risk) |
| **Pioglitazone** (`CHEMBL595`) | Saturated 2,4-TZD | Active in rat gastric mucosa (`PMID: 23884819`); 0 ChEMBL `CHEMBL1293255` rows | `IC50 = 800–7,400 nM`; `EC50 = 580–589 nM` | Approved; FDA Boxed Warning (CHF) |
| **Troglitazone** (`CHEMBL408`) | Saturated 2,4-TZD | 0 ChEMBL `CHEMBL1293255` rows | `IC50 = 300–1,285 nM`; `EC50 = 537–550 nM` | Withdrawn 1997 (fatal hepatotoxicity) |
| **TZD leads** (TD191 / Wu 2011) | 5-Benzylidene-2,4-TZD | `IC50 = 4 nM` (`PMID: 25801150`); `8–25 nM` (`PMID: 21650226`) | Designed for 15-PGDH selectivity | Preclinical wound healing |
| **SW033291** (`CHEMBL4061483`) | Non-TZD thienopyridine | `Ki = 0.1 nM`; `IC50 = 1.23–2.53 nM` (`CHEMBL4049436`, `5726493`, `5726509`) | None reported (selective probe) | Preclinical regeneration (`PMID: 26068857`, `33303683`) |
| **HW201877** (`PMID: 40568827`) | Non-TZD naphthyridine | `IC50 = 3.6 nM` (oral, *J Med Chem* 2025) | None reported | Preclinical IBD/IPF |

### 1.2 Bidirectional Mechanistic Paradox (PPARγ vs. Direct 15-PGDH Inhibition)
In aging biology (sarcopenia, osteoarthritis, HSC aging; `PMID: 33303683`, `43176735`), the therapeutic goal is **sustained *inhibition* of 15-PGDH to elevate local PGE₂**. However, PPARγ agonists frequently do the **opposite** at the transcriptional level:
- **Hazra et al. (`PMID: 17412838`, *Mol Pharmacol* 2007):** Pioglitazone and rosiglitazone *upregulate* 15-PGDH and decrease PGE₂ in NSCLC cells (note: GW9662-insensitive in that cell context).
- **Zhang et al. (`PMID: 34485865`, *iScience* 2021) & *PLoS One* 2015 (`PMID: 26244663`):** Ligand-activated PPARγ *directly induces 15-PGDH expression*, depleting PGE₂ in pituitary adenoma, liver, and bronchial epithelial models.
- **Rosiglitazone also suppresses renal `mPGES-1`/PGE₂ by 57%** (`PMID: 24489534`). Conversely, pioglitazone reduced 15-PGDH activity in murine CML (`PMID: 28115365`).  
Because darglitazone engages PPARγ at **~10 nM** (`PMID: 11118014`) — orders of magnitude below TZD enzymatic 15-PGDH `IC50`s (2.7–28 µM) — **net in vivo PGE₂ modulation would be dominated by PPARγ transcriptional remodeling rather than direct enzymatic blockade.**

### 1.3 Docking Pose, Physicochemistry & Other ChEMBL/PubChem Activities
- **Docking (`consensus_kcal = -10.121 kcal/mol`; `conf1 = -10.691`, `conf2 = -9.551`):** Thermodynamics ($\Delta G = RT \ln K_d$) yield estimated `Kd` = **38.1 nM** (range 14.6–99.8 nM) at 298.15 K and **73.8 nM** (range 29.3–186.2 nM) at 310.15 K. Scoring functions typically over-predict affinity of lipophilic acids (`XLogP = 4.1`, `ALogP = 4.36`, `MW = 420.49`) relative to empirical TZD `IC50`s (`2.7–28 µM`).
- **Binding-site mapping vs. `UniProt P15428`:** Predicted contacts (16 total, 3 polar) include **`GLN148_A`** (annotated **substrate-binding site**), **`LEU139_A`** (adjacent to catalytic `Ser138`), **`NAD302_A`**, and the hydrophobic helix/loop **`PRO183_A, GLY184_A, PHE185_A, ILE190_A, LEU191_A, ILE194_A`** (flanking the annotated `NAD(+)`-binding loop aa 186–188; `MET143_A` also contacted). Pose plausibly engages the substrate/cofactor pocket (`max_tanimoto = 0.2208` reflects scarcity of TZD scaffolds in the reference 15-PGDH training set, not true scaffold novelty).
- **Physicochemical properties:** Formula `C23H20N2O4S`, `MW = 420.49`, `XLogP = 4.1` (PubChem) / `ALogP = 4.36` (ChEMBL), `HBD = 1`, `HBA = 6`, `RTB = 7`, `TPSA = 89.27 Å²` (ChEMBL) / `115 Å²` (PubChem, includes thioether sulfur), `QED = 0.57`, Lipinski Ro5 violations = 0, `oral = false` (never marketed).
- **Other ChEMBL entries (`CHEMBL55624`):** In vivo euglycemia in *ob/ob* mice (83–100% glucose normalization; Hulin et al., *J Med Chem* 1992; 35:1853-64, `PMID: 1588563` / `CHEMBL1126043`) and STZ rats (`CHEMBL5260796`, 80%); weak off-target screens: SARS-CoV-2 Caco-2 50.3% @ 10 µM (`CHEMBL4303835`; 0% in Vero-6; `EC50 = 5.36 µM` in `PMID: 36244310`), 3CLpro 15.2% @ 20 µM (`CHEMBL4523582`), HDAC6 5.8–20.7% (`CHEMBL1865`), Ebola entry qHTS `AC50 = 8.9–10.0 µM` (`CHEMBL1201862`).

---

## 2. Human Oral Pharmacokinetics, Delivery & Free-Concentration Math

### 2.1 Human Clinical Exposure & PK Data Gaps
- **Clinical trials:** **0** studies on ClinicalTrials.gov (`darglitazone`, `CP-86325`, `CP-86,325`). Only **1 peer-reviewed human efficacy trial** exists in PubMed: **Chaiken et al. (`PMID: 8582540`, *Diabetologia* 1995; 38:1307-12)** — double-blind, placebo-controlled, **25 mg QD PO × 14 days** in 19 obese NIDDM patients (`n = 9` active, `n = 10` placebo). Oral absorption and potent PD were demonstrated: 24-h glucose AUC ↓ (`292.8 ± 31.2` → `235.2 ± 21.6 mmol·h⁻¹·L⁻¹`, `p = 0.002`), insulin AUC ↓ (`1,027.2 ± 254.4` → `765.6 ± 170.4 µU·h⁻¹·L⁻¹`, `p = 0.045`), NEFA AUC ↓50% (`p = 0.002`), serum TG ↓`25.9 ± 6.2%` vs. `-3.9 ± 4.8%` (`p = 0.012`).
- **Disclosed human PK parameters:** **Exact human `%F`, `Cmax`, `AUC`, `t1/2`, `Vd`, plasma protein binding (`fu`), and human metabolic clearance (UGT/SULT/CYP) for darglitazone were NEVER publicly disclosed** in PubMed, EuropePMC, or FDA/EMA databases (program terminated after Phase 2).
- **Class benchmark (Pioglitazone, FDA Label & `PMID: 11594240`, *Int J Clin Pract Suppl* 2001):** `%F = 83%`, `Tmax ~ 1.5–2 h`, `t1/2 ~ 9 h` (parent; active M-III/M-IV extend action), `Vd/F = 0.63 ± 0.41 L/kg`, `PPB > 99%` (`fu < 0.01`, albumin). Rosiglitazone (`PMID: 12182252`) also shows near-complete oral absorption and extensive albumin binding. Acidic lipophilic TZDs uniformly exhibit `fu ≤ 0.01` (`0.002–0.01`).
- **CNS/BBB note:** Darglitazone `1 mg/kg × 7 d` reduced cerebral hypoxia-ischemia infarct size in diabetic *ob/ob* mice (`30 ± 13%` → `3.3 ± 1.6%`, `PMID: 19861974`), indicating systemic-to-CNS activity (likely metabolic/anti-inflammatory + partial passive permeability given `XLogP = 4.1`, `HBD = 1`, though high albumin binding limits free brain exposure).
- **Delivery conclusion:** Oral absorption is **NOT** the translational bottleneck — 25 mg QD already produces robust human PD. Phytosome, liposomal, or sublingual formulations would **increase systemic exposure and toxicity** without resolving PPARγ off-target dominance.

### 2.2 Quantitative Free-Concentration (`Cmax,u`) Bound Analysis (25 mg PO QD, `MW = 420.49`)
Assuming single-dose absolute ceiling ($F = 1.0$, instantaneous absorption, no accumulation; $C_{\max,\text{tot}} \le D/V_d$):

| Scenario (`Vd/F` basis) | `Cmax,tot` Ceiling | Assumed `fu` (PPB) | `Cmax,u` Ceiling | vs. TZD 15-PGDH `IC50` (2.7–28.2 µM) | vs. Docked `Kd` (38–74 nM) | vs. PPARγ `ID50` (10 nM) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Pioglitazone-like** `44.1 L` (`0.63 L/kg`, 70 kg) | 566.9 ng/mL (`1.35 µM`) | `0.01` (99%) | **13.5 nM** | **0.0005–0.005×** | 0.18–0.36× | **1.35×** (active) |
| **Pioglitazone-like** `44.1 L` | 566.9 ng/mL (`1.35 µM`) | `0.002` (99.8%) | **2.7 nM** | **0.0001–0.001×** | 0.04–0.07× | 0.27× |
| **Low-Vd bound** `14.0 L` (`0.20 L/kg`) | 1,785.7 ng/mL (`4.25 µM`) | `0.01` (99%) | **42.5 nM** | **0.0015–0.016×** | 0.57–1.11× | **4.25×** (saturating) |
| **Low-Vd bound** `14.0 L` | 1,785.7 ng/mL (`4.25 µM`) | `0.002` (99.8%) | **8.5 nM** | **0.0003–0.003×** | 0.11–0.22× | 0.85× |

**Interpretation:** Even under favorable ceiling assumptions, `Cmax,u` falls **63× to >10,000× short** of validated TZD-class 15-PGDH `IC50`s (and still largely sub-stoichiometric vs. optimistic Vina-derived `Kd`), while achieving **0.3–4.3× PPARγ `ID50`** — guaranteeing full PPARγ pharmacology and toxicity before direct 15-PGDH target engagement.

---

## 3. Clinical Safety, Toxicology & DDI Profile (`REJECTED_CLINICAL_SAFETY`)

| Safety / PK Domain | Verified Evidence & Quantitative Readout | Source / Identifier | Severity |
| :--- | :--- | :--- | :--- |
| **Primate / Rodent Lethality & Edema** | Rats (1, 5, 50 mg/kg/d) & cynomolgus monkeys (50, 75, 100 mg/kg/d): BAT/TBAT & WAT hyperplasia/firmness, **life-threatening lymphatic hydrothorax**, **morbidity/mortality in monkeys**, peripheral/pulmonary edema, RBC decline (hemodilution/anemia), ovarian follicular atresia. **Human edema/hemodilution explicitly noted.** | Aleo et al., *JPET* 2003; `PMID: 12626651` | **CRITICAL** |
| **Mitochondrial / DILI Risk** | Disrupts isolated rat liver mitochondrial respiration; **predominantly inhibits OXPHOS Complex IV**, clustering with **ciglitazone & troglitazone** (withdrawn 1997 for hepatic necrosis/failure; `CHEMBL408` drug warnings). Additive impairment with co-dosed statins/fibrates. | Nadanaciva et al., *TAAP* 2007; `PMID: 17658574` | **HIGH** |
| **Bone / Skeletal Toxicity** | Mice (`10 mg/kg/d` PO, 2–8 wk): marrow adiposity ↑, osteoclasts ↑, osteoblasts ↓, **cancellous (femur/lumbar vertebra) & endocortical cortical bone loss** — directly opposes sarcopenia/OA aging goals. | Li et al., *Bone* 2006; `PMID: 16759917` | **HIGH** |
| **Regulatory / Class Warnings** | Discontinued post-Phase 2 (never approved; `withdrawn_flag: false` in ChEMBL only reflects non-approval). All TZDs carry **FDA Boxed Warning: Congestive Heart Failure** (`pioglitazone` label); **rosiglitazone** withdrawn/restricted 2010 (CV risk, `CHEMBL121`). | ChEMBL, openFDA, `PMID: 8582540` | **CRITICAL** |
| **CYP Inhibition / DDI** | `CYP3A7` `AC50 = 1.38 µM` (`AID 1963596`); `CYP3A4` `AC50 = 2.75 µM` (`AID 1645841`) & Tox21 `22.0 µM` (`AID 2284096`); `CYP2C9` `7.76–8.01 µM` (`AID 1671198`/`2284391`); `CYP2C19` `10.74–10.96 µM` (`AID 1671197`/`2284395`). Potential DDI with statins/anticoagulants. | PubChem `CID 60870` (37 active / 539 assays) | **MODERATE–HIGH** |
| **Nuclear Receptor & Cytotoxicity** | `RXR` `1.66 µM` (`AID 2283751`); `RORγ` ant. `2.37–4.57 µM` (`AID 1159523`/`2283744`); `ERα` ant. `11.36 µM` (`AID 2283855`); `ERβ` viability **`5.05–7.32 µM`** (`AID 2283907`/`2283903`); `Shh` viability `12.85–16.49 µM` (`AID 2283898`/`2283895`); `CHO-K1` viability `20.5–21.1 µM` (`AID 2283996`/`1346979`); `ARE/Nrf2` `13.3–23.0 µM` (`AID 743202`/`2283544`); `HepG2` CASP3 viability `38.7 µM` (`AID 2283990`). | PubChem Tox21 `CID 60870` | **MODERATE** |
| **hERG / QT Liability** | *In silico* docking predicted hERG binding (`PMID: 34746987`), **BUT two experimental cell-based qHTS assays were Inactive** (`AID 1671200`, `AID 2284432`). No confirmed clinical QT signal. | `AID 1671200`, `2284432` vs. `PMID: 34746987` | **LOW (unconfirmed)** |
| **Cataracts / Lens Toxicity** | Unlike ciglitazone (`PMID: 15523002`), **darglitazone did NOT produce cataracts** in 3-month rat toxicity studies. | Aleo et al., *Ann NY Acad Sci* 2000; `PMID: 11083107` | **LOW** |
| **Endocrine / Reproductive** | Ovarian follicular atresia in both rats and monkeys; beta3-AR transcriptional suppression (`ID50 ≈ 10 nM`). | `PMID: 12626651`, `PMID: 11118014` | **MODERATE–HIGH** |
| **Human Oral PK (`%F`, `Cmax`, `t1/2`, `fu`)** | **Unpublished** (only PD at 25 mg QD × 14 d in `PMID: 8582540`). Pioglitazone benchmark: `%F 83%`, `Tmax ~1.5 h`, `t1/2 ~9 h`, `Vd/F 0.63 L/kg`, `>99%` PPB. | `PMID: 8582540`, `11594240`, FDA label | **DATA GAP** |

*Note on intermittent pulse dosing:* Even `INTERMITTENT_PULSE_ONLY` is **inappropriate** — PPARγ transcriptional upregulation of 15-PGDH, fluid retention/hemodilution, rapid adipogenic/bone-marrow shift (seen within 2 weeks in mice, `PMID: 16759917`), and Complex IV inhibition leave no safe therapeutic window relative to negligible predicted enzymatic 15-PGDH engagement.

---

## 4. CAS Confirmation, Commercial Access & Recommendation

- **CAS & Regulatory Status:** Free acid **`141200-24-0`** (`CID 60870`, `CHEMBL55624`, `DB14034`); sodium salt **`141683-98-9`** (`CID 23707497`, `CHEMBL2106162`). **Not approved, not OTC, and not available as a cheap generic** in any jurisdiction (discontinued Pfizer investigational compound).
- **Commercial Research Vendors (PubChem CID 60870 xrefs, 88 total sources):** Available strictly as a research reagent via **MedChemExpress (MCE), TargetMol, Biosynth, Molport, and AChemBlock**. *(Exact catalog pricing could not be verified programmatically due to web-search HTTP 429 limits during this audit run.)*
- **Actionable Recommendation:** **REJECT** darglitazone for 15-PGDH aging/repurposing development. Do **not** advance to wet-lab screening or MD refinement. Deprioritize saturated PPARγ-agonist TZDs in favor of **selective, non-PPARγ 15-PGDH inhibitors** (e.g., `SW033291` [`CHEMBL4061483`, `Ki = 0.1 nM`], oral `HW201877` [`PMID: 40568827`, `IC50 = 3.6 nM`], or `CHEMBL1293255` sub-nanomolar non-TZD series) that cleanly decouple 15-PGDH inhibition from PPARγ-driven heart failure, edema, hydrothorax, mitochondrial Complex IV toxicity, and osteopenia.

*Audit verification note:* All identifiers, bioactivities, and citations were verified via live HTTP queries to PubMed E-utilities, EuropePMC, ChEMBL REST, PubChem PUG-REST/PUG-View, openFDA, ClinicalTrials.gov v2, UniProt, and RCSB PDB. (`search_web` was unavailable due to HTTP 429 quota exhaustion.)