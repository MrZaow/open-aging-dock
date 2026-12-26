# Tier 1 Primary Audit: Linifanib (ABT-869 / `BROAD_02525`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/NLRP3 repurposing)

---

## 1. Executive Summary & Chemical Identity

Linifanib (`ABT-869`, `A-741439`, `AL-39324`, `RG-3635`) is a discontinued, Phase 3 investigational, ATP-competitive multi-targeted receptor tyrosine kinase inhibitor (RTKI) built on a 3-aminoindazole diarylurea scaffold (`N-[4-(3-amino-1H-indazol-4-yl)phenyl]-N'-(2-fluoro-5-methylphenyl)urea`; `PMID:17343372`). Although virtual docking places linifanib inside the canonical MCC950/CRID3 allosteric NACHT pocket of human NLRP3 (consensus `-9.291 kcal/mol`, `STABLE_BINDER`, MD RMSD `2.915 Å`, 8/10 residue overlap with PDB `7ALV`), **translational pharmacology and clinical safety decisively reject repurposing**:

1. **Severe inverse therapeutic window (`~14×` deficit vs. predicted `Kd`):** At the human oncology MTD (`0.25 mg/kg/d` ≈ `16–17.5 mg QD`), peak unbound plasma concentration is only **`Cmax,u ≈ 11.1 nM`** (`fu = 0.010`), **14-fold below** the docking-implied `Kd ≈ 155 nM` (`~6.7%` peak occupancy), yet already **`2×–18×` above** primary kinase `Kd` values (`FLT3 0.63 nM`, `KIT(V559D) 1.7 nM`, `PDGFRβ 1.9 nM`, `KIT 2.0 nM`, `CSF-1R 3.4 nM`, `PDGFRα 4.2 nM`, `VEGFR-1/2 3.0–8.1 nM`). Reaching 50% NLRP3 occupancy would require `~14×` higher exposure (`~220–245 mg/d`), catastrophically above human tolerability.
2. **Demonstrated clinical toxicity in Phase 1–3 oncology trials:** Linifanib **failed its Phase 3 HCC trial** (`NCT01009593`, `n = 1,035`; IDMC-recommended discontinuation; `PMID:25488963`) with significantly higher Grade 3/4 adverse events, serious AEs, discontinuations, dose interruptions, and dose reductions than sorafenib (`all P < 0.001`). Even at the lowest tested dose (`0.05 mg/kg/d`, `~2.4 mg/d`), **3/3 patients developed hypertension** (`PMID:22382879`). Grade 3 ALT elevation (DLT at `0.10 mg/kg`), neutropenia, thrombocytopenia, proteinuria, hand-foot syndrome, hypothyroidism, hepatic failure, and GI perforation are incompatible with geriatric/preventive anti-inflammaging use.
3. **Confounded target biology:** Direct NLRP3 activity is **untested** (`0` records in ChEMBL `CHEMBL1741208`). Linifanib potently inhibits **`CSF-1R` (`IC50 = 3 nM`)** and directly inhibits **`RIPK1` (`Kd = 2,800 nM`, `CHEMBL5464`; validated in necroptosis/sepsis models, `PMID:37115711`, `36765040`)**, creating major upstream confounding for any inflammasome/pyroptosis readout.

| Property | Value | Source |
| :--- | :--- | :--- |
| ChEMBL / PubChem CID | `CHEMBL223360` / CID `11485656` | ChEMBL, NCBI |
| CAS Number | `796967-16-3` | EuropePMC (`PMID:36765040`) |
| InChIKey | `MPVGZUGXCQEXTM-UHFFFAOYSA-N` | ChEMBL / UniChem |
| Formula / MW | `C21H18FN5O` / `375.41 g/mol` | ChEMBL (`CHEMBL223360`) |
| ALogP / TPSA | `4.90` / `95.83 Å²` | ChEMBL |
| HBD / HBA / RotB / ArRings | `4` / `3` / `3` / `4` | ChEMBL |
| QED / Ro5 Violations | `0.41` (task: `0.4099`) / `0` | ChEMBL |
| Development / Regulatory Status | Phase 3 discontinued; **NOT FDA/EMA approved** | `NCT01009593`; openFDA / Drugs@FDA (404) |
| Commercial / OTC Access | Research chemical only (no OTC or generic drug) | Literature vendor checks |

---

## 2. Target Novelty, Literature Audit & Structural Assessment

