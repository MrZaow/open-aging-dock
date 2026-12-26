<!-- task_key=pk_cmax_audit:rock2_BROAD_01961 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 `pk_cmax_audit`: Glasdegib (`BROAD_01961`) vs. ROCK2 (`O75116`)

**Candidate:** `rock2_BROAD_01961` | **Compound:** Glasdegib (`PF-04449913`, Daurismo; maleate salt `CHEMBL4297534`) | **Parent ChEMBL:** `CHEMBL2043437` | **CAS:** `1095173-27-5` | **InChIKey:** `SFNSLLSYNZWZQG-VQIMIIECSA-N` | **Target:** Rho-associated protein kinase 2 (ROCK2, UniProt `O75116`) | **Consensus Docking:** `-9.838 kcal/mol` | **Verdict:** **`PK_SAFETY_BLOCK`**

## 1. Executive Verdict

**Verdict: `PK_SAFETY_BLOCK`.** Glasdegib possesses favorable systemic oral pharmacokinetics at its FDA-approved acute myeloid leukemia (AML) regimen (`100 mg PO QD`, absolute bioavailability `F = 77%`, `t1/2 = 17.4 h`), reaching a steady-state unbound peak plasma concentration of **`Cmax,u = 301 nM`** (`Cav,ss,u = 172 nM`). Systemically, this exceeds a hypothetical `100 nM` target potency (`3.01x`), though it falls below `1 uM` (`0.30x`) and `10 uM` (`0.030x`) and achieves negligible intact blood-brain barrier (BBB) penetration (`<2–3%` plasma/blood radioequivalents). **However, chronic repurposing for ROCK2-mediated aging, fibrosis, or geroprotection is blocked by severe clinical and nonclinical safety liabilities**—chiefly an FDA **Boxed Warning for embryo-fetal lethality/teratogenicity** below human exposure (`0.6x` human `Cmax` in rat), **irreversible male hypospermatogenesis**, **concentration-dependent hERG/QTc prolongation** (`IC50 = 2.8–3.1 uM`, leaving only a `9.3–10.3x` unbound safety margin vs. `Cmax,u` and `5%` QTc `>500 ms` in AML trials), and **massive unavoidable on-target Smoothened (SMO, `CHEMBL6080`) engagement** (`60.2x` `Cmax,u / IC50`) driving musculoskeletal pain, muscle spasms, CPK elevation, dysgeusia, and alopecia. Critically, ChEMBL contains **zero experimental ROCK2/kinase bioactivities** for glasdegib.

## 2. Molecular Identity & Physicochemical Profile

- **Canonical SMILES:** `CN1CC[C@@H](NC(=O)Nc2ccc(C#N)cc2)C[C@@H]1c1nc2ccccc2[nH]1`
- **Formula / MW:** `C21H22N6O` / **`374.45 g/mol`** (free base, `CHEMBL2043437`; maleate salt `CHEMBL4297534`, `490.52 g/mol`)
- **Descriptors (ChEMBL / `CHEMBL2040751`, `PMID:24900436`):** `TPSA = 96.84 Å²`, `ALogP = 3.39`, `LogD = 2.48`, `pKa = 6.0`, `HBD = 3`, `HBA = 4`, `RTB = 3`, `3` aromatic rings, `Ro5 = 0` violations, `QED = 0.65`.
- **Permeability / Efflux (`CHEMBL2040751`):** Caco-2 `Papp(A->B) = 5.98 × 10^-6 cm/s`, `Papp(B->A) = 15.6 × 10^-6 cm/s` (**efflux ratio `= 2.61`**), matching FDA labeling as a **P-gp and BCRP substrate**.
- **Primary Pharmacology & Off-Target Status:** Potent non-kinase GPCR antagonist of **Smoothened (SMO, `CHEMBL6080`)**, **`IC50 = 5.0 nM`** (C3H10T1/2 cell SHH/SMO assay, `CHEMBL2040751`, `PMID:24900436`). Across all `42` bioactivities indexed in ChEMBL for `CHEMBL2043437`, **no protein kinase or ROCK2 (`O75116`) inhibition is documented**; HDAC6 is inactive (`-6.7%` / `-9.46%` inhibition), and CYP1A2, 2C8, 2C9, 2C19, 2D6, and 3A4 direct inhibition are all `IC50 > 30,000 nM`.

