# Tier 1 Primary Audit — Balaglitazone (`CHEMBL2103991`) vs. 15-PGDH (`CHEMBL1293255`)

## Executive Verdict & Regimen Classification

| Field | Value |
| :--- | :--- |
| **Verdict / Regimen Fit** | **`REJECTED_CLINICAL_SAFETY`** (unsuitable for chronic daily or pulsed repurposing) |
| **Candidate / Codes** | Balaglitazone (`(RS)-balaglitazone`; `DRF-2593`; `NN-2344`) |
| **Verified IDs** | `CHEMBL2103991` · DrugBank `DB12781` · PubChem CID `9889200` · CAS `199113-98-9` · UNII `4M1609828O` · InChIKey `IETKPTYAGKZLKY-UHFFFAOYSA-N` |
| **Clinical Status** | **Discontinued Phase 3** (T2DM; halted 2011; unapproved; ChEMBL: *"Discontinueddue to safety concerns"* [sic]) |
| **Target** | 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH` / `HPGD` / `SDR36C1`, `CHEMBL1293255`, UniProt `P15428`, EC `1.1.1.141`) |
| **Docking Metrics** | Consensus `-9.947 kcal/mol` (`conf1 -10.059`, `conf2 -9.836`), max Tanimoto `0.3333`, QED `0.7135`, `18` contacts / `2` polar |

**Bottom line:** Balaglitazone is **rejected for clinical repurposing** against 15-PGDH. It is an unapproved, discontinued Phase 3 thiazolidinedione (TZD) that caused confirmed fluid retention, edema, and fat gain in BALLET (`NCT00515632`, `PMID:21328517`) and carries severe TZD class risks (FDA boxed warning: congestive heart failure [CHF]; hepatotoxicity/DILI, bladder tumors, fractures). No experimental 15-PGDH assay exists for balaglitazone; comparator TZDs inhibit 15-PGDH only at `2.7–28.2 uM` while `>99%` protein binding limits unbound `Cmax,u` to `~4–38 nM` (**71–3,700× below `IC50`**). Crucially, TZD/PPARγ signaling **upregulates 15-PGDH** (`PMID:34485865`, `PMID:17412838`), opposing the geroscience goal of raising tissue `PGE2`.

---

## 1. Chemical Profile, Novelty, SAR & Pharmacology

### 1.1 Physicochemical & Stereochemical Profile (`CHEMBL2103991`)
- **SMILES:** `Cn1c(COc2ccc(CC3SC(=O)NC3=O)cc2)nc2ccccc2c1=O` (`C20H17N3O4S`, MW `395.44 g/mol`)
- **Descriptors:** ALogP `2.41`, TPSA `90.29 A^2`, HBD `1`, HBA `7`, rotatable bonds `5`, aromatic rings `3`, heavy atoms `28`, Ro5 violations `0`, QED `0.71` (`0.7135`). Dosed as a **50:50 racemate** at the TZD C-5 stereocenter (`PMID:15499931`), which epimerizes in vivo.

### 1.2 Target Novelty Cross-Check (EuropePMC / ChEMBL)
- **Drug-specific novelty:** Only **2 EuropePMC hits** co-mention balaglitazone/`DRF-2593` and `15-PGDH`/`HPGD` (`PMID:34631571`, `PMID:33844475`), both reviews; **0 experimental assays** in PubMed or ChEMBL (`CHEMBL2103991` vs. `CHEMBL1293255`). Only 5 MEDLINE articles carry balaglitazone in the title (`PMID:18761337`, `19595686`, `21328517`, `22372600`, `28978268`).
- **Class novelty (NOT novel):** TZDs have been established 15-PGDH inhibitors since 2002 (`PMID:12220539`, `PMID:12468268`); optimized 5-benzylidene-TZDs reach `IC50 = 8–45 nM` (`PMID:20122835`, `PMID:21650226`, `PMID:25458900`, `PMID:29948772`).

### 1.3 SAR & Structural Red Flags (Docking vs. Cryo-EM `P15428`)
- **Chemotype mismatch:** Potent nanomolar TZD inhibitors (`CT-8`, `Ki ~90 nM`, `PMID:12220539`/`PMID:21072165`; Cmpd 3, `IC50 = 8 nM`, `PMID:21650226`) require a **planar 5-benzylidene-2,4-TZD** (exocyclic Michael-acceptor enone) with a compact alkoxy tail (cyclohexylethoxy / thiophen-2-ylethoxy) and free TZD N-H (N-methylation abolishes activity). Balaglitazone is a **saturated 5-benzyl-TZD** (like weak clinical glitazones) carrying a bulky, polar 3-methyl-4-oxo-3,4-dihydroquinazolin-2-ylmethoxy group.
- **Missing lid-hinge contacts:** Human 15-PGDH structures (`2GDZ` `1.65 A`, `8CVN` `2.4 A`, `8CWL` `2.9 A`, `8FD8` `3.3 A`, `9PFL` `1.65 A`, `9PFM` `1.88 A`, `12YV` `1.9 A`) and cryo-EM (`PMID:36774348`) show sub-nanomolar ligands (`(+)-SW209415` `IC50 = 0.43 nM`, `SW222746` `IC50 = 1.2 nM`) lock the α10–α12 lid via **π-stacking with `F185` and `Y217`**. Balaglitazone's contacts (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`) hit core tunnel residues (`L139, Q148, I190, L191`) **but miss both `F185` and `Y217`**, with only `2` polar contacts.