### 2.1 PubMed / EuropePMC / ChEMBL Novelty Check
- **ChEMBL (`CHEMBL1741208`, UniProt `Q96P20`):** `0` experimental bioactivity records for linifanib (`CHEMBL223360`) against NLRP3 (`CHEMBL223360` has `1,405` total records, `333` with `pChEMBL`).
- **EuropePMC full-text co-mentions:** Exact `"linifanib" AND "NLRP3"` yielded `20` hits and `"ABT-869" AND "NLRP3"` yielded `3` hits — **all** inspected hits were indirect bioinformatics signatures, multi-drug sensitivity panels, or cell-death reviews (e.g., `PMID:36672493`, `37051536`, `40788062`, `40817040`, `41897296`, `42026237`). **No peer-reviewed study demonstrates direct binding to or selective inhibition of NLRP3 by linifanib.**
- **Upstream pathway confounders (CRITICAL):**
  - **RIPK1 (`CHEMBL5464`):** `Kd = 2,800 nM` in KinomeScan (`PMID:18183025`, `CHEMBL1150977`); functionally validated as an off-target RIPK1 inhibitor that blocks necroptosis (`PMID:37115711`), rescues mice from TNF-α-induced SIRS/shock while lowering lung IL-6 (`PMID:36765040`), and is engaged by ABT-869 photoaffinity probes (`PMID:41197454`). Because RIPK1/RIPK3/MLKL necroptosis triggers secondary NLRP3 inflammasome assembly, phenotypic IL-1β suppression would be confounded.
  - **CSF-1R (`CHEMBL1844`):** `IC50 = 3.0 nM` / `Kd = 3.4 nM` (`PMID:17343372`, `18183025`; cellular `IC50 = 7 nM`, `PMID:16648571`), which directly depletes/reprograms macrophages, confounding innate immune readouts.

### 2.2 Crystallographic Binding-Site Comparison (`PDB:7ALV` & `7PZC`)
Direct distance analysis (`≤ 4.5 Å`) against ligand `RM5` in the 2.835 Å human NLRP3 NACHT crystal structure (`PDB:7ALV`, `PMID:34687713`; concordant with cryo-EM decamer `PDB:7PZC` bound to `8GI`/CRID3/MCC950, `PMID:35114687`) confirms that linifanib docks squarely in the canonical allosteric intramolecular-glue pocket:
- **Overlapping pocket residues (`8/10`, 80%):** `ALA227_A`, `ALA228_A` (Walker-A H-bond anchor highlighted in `PMID:43042108`), `ARG578_A` (key basic anchor), `ILE411_A`, `LEU628_A`, `PHE575_A`, `THR439_A`, `TYR443_A`.
- **Adjacent rim residues (`2/10`):** `ASP662_A` (adjacent to `MET661_A` in `7ALV`) and `LEU413_A` (adjacent to `ILE411_A`).
- **SAR / scaffold caveat (`max_tanimoto = 0.2581`):** Classical high-potency NLRP3 inhibitors (MCC950/`CHEMBL4288808`, `RM5`) are **acidic diarylsulfonylureas** whose deprotonated sulfonylurea forms an electrostatic anchor to `ARG578_A` alongside `ALA227/ALA228` H-bonds. Linifanib replaces that acidic motif with a **neutral diarylurea** attached to a **basic/polar 3-aminoindazole** kinase-hinge binder. While structurally distinct, neutral diarylureas typically suffer substantially reduced binding affinity at `ARG578_A` — reinforcing that Vina's `-9.291 kcal/mol` score (`conf1 -9.197`, `conf2 -9.386`) is almost certainly **over-optimistic** for true NLRP3 affinity.

---

## 3. ChEMBL Pharmacology & Off-Target Kinome Profile

Verified quantitative biochemical potencies from `CHEMBL1142982` (`PMID:17343372`), `CHEMBL1150977` (`PMID:18183025`), and `PMID:16648571`:

| Target (`ChEMBL ID`) | Assay / Metric | Potency (`nM`) | Ratio vs. `Cmax,u` (`11.1 nM` at `0.25 mg/kg`) | Implication |
| :--- | :--- | :---: | :---: | :--- |
| **FLT3** (`CHEMBL1974`) | `Kd` (WT) / `IC50` (HTRF) | **`0.63` / `5.0`** | **17.6× / 2.2×** | Myelosuppression (neutropenia, thrombocytopenia) |
| **FLT3-ITD / D835H / N841I** | `Kd` | `8.8` / `2.7` / `2.6` | `1.3×`–`4.3×` | AML on-target activity (`PMID:17209055`) |
| **KIT / KIT(V559D)** (`CHEMBL1936`) | `Kd` / `IC50` | **`2.0` / `1.7` / `16.0`** | **5.6× / 6.5× / 0.7×** | Hematologic & depigmentation/GI liabilities |
| **PDGFRβ** (`CHEMBL1913`) | `Kd` / Cellular `IC50` | **`1.9` / `2.0`** (`66` biochem) | **5.8× / 5.6×** | Edema, vascular remodeling, autophagy induction |
| **CSF-1R** (`CHEMBL1844`) | `IC50` (HTRF) / `Kd` / Cell `IC50` | **`3.0` / `3.4` / `7.0`** | **3.7× / 3.3× / 1.6×** | Macrophage suppression (confounds NLRP3!) |
| **VEGFR-1 / FLT1** (`CHEMBL1868`) | `IC50` / `Kd` | **`3.0` / `7.5`** | **3.7× / 1.5×** | Vascular toxicity |
| **PDGFRα** (`CHEMBL2007`) | `Kd` | **`4.2`** | **2.6×** | Fibrosis/vascular signaling |
| **VEGFR-2 / KDR** (`CHEMBL279`) | `IC50` / `Kd` (HUVEC prolif `0.2 nM`) | **`4.0` / `8.1`** | **2.8× / 1.4×** | **Hypertension, proteinuria, perforation** |
| **MUSK** (`CHEMBL5684`) | `Kd` | `10.0` | `1.1×` | Neuromuscular junction liability |
| **VEGFR-3 / FLT4** (`CHEMBL1955`) | `Kd` / `IC50` | `16.0` / `190` | `0.7×` | Lymphangiogenesis |
| **DDR1 / AURKC / CDK19 / CDK8 / RET** | `Kd` (`CHEMBL1150977`) | `58–100` | `0.11×–0.19×` | Secondary kinase off-targets |
| **RIPK1** (`CHEMBL5464`) | `Kd` (`CHEMBL1150977`) | **`2,800`** | `0.004×` | Anti-necroptosis confounder (`PMID:37115711`) |
| **RIPK2** (`CHEMBL5014`) | `Kd` | `>10,000` | `<0.001×` | Inactive |
| **hERG / KCNH2** (`CHEMBL240`) | % Block @ `350 nM` (`HEK293`) | **`5.9%` block** | `350 nM` = **31.5× `Cmax,u`** | Low direct hERG risk |
| **NLRP3** (`CHEMBL1741208`) | Docking consensus (`-9.291 kcal/mol`) | *`Kd,pred ≈ 155 nM`* | **0.072× (`14×` deficit)** | **Untested experimentally** |

---

## 4. Quantitative Human & Preclinical PK / Free-Concentration Math

- **Absolute human oral bioavailability (`%F`):** **Not reported** (no human IV study). Preclinical `%F` (`CHEMBL1142982`, `PMID:17343372`): **CD-1 mouse `100%`**, **Beagle dog `47%`**, **SD rat `27%`**, **Cynomolgus monkey `10.6%`**. (Human formulation/food-effect studies: `NCT01381341`, `NCT01506934`, `NCT00733187`).
- **Food & diurnal effects (`PMID:24810181`, `n = 34`):** Food has negligible effect on `AUC∞` but reduces **`Cmax` by 40%**; evening dosing yields `Cmax` **64%** of morning fasting (`popPK`: `-14%` `F` fed, `-27%` `F` evening, `-43%` `F` in AML/MDS; `PMID:24307488`, `n = 1,010`, `7,351` samples).
- **Plasma protein binding (`PPB`) & hepatocyte stability (`CHEMBL1142982`, `PMID:17343372`):** **Human PPB = `99.0%` (`fu = 0.010`)**, rat `99.1%`, mouse `98.2%` (independently corroborating Albert et al. `PMID:16648571`: protein-binding-corrected KDR `IC50 = 0.08 µg/mL` = `213 nM` vs. `4 nM` cellular `IC50`, implying mouse `fu ≈ 1.9%`), monkey `96.8%`. **Hepatocyte stability (6 h) = `91.0%`** remaining across mouse, dog, monkey, and human — low intrinsic metabolic turnover, consistent with `<15%` urinary recovery (`PMC3362725`, indicating predominant hepatic/biliary/fecal elimination) and long human `t1/2` (`15–18.4 h`).
- **Metabolism / DDI data gaps:** Human mass-balance hAME study `NCT01286974` was **terminated early** (`n = 3`, sponsor decision). Dedicated CYP3A4/UGT DDI studies `NCT01114191` (ketoconazole) and `NCT01401933` (rifampin) are completed on ClinicalTrials.gov without posted results retrieved here.
- **PopPK covariates (`PMID:24307488`, `24094464`):** `2-compartment` model; females have `25%` slower `CL/F` (higher AE risk); HCC/RCC patients have `63%` / `86%` larger `Vd`. Western FIH (`PMID:19720910`, `n = 33`): `CL/F = 2.7 ± 1.2 L/h`, `t1/2 = 18.4 ± 5.7 h`, minimal accumulation; at `17.5 mg QD`, modeled `AUCss = 6,481 ng·h/mL`, **`Cavg,total = 270 ng/mL (719 nM)` → `Cavg,u = 7.2 nM`**.
- **CNS / BBB penetration:** `TPSA = 95.83 Å²`, `HBD = 4`, `ALogP = 4.90` predict **poor passive intact-BBB permeability** (borderline-high TPSA and excess HBDs). Efficacy in an orthotopic rat glioma model (`PMID:22080168`) reflects peripheral/blood-tumor-barrier VEGFR-2/PDGFR-β blockade; human CSF/B:P data are unreported.
- **Delivery note:** Poor oral absorption is **NOT** the bottleneck (human systemic exposure already drives 94% hypertension across `0.05–0.25 mg/kg/d`); phytosomal/liposomal/sublingual formulations would only worsen toxicity without improving the kinase-to-NLRP3 selectivity ratio.