## 3. Human Clinical Pharmacokinetic Parameter Table

Primary clinical parameters extracted from FDA Prescribing Information (`NDA210656`, set_id `204a6f7e-c9a4-472b-abd2-9527bda64d17`, effective `2025-12-12`) and peer-reviewed Phase I trials.

| PK Parameter | Value (Statistic / Conditions) | Molar / Unbound Equivalent | Source |
| :--- | :--- | :--- | :--- |
| **Approved Indication** | Newly diagnosed AML (≥75 yr or unfit), + LDAC | Days 1–28 continuous QD | FDA `NDA210656` §1, §2.1 |
| **Standard Oral Dose** | **`100 mg PO QD`** (50 mg reduction; 200 mg w/ mod. CYP3A4i) | Dose-proportional `5–600 mg QD` | FDA `NDA210656` §2.1, §2.3, §12.3 |
| **Absolute Bioavailability (`%F`)** | **`77%`** (`77.12%`, 90% CI `71.83–82.81%`; n=12 HV) | PO 100 mg vs. IV 50 mg | FDA §12.3; `NCT03270878`, `PMID:30977980` |
| **Steady-State `Tmax`** | Median `1.3–1.8 h` (`100 mg QD`); SS by **Day 8** | Accumulation ratio `1.2–2.5` | FDA §12.3 |
| **Food Effect (high-fat meal)** | `AUC0-inf` **`−16%`** (GMR `84.3%`); `Cmax` **`−31%`** (GMR `69.0%`) | Fed `Cmax,u ≈ 208 nM` (not clinically meaningful) | FDA §12.3; `NCT03130556`, `PMID:30536154` |
| **PPI Effect (rabeprazole)** | `AUC0-inf` unchanged (GMR `100.6%`); `Cmax` **`−20%`** (GMR `80.5%`) | Minimal pH sensitivity | FDA §12.3; `NCT03130556`, `PMID:30536154` |
| **Cancer SS `Cmax,total` (`100 mg QD`)** | **`1,252 ng/mL`** (geom. mean, `44% CV`) | **`3,344 nM` (`3.344 uM`)** | FDA §12.3 (`MW = 374.45`) |
| **Plasma Protein Binding (`fu`)** | **`91%` bound** in vitro (**`fu = 0.09`**; ChEMBL `0.091`) | Rat `fu = 0.109`; Dog `fu = 0.141` | FDA §12.3; `CHEMBL2040751` |
| **Cancer SS `Cmax,u` (`100 mg QD`)** | **`112.68 ng/mL`** (`1,252 × 0.09`) | **`301 nM` (`0.301 uM`)** (`304 nM` at `fu=0.091`) | Derived (FDA §12.3) |
| **Cancer SS `AUC0-tau,total`** | **`17,210 ng·h/mL`** (geom. mean, `54% CV`) | **`45.96 uM·h`** (`AUC0-tau,u = 4.14 uM·h`) | FDA §12.3 |
| **Cancer SS `Cav,ss` (`AUC/24 h`)** | `717 ng/mL` total / `64.5 ng/mL` unbound | `1,915 nM` total / **`172 nM` unbound** | Derived (FDA §12.3) |
| **HV Single-Dose `100 mg` PK** | `Cmax = 703.2 ng/mL` (`19% CV`); `AUCinf = 8,145 ng·h/mL` | `Cmax,tot = 1,878 nM`; **`Cmax,u = 169 nM`** (`t1/2=13.4 h`) | `NCT02430545`, `PMID:29488303` |
| **Apparent Volume (`Vz/F`)** | **`188 L`** (geom. mean, `20% CV`) | Preclinical `Vdss`: rat `4.8`, dog `4.3 L/kg` | FDA §12.3; `CHEMBL2040751` |
| **Elimination `t1/2` & `CL/F`** | **`17.4 ± 3.7 h`**; `CL/F = 6.45 L/h` (`25% CV`) |HV IV `t1/2 = 13.8 h` vs. PO `14.3 h` | FDA §12.3; `PMID:30977980` |
| **Metabolism & Circulating Parent** | Primary **CYP3A4**; minor **CYP2C8**, **UGT1A9** | Parent = `69%` circulating drug-related material | FDA §12.3; `PMID:37731282` |
| **Mass Balance / Excretion (`14C`)** | Urine **`49%`** (`17%` unchanged); Feces **`42%`** (`20%` unchanged) | Balanced renal + biliary/fecal clearance | FDA §12.3; `NCT02110342` |
| **Transporters (DDI Profile)** | Substrate: **P-gp, BCRP**. Inhibits: **P-gp, BCRP, MATE1, MATE-2K** | Does **not** inhibit OATP1B1/3, OAT1/3, OCT2 | FDA §12.3 |
| **BBB / CNS Penetration** | **Minimal intact-BBB uptake** (`<2%` CNS vs. plasma; `<3%` rat brain `Cmax`) | P-gp/BCRP efflux + `TPSA 96.8 Å²`, `HBD 3` | EMA EPAR; FDA review |

