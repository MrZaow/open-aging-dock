<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00572 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# PK & Unbound Exposure Audit — Balaglitazone (`15pgdh_BROAD_00572`)

**Verdict:** `PK_LOW_EXPOSURE` *(Primary PK verdict; **secondary safety/status stop** — discontinued Phase 3 asset with TZD-class CHF/edema/bone liability & opposing PPARγ-mediated 15-PGDH upregulation)*

## 1. Identity & Executive Summary

Balaglitazone (`DRF-2593`, `NN-2344`) is a discontinued, never-approved second-generation thiazolidinedione (TZD) / quinazolinone partial PPARγ agonist (`NCT00515632`, `PMID:21328517`, `PMID:22372600`). Despite a `-9.931 kcal/mol` consensus docking score against 15-PGDH (`UniProt P15428`, `CHEMBL1293255`), **zero experimental 15-PGDH bioactivities** exist. **No FDA/EMA/DailyMed label exists**, and **no public human PK paper discloses balaglitazone's exact `%F`, `Cmax`, `AUC`, `t1/2`, `fu`, `Vd/F`, or `CYP` profile** (verified across ChEMBL, PubChem, EuropePMC, OpenFDA, DailyMed, and ClinicalTrials.gov). Using mass-balance ceilings at clinical Phase 3 doses (**10–20 mg PO QD**) anchored to regulatory TZD comparators (**pioglitazone** `NDA021073`, **rosiglitazone** DailyMed SPL), modeled **`Cmax,u` is `1.26–28.74 nM`** (base **`5.73 nM`**) — **3.5- to 7,900-fold below** `100 nM–10 µM` target thresholds and **94- to 2,140-fold below** ciglitazone's measured 15-PGDH `IC50` (`2.7 µM`, `PMID:12468268`).

| Property / Registry | Verified Value | Source |
| :--- | :--- | :--- |
| IDs / Synonyms | `CHEMBL2103991`, `CHEBI:750557`, `PubChem CID 9889200` (`DRF-2593`, `NN-2344`) | ChEMBL, ChEBI, PubChem |
| InChIKey / Formula / MW | `IETKPTYAGKZLKY-UHFFFAOYSA-N` / `C20H17N3O4S` / **`395.44 g/mol`** (sum `395.43`) | `CHEMBL2103991` |
| Task SMILES (chiral) | `Cn1c(COc2ccc(C[C@H]3SC(=O)NC3=O)cc2)nc2ccccc2c1=O` *(clinical API: **50:50 racemate**)* | Task JSON; `PMID:15499931`, `PMID:19650045` |
| Descriptors | `ALogP=2.41`, `TPSA=90.29 Å²`, `HBD=1`, `HBA=7`, `RTB=5`, `Ro5=0`, `QED=0.71` | `CHEMBL2103991` |
| Clinical Status | Max Phase 3, unapproved, `withdrawn_flag=false`; *"Discontinued due to safety concerns"* | `CHEMBL2103991`, `PMID:22404217` |
| Known Target | PPARγ partial agonist (`CHEMBL235`), `EC50=1,350 nM` (`pChEMBL=5.87`, HEK293 Gal4) | `CHEMBL6134847` / `PMID:40186327` |
| Audit Target | 15-PGDH / HPGD (`UniProt P15428`, 266 aa; `CHEMBL1293255`) — **0 measured records** | UniProt, ChEMBL |

## 2. Human PK Parameter Table (with Regulatory TZD Benchmarks)

*(ChEMBL flags `oral=false` in error; `NCT00515632` / `PMID:21328517` confirm oral QD tablet dosing.)*