### Human Steady-State Exposure (`C1D15`) vs. Predicted NLRP3 `Kd` (`MW = 375.41`, `fu = 0.010`)
Data directly from Japanese Phase 1 Table 3 (`PMID:22382879` / `PMC3362725`; cross-ethnic single-dose `DN Cmax` concordant: Japanese `0.019`, Caucasian `0.018`, other Asian `0.020 µg/mL/mg`):

| Oral QD Dose | `Tmax` (h) | `Cmax,total` (µg/mL) | `Cmax,total` (nM) | **`Cmax,u` (nM)** | `AUC24` (µg·h/mL) | **`Cavg,u` (nM)** | `Cmax,u / Kd,pred` (`155 nM`)* | Peak Occ. (%)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`0.05 mg/kg`** (~2.4 mg/d, `n=3`) | `2.34 ± 0.57` | `0.128 ± 0.017` | `341` | **`3.4`** | `1.92 ± 0.45` | **`2.1`** | `0.022×` (**45× below**) | `2.1%` |
| **`0.10 mg/kg`** (~5.7 mg/d, `n=5`) | `2.20 ± 0.45` | `0.186 ± 0.064` | `495` | **`5.0`** | `2.82 ± 1.03` | **`3.1`** | `0.032×` (**31× below**) | `3.1%` |
| **`0.20 mg/kg`** (~11.6 mg/d, `n=3`) | `2.33 ± 0.58` | `0.390 ± 0.041` | `1,039` | **`10.4`** | `5.63 ± 0.92` | **`6.3`** | `0.067×` (**15× below**) | `6.3%` |
| **`0.25 mg/kg`** (~16 mg/d, `n=5`) | `2.20 ± 0.45` | `0.418 ± 0.055` | `1,113` | **`11.1`** | `5.46 ± 1.16` | **`6.1`** | `0.072×` (**14× below**) | `6.7%` |

*\*Predicted `Kd = exp(ΔG/RT) = exp(-9.291 / 0.59249) = 155 nM` at `298.15 K` (conf1 `-9.197` → `181 nM`; conf2 `-9.386` → `132 nM`). Achieving `50%` occupancy (`Cmax,u = 155 nM`) requires `Cmax,total ≈ 15.5 µM` (`5.8 µg/mL`), i.e. **`~14×` the Phase 3 MTD (`~220–245 mg/d`)**.*

---

## 5. Comprehensive Clinical Safety & Toxicology Matrix