### Drug-Drug Interactions & Special Populations
- **CYP3A4 Inhibitor (ketoconazole):** `AUC0-inf` **`2.4x`**, `Cmax` **`1.4x`** (predicted steady-state `Cmax,tot = 4,681 nM`, **`Cmax,u = 421 nM`**), escalating QTc risk (FDA §7, §12.3).
- **CYP3A4 Inducers:** Rifampin reduces `AUC0-inf` **`−70%`** (GMR `29.66%`), `Cmax` **`−35%`** (GMR `64.71%`), shortening `t1/2` from `13.39` to `5.11 h` (`NCT02430545`, `PMID:29488303`). Moderate inducer (efavirenz PBPK, cf. `PMID:37731282`) predicts `AUC −55%`, `Cmax −25%`.
- **Renal / Hepatic Impairment & Age:** Age (`25–92 yr`), sex, race, weight (`43.5–145.6 kg`), mild renal/hepatic impairment show no clinically meaningful PK shift. Moderate/severe renal impairment (`eGFR 15–59 mL/min`, `NCT03596567`) raises `AUC0-inf` **`2.1x`** (FDA §8.6, §12.3). Hepatic impairment (`NCT03627754`, `PMID:33356019`): Child-Pugh B `AUCinf` GMR `110.8%` (`AUCu 118.1%`); Child-Pugh C `AUCinf` GMR `75.7%` (`AUCu 116.3%`)—no dose adjustment required.
- **Preclinical PK (`CHEMBL2040751`):** Rat `F = 33%`, `CL = 31 mL/min/kg`, `t1/2 = 1.4 h`; Dog `F = 68%`, `CL = 3.9 mL/min/kg`, `t1/2 = 2.9 h`.

## 4. Explicit Free-Concentration Arithmetic & Target-Engagement Ratios

Using steady-state cancer PK (`100 mg PO QD`, FDA `NDA210656`), `MW = 374.45 g/mol`, and `fu = 0.09`:

- `Cmax,total = 1,252 ng/mL ÷ 374.45 g/mol = 3.3436 uM = 3,344 nM`
- `Cmax,u = 1,252 ng/mL × 0.09 = 112.68 ng/mL → 112.68 ÷ 374.45 = 0.3009 uM = 301 nM` (using ChEMBL `fu = 0.091`: `304 nM`; FDA review projected `~215 nM` free efficacious `Cmax`)
- `AUC0-tau,total = 17,210 ng·h/mL ÷ 374.45 = 45.96 uM·h → AUC0-tau,u = 4.14 uM·h`
- `Cav,ss,u = (45.96 ÷ 24) × 1,000 × 0.09 = 172 nM`