| Parameter | Balaglitazone (`10–20 mg PO QD`, unapproved) | Pioglitazone (`Actos`, `NDA021073`) | Rosiglitazone (`Avandia`, DailyMed SPL*) |
| :--- | :--- | :--- | :--- |
| Standard Dose | **10 mg or 20 mg QD** (`NCT00515632`) | 15–**45 mg QD** (BALLET arm = 45 mg) | 4–8 mg/day (table: 1, 2, 8 mg SD) |
| `%F` (oral) | **Undisclosed** *(class: ~83–99%)* | **83%** (`PMID:11594240`, `PMID:26940171`) | **99%** tab; ~95% soln (`PMID:10859151`, SPL) |
| `Tmax` / Food | **Undisclosed** *(class: 1–2 h fasted)* | ≤2 h; fed 3–4 h, **AUC unchanged** (`NDA021073`) | ~1 h; fed 1.75 h, Cmax −28%, **AUC unchanged** |
| `Vd/F` or `Vss/F` | **Undisclosed** *(modeled: 17.6–44.1 L)* | `0.63 ± 0.41 L/kg` (~`44.1 L` / 70 kg) | `17.6 L` (CV 30%, popPK `Vss/F`, SPL) |
| PPB / `fu` | **Undisclosed** *(class: `fu=0.002–0.01`)* | **>99%** (`fu<0.01`; M-III/IV >98%, albumin) | **99.8%** (`fu=0.002`, albumin, SPL) |
| Metabolism / CYP | **Undisclosed** *(class: CYP2C8 major)* | **CYP2C8** major, CYP3A4 minor; M-III/IV + glucuronide/sulfate | **CYP2C8** major, CYP2C9 minor; N-demeth/OH + conj |
| DDIs / `CL/F` | **Undisclosed** *(CYP2C8 liability)* | Gemfibrozil ↑3.2× AUC; rifampin ↓54% (`PMID:16390353`); `CL/F=5–7 L/h` | CYP2C8 DDIs; `CL/F=2.85 L/h` (8 mg SD, SPL) |
| Excretion | **Undisclosed** | 15–30% urine (metab); mainly biliary/fecal | 64% urine, 23% feces (no parent in urine) |
| `t1/2` | **Undisclosed** *(QD regimen)* | `3–7 h` parent (`16–24 h` M-III/IV; `7.4 h`, `PMID:23712614`) | `3.37 ± 0.63 h` fasted; `3.59 h` fed (SPL) |
| `Cmax,tot` / `AUC` | **Undisclosed** *(ceiling: 227–1,136 ng/mL)* | `AUC0-inf` (15 mg): `6,244–7,331 ng·h/mL` (`PMID:17635496`, `PMID:23712614`) | **`598 ± 117 ng/mL`** fasted; `432 ± 92` fed; `AUC=2,971` |
| `Cmax,tot` (µM/nM) | *Modeled:* `0.63–2.87 µM` (`632–2,874 nM`) | *45 mg 3× Cavg:* `2.19–2.57 µM` | **`1.673 µM`** (`1,673 nM`) fasted; `1.209 µM` fed |
| **`Cmax,u`** | *Modeled:* **`1.26–28.74 nM`** (`0.0013–0.029 µM`) | *45 mg Cavg,u:* `11.0–25.7 nM` (`fu=0.005–0.01`) | **`3.35 nM`** fasted; **`2.42 nM`** fed |
| BBB / CNS | **Not measured; predicted LOW** | **Poor**; P-gp efflux (`PMID:25760794`, `PMID:33317213`) | Limited vs leriglitazone (`PMID:38549500`) |

*\*Avandia SPL setid `ef14122b-7fff-45fa-b13b-0ea9e48bd57d`. Exact comparator math: rosiglitazone 8 mg fasted = `(598 ÷ 357.44) × 1,000 = 1,673.0 nM`; `Cmax,u = 1,673.0 × 0.002 = 3.35 nM (0.00335 µM)`. Fed = `(432 ÷ 357.44) × 1,000 = 1,208.6 nM × 0.002 = 2.42 nM`.* Balaglitazone retains the 4-(methylphenoxy)-benzyl-2,4-TZD core linked to an N-methyl-4(3H)-quinazolinone (vs pyridine in pio/rosi), implying comparable CYP2C8/3A4 oxidative + conjugative clearance risk and C5 racemization (`PMID:15499931`).

## 3. Free-Concentration Arithmetic & 15-PGDH Target-Engagement Ratios