| Safety Domain | Verified Clinical / Preclinical Evidence | Source | Severity |
| :--- | :--- | :--- | :--- |
| **Phase 3 Primary Outcome & Overall Safety** | `NCT01009593` (`n = 1,035`, `17.5 mg QD` vs. sorafenib): **IDMC-terminated**; OS `9.1 vs. 9.8 mo` (`HR 1.046`, 95% CI `0.896–1.221`, missed noninferiority/superiority); G3/4 AEs, SAEs, discontinuations, interruptions & dose reductions ALL higher vs. sorafenib (`P < 0.001`). | `PMID:25488963` | **CRITICAL (FAIL)** |
| **Cardiovascular / Hypertension** | **94%** (`17/18`) any-grade in Ph1 (incl. **3/3 at `0.05 mg/kg`**!); **G3/4 HTN: `40%`** (Ph2 RCC, `n=53`), **`25%`** (Ph2 HCC, `n=44`), **`21%`** (food/PK Ph1, `n=34`), **`20/30` (67%)** any-grade (Ph2 CRC); G3 HTN DLT in FIH. Exposure-correlated (`P = 0.01–0.02`). | `PMID:22382879`, `22078932`, `22833179`, `24810181`, `19720910`, `24094464` | **CRITICAL** |
| **Cardiac Repolarization (hERG / QTc)** | `hERG` only **`5.9%` block @ `0.35 µM`** (`HEK293`); high-precision Phase 1 QTc study (`n=24`, `0.25 mg/kg`): max 95% upper CI `ΔΔQTcF = 4.3 ms` (`<10 ms` ICH E14 threshold). One **G1 T-wave inversion DLT** at `0.25 mg/kg`. | `CHEMBL240`, `PMID:17343372`, `24241212`, `22382879` | Low QT risk / Minor ECG signal |
| **Hepatotoxicity / DILI** | **G3 ALT elevation DLT at `0.10 mg/kg`**; Ph1: **AST↑ `72%`**, **ALT↑ `56%`**, **GGT↑ `44%`**; Ph2 CRC (`NCT01365910`): AST↑ `15/30`, ALP↑ `15/30`, **`hepatic failure` SAE (1/30)**, bile duct stenosis (1/30). | `PMID:22382879`, `NCT01365910` | **HIGH** |
| **Hematologic / Myelosuppression** | Ph1: **neutropenia `61%`**, **leukopenia `56%`**, **thrombocytopenia `44%`**; Ph2 CRC: **anemia `20/30` (67%)**, aPTT↑ `12/30`. Consistent with `FLT3 Kd 0.63 nM` / `KIT Kd 2.0 nM`. | `PMID:22382879`, `NCT01365910` | **HIGH** |
| **Renal / Proteinuria** | Ph1: **proteinuria `56%`** (`10/18`), hematuria `50%` (`9/18`); Ph2 CRC: proteinuria `18/30` (60%); G3 proteinuria DLT in FIH. Exposure-correlated (`P = 0.001–0.002`). | `PMID:22382879`, `19720910`, `24094464`, `NCT01365910` | **HIGH** |
| **GI / Perforation / Hemorrhage** | Diarrhea `55%–74%` (Ph2 HCC/RCC); `NCT01365910` (`16/30` = 53% SAEs) included **ileal perforation (1/30)** and **upper GI hemorrhage (1/30)**. Exposure-correlated (`P = 0.001`). | `PMID:22078932`, `22833179`, `NCT01365910` | **HIGH** |
| **Cutaneous / Endocrine / Constitutional** | Hand-foot syndrome (`PPE`): **50%** Ph1, **15% G3/4** (`PMID:24810181`); rash `61%`; **TSH↑ (hypothyroidism) `44%`**, TG↑ `61%`, cholesterol↑ `56%`; fatigue `50%–74%` (`14%–24%` G3/4). | `PMID:22382879`, `24810181`, `22078932` | Moderate–High |
| **Chronic/Carcinogenicity/Repro** | Discontinued oncology drug; no approved FDA/EMA label, no carcinogenicity or reproductive safety package; **anti-angiogenic VEGFR-2 blockade is teratogenic/embryotoxic** by class. | openFDA (404), class mechanism | Unacceptable |

---

## 6. Final Translational Assessment & Recommendation

- **Verdict:** **`REJECTED_CLINICAL_SAFETY`** (do **not** advance linifanib to in vivo aging/NLRP3 studies as a drug repurposing candidate, neither daily nor intermittent).
- **Chemical-probe caveat:** The 3-aminoindazole diarylurea core shows genuine structural novelty (`max_tanimoto = 0.2581`) with `8/10` pocket overlap in `PDB:7ALV`, so it has **marginal archival value purely as a scaffold-hopping inspiration** — only if medicinal chemists (i) abolish the 3-aminoindazole kinase-hinge donor/acceptor array (eliminating nM VEGFR/PDGFR/FLT3/KIT/CSF-1R toxicity) and (ii) replace the neutral urea with an `ARG578_A`-compatible acidic/bioisosteric motif. As intact linifanib, translational viability for NLRP3-targeted healthy aging is **zero**.
- **Unverified data gaps noted:** Human absolute `%F`, CYP/UGT isozyme phenotyping (`NCT01114191`/`NCT01401933` unposted), human hAME mass balance (`NCT01286974` terminated at `n=3`), and intact human BBB/CSF penetration remain unpublished; none can overturn this safety-driven rejection.