| Benchmark / Target Potency (`IC50`) | `Cmax,u / IC50` (`301 nM`) | `Cav,ss,u / IC50` (`172 nM`) | Ketoconazole `Cmax,u / IC50` (`421 nM`) | Translational Interpretation |
| :--- | :---: | :---: | :---: | :--- |
| **On-target SMO (`5.0 nM`, `CHEMBL6080`)** | **`60.2x`** | **`34.5x`** | **`84.3x`** | Complete sustained SMO blockade |
| **Assumed ROCK2 `IC50 = 100 nM`** | **`3.01x`** | **`1.72x`** | `4.21x` | Systemically covered (**if** potent), yet 20x weaker than SMO |
| **Assumed ROCK2 `IC50 = 1 uM` (`1,000 nM`)** | **`0.30x`** | **`0.17x`** | `0.42x` | **Sub-IC50** (`3.3x` short of peak coverage) |
| **Assumed ROCK2 `IC50 = 10 uM` (`10,000 nM`)** | **`0.030x`** | **`0.017x`** | `0.042x` | **Negligible** (`33x` below `IC50`) |
| **hERG Safety (`IC50 = 3.1 uM`, FDA review)** | `0.097x` (**`10.3x` margin**) | `0.056x` (`18.0x`) | `0.136x` (**`7.4x` margin**) | **Below `≥30x` non-oncology safety bar** |
| **hERG Safety (`IC50 = 2.8 uM`, alt. assay)** | `0.107x` (**`9.3x` margin**) | `0.062x` (`16.3x`) | `0.150x` (**`6.6x` margin**) | **Severe QTc liability for chronic use** |

**BBB / CNS Compartmentalization:** EMA EPAR (`<2%` CNS vs. plasma radioequivalents) and preclinical rat distribution (`<3%` of blood `Cmax`) indicate an intact-BBB upper bound around single-digit nanomolar concentrations—grossly insufficient for CNS ROCK2 engagement (human `Kp,uu,brain`/CSF is not established). In newly diagnosed glioblastoma (`NCT03466450`, GEINO 1602, `PMID:41345097`), where the blood-tumor barrier is partially disrupted, `75 mg/day` + Stupp missed its `60%` 15-month OS futility threshold (`52.1%`, 95% CI `41.7–65.2%`; mPFS `7.1 mo`).

## 5. Safety & Chronic Repurposing Barriers

1. **Boxed Warning — Embryo-Fetal Toxicity (FDA §5.1, §8.1, §8.3):** Embryotoxic, fetotoxic, and teratogenic in rats/rabbits at maternal exposures **below human `100 mg QD`** (`≥10 mg/kg/day` rat ≈ **`0.6x` human `Cmax`** caused craniofacial, limb/digit, cardiac, brain-dilation, and skeletal malformations; lethality at `~4x Cmax` rat / `~3x AUC` rabbit). Requires pregnancy testing, female & male condom contraception (even post-vasectomy), and a blood-donation ban during treatment plus `30 days`.
2. **Male Reproductive Toxicity & Missing Carcinogenicity (FDA §13.1):** Rat repeat-dose studies (`≥50 mg/kg/day`, `~6.6x` human AUC) showed testicular degeneration and **irreversible hypospermatogenesis**. Long-term carcinogenicity studies have **not been conducted**—a major gap for lifelong geroprotection.
3. **hERG / QTc Prolongation (FDA §5.2, §12.2):** In vitro hERG inhibition (`20.4%` at `1 uM`, `49.7%` at `3 uM`, `78.5%` at `10 uM`; `IC50 = 3.1 uM` / `~2.8 uM`). Thorough QT study (`NCT03162900`, `PMID:32790066`, n=36 HV): largest ΔQTcF was **`8 ms`** (90% CI `6–10 ms`; model `7.3 ms`) at `150 mg SD` and **`13 ms`** (`11–16 ms`; model `13.7 ms`) at `300 mg SD`—below oncology's `20 ms` threshold, but **exceeding non-oncology's `10 ms` concern limit** at `2x` exposure. Cancer C-QTc modeling (`NCT01286467`, `NCT00953758`, `PMID:33993815`): `5.30 ms` at `100 mg QD`, `12.09 ms` at `2x Cmax`. In BRIGHT AML 1003 (`N=98` evaluable), **`5%` had QTc `>500 ms`** and **`4%` ΔQTc `>60 ms`**.
4. **On-Target Hh/SMO Toxicity & Clinical Tolerability (BRIGHT AML 1003, FDA §5.3, §6.1):** In `N=84` AML patients (`98%` ≥65 yr, `60%` ≥75 yr in N=88 pool; median exposure `76 d`, range `3–954 d`, `17%` ≥1 yr; mOS `8.3 vs. 4.3 mo`, cf. `PMID:32885274`), **SAEs occurred in `79%`**, **dose reductions in `26%`** (muscle spasms `5%`, fatigue `4%`, QTc `2%`), and **permanent discontinuations in `36%`** (pneumonia `6%`, febrile neutropenia `4%`, sepsis `4%`, sudden death `2%`, MI `2%`, renal insufficiency `2%`). While hematologic SAEs are confounded by AML/LDAC, class-specific Hh toxicities clearly separated from LDAC alone (first 90 days): **musculoskeletal pain `30% vs. 17%`** (overall musculoskeletal AEs **`45%`**; **CPK elevation `16%`**), **muscle spasms `15% vs. 5%`**, **dysgeusia/ageusia `21% vs. 2%`**, **edema `30% vs. 20%`**, **decreased appetite `21% vs. 7%`**, **nausea `29% vs. 12%`**, **rash `20% vs. 7%`**, plus **alopecia**.