### 1.4 ChEMBL Pharmacology & Benchmark Table

| Compound (`ChEMBL ID`) | 15-PGDH (`CHEMBL1293255`) | PPARγ (`CHEMBL235`) | Notes / Key Ref |
| :--- | :--- | :--- | :--- |
| **Balaglitazone** (`CHEMBL2103991`) | **ND** (0 records) | Partial agonist `EC50 = 1,350 nM` (`pChEMBL 5.87`) | Inactive: SARS-CoV-2 (`0.18%`/`-0.11%` @ `10 uM`), 3CL-Pro (`10.66%` @ `20 uM`); HDAC6 `-41.45%`/`6.76%` (`PMID:40186327`) |
| **Rosiglitazone** (`CHEMBL121`) | qHTS **`28,183.8 nM`** (`pChEMBL 4.55`) | `EC50 20–160 nM`, `Ki 47–136 nM` (1 outlier `2,880 nM`) | ~200–1,400× selective for PPARγ (`CHEMBL1201862`) |
| **Pioglitazone** (`CHEMBL595`) | **ND** (0 records) | `EC50 580–970 nM`, `Ki 630–1,230 nM` | Approved TZD comparator (`CHEMBL1131422`, `CHEMBL1133869`) |
| **Troglitazone** (`CHEMBL408`) | **ND** (0 records) | `EC50 537–2,235 nM`, `Ki 302–3,800 nM` | Withdrawn 2000, fatal DILI (`CHEMBL1131422`, `CHEMBL1134506`) |
| **Ciglitazone** (`CHEMBL104839`) | **`IC50 = 2,700 nM`** | PPARγ agonist (Ph2 disc.) | Non-comp. vs `NAD+`, uncomp. vs `PGE2` (`PMID:12468268`) |
| **SW033291** (`CHEMBL4061483`) | **`Ki = 0.1 nM`**, `IC50 0.76–2.53 nM` | Non-TZD benchmark | Doubles tissue `PGE2` (`CHEMBL4049436`, `PMID:28398755`) |
| **Cmpd 17 / 3** (benzylidene-TZD) | **`IC50 = 45 nM` / `8 nM`** | Non-clinical probes | Exocyclic enone alert (`PMID:25458900`, `PMID:21650226`) |
| **2025 bicyclic series** (`CHEMBL6115043`) | **`IC50 = 0.05–0.30 nM`** | Non-TZD benchmark | 5,6-/6,6-fused scaffolds (`PMID:40104792`) |