Mass-balance single-dose ceilings (`Dose × %F / Vd`, `%F=100%`, `MW=395.44 g/mol`):
- `10 mg / 44.1 L` = `226.8 ng/mL` (`573.4 nM`); `Cmax,u` = `1.15–5.73 nM` (`fu=0.002–0.01`).
- `20 mg / 44.1 L` = `453.5 ng/mL` (`1,146.9 nM`); `Cmax,u` = `2.29–11.47 nM`.
- `20 mg / 17.6 L` = `1,136.4 ng/mL` (`2,873.7 nM`); `Cmax,u` = `5.75–28.74 nM`.
- QD accumulation `Rac = 1/(1−e^(−ln2×24/t1/2))`: `1.01×` (`3.5 h`), `1.10×` (`7 h`), `1.33×` (`12 h`), `2.00×` (`24 h`).

| Scenario (`MW=395.44`) | `Cmax,tot` (`ng/mL`) | `Cmax,tot` (`µM` / `nM`) | `fu` | **`Cmax,u = Cmax,tot × fu`** | `@100 nM` | `@1 µM` | `@10 µM` | vs Cig **`2.7 µM`** | vs PPARγ **`1.35 µM`** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Conservative (10 mg-like) | `250.0` | `0.632` (`632.2`) | `0.002` | **`1.26 nM`** (`0.00126 µM`) | `0.0126×` | `0.00126×` | `0.00013×` | `0.00047×` | `0.00094×` |
| Base TZD-class (`Vd=44.1 L`) | `453.5` | `1.147` (`1,146.8`) | `0.005` | **`5.73 nM`** (`0.00573 µM`) | `0.0573×` | `0.00573×` | `0.00057×` | `0.00212×` | `0.00425×` |
| Upper TZD-class (`Vd=17.6 L`) | `1,136.4` | `2.874` (`2,873.8`) | `0.01` | **`28.74 nM`** (`0.02874 µM`) | `0.2874×` | `0.02874×` | `0.00287×` | `0.01064×` | `0.02129×` |
| Extreme stress | `1,500.0` | `3.793` (`3,793.2`) | `0.01` | **`37.93 nM`** (`0.03793 µM`) | `0.3793×` | `0.03793×` | `0.00379×` | `0.01405×` | `0.02810×` |
| *Ref: Rosiglitazone 8 mg fast* | `598.0` | `1.673` (`1,673.0`) | `0.002` | **`3.35 nM`** (`0.00335 µM`) | `0.0335×` | `0.00335×` | `0.00034×` | *(qHTS 28.2 µM: `0.00012×`)* | *(PPARγ 20 nM: `0.168×`)* |

Even at extreme stress (`37.9 nM`), `Cmax,u` sits **2.6× below `100 nM`**, **26× below `1 µM`**, and **264× below `10 µM`**. Unlike nuclear-receptor PPARγ signaling (which integrates low-nM transient exposure transcriptionally), reversible cytosolic **15-PGDH inhibition** requires stoichiometric occupancy (`Cu ≥ IC50`) — impossible at 10–20 mg QD unless potency were `<10 nM`.

## 4. BBB, Tissue Fit, 15-PGDH SAR & Upregulation Paradox