## 6. ClinicalTrials.gov Landscape (`30` Total Trials)

No trials evaluate glasdegib for healthy aging, longevity, or cellular senescence. Relevant age-associated, fibrotic, CNS, and clinical PK studies:

| NCT ID | Phase / Status | Condition / Relevance |
| :--- | :--- | :--- |
| `NCT01546038` | Ph2 / COMPLETED | **BRIGHT AML 1003** — older/unfit AML (98% ≥65 yr, 60% ≥75 yr) |
| `NCT03226418` | Ph2 / COMPLETED | Geriatric assessment & genetic profiling in older AML |
| `NCT04051996` | Ph2 / **TERMINATED** | GLAD-AML — poor-risk AML in older adults + decitabine |
| `NCT03416179`, `NCT04842604` | Ph3 / COMPLETED | Untreated AML, MDS, or CMML (± azacitidine/IC) |
| `NCT01842646` | Ph2 / COMPLETED | MDS / CMML (age-related myeloid disorders) |
| `NCT02226172` | Ph2 / **TERMINATED** | **Myelofibrosis** post-ruxolitinib (Hh anti-fibrotic probe; cf. `PMID:39766192`) |
| `NCT04111497` | Ph1/2 / **TERMINATED** | **cGVHD / fasciitis** (fibro-inflammatory indication) |
| `NCT03415867` | Ph1/2 / UNKNOWN | **Sclerodermoid cGVHD** (fibrotic/sclerotic) |
| `NCT03466450` | Ph1/2 / COMPLETED | **GEINO 1602** — newly diagnosed glioblastoma (`PMID:41345097`) |
| `NCT03270878`, `NCT03130556` | Ph1 / COMPLETED | Absolute `%F` (`PMID:30977980`), food/PPI/BE (`PMID:30536154`) |
| `NCT02430545`, `NCT03162900` | Ph1 / COMPLETED | Rifampin DDI (`PMID:29488303`), TQT study (`PMID:32790066`) |
| `NCT03596567`, `NCT03627754` | Ph1 / COMPLETED | Renal (`2.1x AUC`) & hepatic impairment (`PMID:33356019`) |
| `NCT02110342` | Ph1 / COMPLETED | `[14C]`-glasdegib human mass balance / ADME |

## 7. Translational Recommendation

Do **not** advance glasdegib (`BROAD_01961`) for chronic ROCK2-targeted geroprotection or aging-related fibrosis repurposing. Although systemic PK is robust (`%F = 77%`, `Cmax,u = 301 nM`), **verdict `PK_SAFETY_BLOCK`** reflects an unacceptable non-oncology therapeutic index: teratogenicity below human exposure, irreversible male reproductive toxicity, narrow hERG/QTc margin (`9–10x`, worsening to `~7x` with CYP3A4 inhibitors), no carcinogenicity coverage, terminated anti-fibrotic/myelofibrosis trials, restricted BBB penetration (`<2–3%`), and `60x` dominant on-target SMO inhibition with **zero validated ROCK2 activity**. Deprioritize in favor of selective, non-teratogenic ROCK2 inhibitors (with confirmed biochemical `IC50` against `O75116`).