### 1.5 Opposing Mechanistic Feedback (PPARγ vs. 15-PGDH)
Rosiglitazone **directly induces `HPGD`/15-PGDH via PPARγ**, reducing `PGE2` in pituitary adenoma and liver (`PMID:34485865`); pioglitazone and rosiglitazone also **upregulate 15-PGDH PPARγ-independently** in NSCLC cells (`PMID:17412838`). Moreover, the 15-PGDH product **`15-keto-PGE2` is an endogenous PPARγ agonist** (`PMID:23542179`, `PMID:23687300`). Systemic TZD dosing therefore risks increasing 15-PGDH abundance and **opposing any weak enzymatic inhibition**.

---

## 2. Human Oral PK & Free-Concentration Math

No standalone balaglitazone human Phase I PK paper exists in PubMed or FDA/EMA archives; parameters are marked **ND** and bounded using approved comparator **pioglitazone** (`PMID:17214065`, FDA Actos/Actoplus Met label) and **rosiglitazone** (`PMID:12638393`).

| PK Parameter | Balaglitazone (`DRF-2593`) | Pioglitazone (Class Read-Across) |
| :--- | :--- | :--- |
| **Oral Dose** | `10` or `20 mg` QD (`NCT00515632`, 26 wk) | `15, 30, 45 mg` QD (FDA Actos label) |
| **Absorption / `%F`** | **ND** | Rapid (`Tmax <=2 h` fasted; `3–4 h` fed; AUC unchanged) |
| **Metabolism / DDI** | **ND** | `CYP2C8` major, `CYP3A4` minor; active M-III/M-IV; UGT/SULT conjugates. Gemfibrozil: AUC `3.2x`, `t1/2` `8.3 -> 22.7 h` |
| **Protein Binding (`fu`)** | **ND** (class `>99%`) | **`>99%`** (`fu < 0.01`); M-III/M-IV `>98%` (`fu < 0.02`) |
| **Total `Cmax`** | **ND** (modeled `300–1,500 ng/mL`, `0.76–3.79 uM`) | `1,140 +/- 290 ng/mL` (`3.20 uM`) @ `30 mg` (`PMID:17214065`) |
| **Unbound `Cmax,u`** | Est. **`3.8–37.9 nM`** (`fu = 0.005–0.01`) | **`<32 nM`** (`fu < 0.01`, `30 mg`) |
| **`t1/2` / Clearance** | **ND** | `3–7 h` parent (`16–24 h` M-III/M-IV); Thai PK `11.2 h`; `CL/F 5–7 L/h`; `Vd/F 0.63 L/kg`; biliary/fecal (`15–30%` urine) |
| **CNS / BBB** | **Low (pred.)** — TPSA `90.29 A^2`, anionic TZD | Low baseline (unlike BBB-engineered leriglitazone, `PMID:38549500`) |

**Free-concentration coverage (`MW = 395.44`, `fu = 0.01` [or `0.005`]):**
- `Cmax,total = 300–1,500 ng/mL` -> `759–3,793 nM` -> **`Cmax,u = 7.6–37.9 nM`** (`3.8–19.0 nM` at `fu = 0.005`).
- vs. rosiglitazone qHTS (`28,184 nM`): **`Cmax,u / IC50 = 0.00027–0.0013`** (**744–3,708× deficit**; needs `1.12 mg/mL` total `Cmax`).
- vs. ciglitazone `IC50` (`2,700 nM`): **`Cmax,u / IC50 = 0.0028–0.014`** (**71–355× deficit**; needs `107 ug/mL` total `Cmax`).
- vs. raw docking (`-9.947 kcal/mol` -> nominal `Kd ~51 nM` at 298 K, ±30× error): `Cmax,u / Kd = 0.15–0.74` (sub-saturating).
- **Delivery:** The bottleneck is **extreme albumin binding + weak target potency**, not poor absorption; phytosomes, liposomes, or sublingual formulations cannot resolve `fu < 0.01` or PPARγ toxicity.