- **BBB / CNS:** `TPSA=90.29 Å²`, acidic 2,4-TZD ring (ionized fraction at pH 7.4), and expected albumin binding (`fu<0.01`) predict **low passive `Kp,uu,brain`**. Pioglitazone suffers **poor brain entry** from **P-gp efflux** (`PMID:25760794`, `PMID:33317213`); CNS-active PPARγ agonists like leriglitazone are designed exceptions (`PMID:38549500`). Thus CNS 15-PGDH indications (AD/TBI BBB rescue, `PMID:40397680`) and avascular cartilage (OA regeneration, `PMID:41308124`) / muscle aging (`PMID:43176735`) are all unreached by balaglitazone's free exposure.
- **15-PGDH SAR (`CHEMBL1293255`):** Ciglitazone (`CHEMBL7002`/`CHEMBL1398683`) shows `IC50=2.7 µM` (`PMID:12468268`, non-competitive vs NAD⁺, uncompetitive vs PGE₂; qHTS `4.47 µM`); rosiglitazone (`CHEMBL121`) qHTS `28.2 µM` (`pChEMBL=4.55`). Potent TZD inhibitors (`8–45 nM`, `PMID:12220539`, `PMID:20122835`, `PMID:21650226`, `PMID:25458900`) require a **rigid C5-benzylidene** and **free N–H**; balaglitazone is a **saturated C5-benzyl** TZD (weaker pharmacophore). Benchmark non-TZD **SW033291** (`CHEMBL4061483`) achieves `Ki=0.1 nM` / `IC50=2.2 nM` (`PMID:28398755`, `CHEMBL4049436`), and oral quinoxalines appear in `PMID:36322935` (`CHEMBL5214995`).
- **Direction-of-Effect Paradox:** Beyond weak direct inhibition (`PMID:12468268`, `PMID:15937152`), pioglitazone and rosiglitazone **upregulate 15-PGDH expression**, *lowering* PGE₂ in NSCLC (GW9662-insensitive, `PMID:17412838`) and pituitary adenoma/liver (PPARγ-dependent, `PMID:34485865`). *(Breast-adipose paper `PMID:22787115` was retracted, `PMID:35652223` — excluded.)* Chronic TZD dosing therefore risks **opposing** the pro-regenerative 15-PGDH-inhibition goal.

## 5. ClinicalTrials.gov & Safety Blockers

| NCT ID | Phase / Status | Design & Findings | Aging Relevance |
| :--- | :--- | :--- | :--- |
| **`NCT00515632`** (BALLET) | Ph3 `COMPLETED` (`n=409`, 2007–2009) | T2DM + insulin, 26 wk: bala 10/20 mg QD vs pio 45 mg QD vs placebo *(no CT.gov results)*. HbA1c −0.99/−1.11/−1.22% (`PMID:21328517`); 10 mg had less fluid/weight gain & no BMD drop. Post-hoc: Pro-C3 (`PMID:27765759`), endotrophin (`PMID:27631136`). | **None** (T2DM only) |
| `NCT00923949` *(context)* | Ph2 `TERMINATED` | Pioglitazone in NSCLC surgery (15-PGDH query) | Repurposing risk |
| `NCT07751263` *(context)* | Obs `NOT_YET_RECRUITING` | 15-PGDH in OA & ankylosing spondylitis | Target biomarker |
| `NCT01465113` *(context)* | Early Ph1 `COMPLETED` | Vitamin D on 15-PGDH in Barrett's esophagus | Non-TZD precedent |

- **Zero aging/longevity/sarcopenia/OA/AD trials** exist for balaglitazone.
- **Safety:** Preclinically, balaglitazone reduced plasma volume expansion vs rosiglitazone (`50.8` vs `54.6 mL/kg`, `PMID:18761337`) and spared osteocalcin vs pioglitazone (`PMID:19595686`). Yet it was discontinued citing safety concerns (`PMID:22404217`, `CHEMBL2103991`). Repurposing carries TZD class risks from `NDA021073`: **FDA Boxed Warning for congestive heart failure** (NYHA III/IV contraindicated), edema (`5.5`), **female fractures** (`5.6`), **bladder cancer** signal (`5.4`), idiosyncratic **hepatotoxicity** (`5.3`), and macular edema (`5.7`).

## 6. Verdict & Next Steps

**`PK_LOW_EXPOSURE`** — Unambiguous NO-GO for direct 15-PGDH repurposing: modeled `Cmax,u` (`1.26–28.74 nM`) fails `100 nM–10 µM` potency targets (`0.00013–0.287×`), clinical ADME/PK data are unpublished, chronic TZD safety is prohibitive for healthy aging, and PPARγ agonism risks upregulating 15-PGDH. Require direct `P15428` IC50/Ki (`<10 nM`) and primary-cell `HPGD` counter-screening before revisiting; otherwise prioritize non-TZD quinoxalines (`PMID:36322935`).