---

## 3. Clinical History & Safety Matrix

Originated by Dr. Reddy's Laboratories (licensed to Novo Nordisk `1997–2004`, Rheoscience `2005–2010`), **development stopped in Phase 3 (2011)** (`PMID:28464443`, `PMID:30060458`). OpenTargets lists `T2DM` and `T1DM` (`PHASE_3`); ChEMBL lists `T2DM` (`NCT00515632`). In **BALLET** (`N = 409`, 26 wk, on insulin), HbA1c dropped `-0.99%` (`10 mg`), `-1.11%` (`20 mg`), and `-1.22%` (pioglitazone `45 mg`) vs placebo (`p < 0.0001`, `PMID:21328517`). Preclinical rats showed less fluid/heart hypertrophy than rosiglitazone (`PMID:18761337`: plasma volume `46.1 / 50.8 / 54.6 mL/kg`) and spared osteocalcin (`PMID:19595686`), yet **both `10` and `20 mg` produced significant human fluid retention, edema, and fat gain vs placebo** (`PMID:25242225`); only the weaker `10 mg` dose separated from pioglitazone `45 mg`.

| Safety Domain | Evidence (Balaglitazone / TZD Class / Target) | Risk |
| :--- | :--- | :--- |
| **CHF / Edema** | **FDA Boxed Warning** for TZDs (renal `Na+` retention, `PMID:23577024`); confirmed in BALLET at `10` & `20 mg` (`PMID:21328517`, `PMID:25242225`, `PMID:27631136`). | **HIGH** |
| **Hepatotoxicity (DILI)** | Troglitazone withdrawn (`2000`, fatal liver failure); pioglitazone warns of fatal hepatic failure. BALLET excluded `ALT/AST >= 2.5x ULN`; high Pro-C3 subgroup lowered ALT (`PMID:27765759`). Long-term DILI: **ND**. | **HIGH (Class)** |
| **Bladder Cancer** | Pioglitazone FDA Warning; DRL sister drug ragaglitazar (`DRF-2725`) **halted 2002 for rat bladder tumors** (`PMID:28464443`). | **HIGH (Class)** |
| **15-PGDH Tumor Risk** | Tumor suppressor in CRC (`PMID:15542609`), NSCLC (`PMID:19138967`), HCC (`PMID:23542179`), MASH-HCC (`PMID:37942226`), CCA (`PMID:23687300`), cervical cancer (`PMID:40095474`); chronic `PGE2` elevation risks neoplasia. | **HIGH (Target)** |
| **Bone Fractures** | Class BMD/fracture risk in females (`PMID:39063229`, `PMID:39716250`, Actos label). BALLET `26 wk` neutral BMD is underpowered. | **MOD–HIGH** |
| **hERG / QT** | No public hERG `IC50` or TQT study (**ND**); ECG/NT-proBNP secondary outcomes lack full monograph. | **UNKNOWN** |
| **Macular Edema / Hypoglycemia** | TZD class warnings on FDA label (especially with insulin). | **MODERATE** |
| **CYP DDI / Repro** | Class `CYP2C8`/`CYP3A4` substrate; pregnancy excluded (`NCT00515632`). Reverses P-gp MDR via PTEN in K562/DOX (`PMID:28978268`). | **MOD / ND** |

---

## 4. Access & Recommendation

- **Access:** **Not approved**, **no OTC supplement**, **no generic**. CAS `199113-98-9` exists only as an unapproved research chemical (live vendor stock/pricing not verified).
- **Recommendation:** **`REJECTED_CLINICAL_SAFETY`** — do not advance balaglitazone. For 15-PGDH geroscience (sarcopenia, `PMID:33303683`; osteoarthritis, `PMID:41308124`), pursue **non-TZD, PPARγ-sparing scaffolds** (quinoxaline amides `PMID:36322935`; 2025 bicyclics `PMID:40104792`) with **intermittent or localized delivery** to limit systemic oncogenic risk.