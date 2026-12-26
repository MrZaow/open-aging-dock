<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00763 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 PK / Cmax Audit — BMS-986205 (Linrodostat) vs. NLRP3 (`nlrp3_BROAD_00763`)

**Audit Verdict:** `PK_SAFETY_BLOCK`  
**Candidate:** BMS-986205 / Linrodostat (freebase; salt form: linrodostat mesylate, `BMS-986205-04`) | `BROAD_00763`  
**Target Under Audit:** NLRP3 (`UniProt: Q96P20`) | Docking Consensus: `-9.433 kcal/mol` | MD: `STABLE_BINDER`  
**Primary Verified Target:** IDO1 (`UniProt: P14902`, `CHEMBL4685`), apo-enzyme heme-displacing inhibitor (`IC50 = 0.5–1.7 nM`)

---

## 1. Executive Summary & Regulatory Status

BMS-986205 (**linrodostat**) is an **investigational, unapproved** oral apo-IDO1 inhibitor that reached Phase 3 oncology trials (maximum phase `3.0` in ChEMBL) before development was broadly scaled back. It has **no FDA approval, no DailyMed SPL, no Drugs@FDA record, and no NDC listing** (`api.fda.gov` HTTP 404 across `label.json`, `drugsfda.json`, and `ndc.json`; DailyMed `0` SPLs). BMS discontinued clinical drug supply to `NCT04047706` after 33–47 months (`PMID:42189896` / `PMC13473868`), withdrew Phase 3 NSCLC (`NCT03417037`) and HNSCC (`NCT03386838`) trials for *"business objectives"*, and removed the linrodostat arm from the final `ENERGIZE` (`NCT03661320`, `PMID:42918420`) readout.

**Why `PK_SAFETY_BLOCK` (dual fatal failure mode):**
1. **Chronic safety blocker (primary):** Even at standard clinical oncology doses (`50–100 mg QD PO`), linrodostat carries severe liabilities incompatible with chronic healthy-aging/longevity use: **(a)** metabolic amide cleavage to **`4-chloroaniline` (`p-chloroaniline`)**, a **known bacterial mutagen** with reactive downstream metabolites (`PMID:42967603` / `PMC13724233`, `PMID:35839627`), **(b)** clinical **methemoglobinemia / blood methemoglobin elevation** and **hemolytic anemia** (`NCT02658890`, `NCT03519256`), **(c)** **Grade 3 hepatotoxicity / autoimmune & immune-mediated hepatitis / hepatic failure** (sole DLT at `50–100 mg QD` in `NCT04047706`, `PMID:42189896`; early sponsor termination of Phase 2 HNSCC `NCT03854032` for toxicity), and **(d)** potent on-target **IDO1 inhibition** plus paradoxical **pro-tumorigenic stabilization** of non-enzymatic apo-IDO1 (`PMID:41262240` / `PMC12623407`).
2. **Compounding PK blocker (free exposure):** At the Phase 3/RP2D dose (`100 mg QD` steady state), `Cmax,total = 475.7 ng/mL (1,158 nM)`. Because linrodostat is highly lipophilic (`XLogP = 6.5`, `aLogP = 6.58`), its estimated unbound peak (`fu = 0.003–0.01`) is only **`3.47–11.58 nM`**, which is **`8.6×–29×` below `100 nM`**, **`86×–288×` below `1 µM`**, and **`864×–2,879×` below `10 µM`**. Attempting dose escalation to reach putative NLRP3 engagement is completely blocked by the toxicity ceiling.

---

## 2. Chemical Identity & Physicochemical Properties

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Codes** | Linrodostat; `BMS-986205`; `F001287`; `ONO-7701` (mesylate: `BMS-986205-04`) | `CHEMBL4297598`, `CHEMBL4298147`, `NCIt:C141135` |
| **CAS / FDA UNII** | `1923833-60-6` / `0A7729F42K` | `NCIt:C141135`; `PMC12623407` |
| **PubChem / ChEMBL** | `CID:121328278` / `CHEMBL4297598` (parent), `CHEMBL4298147` (mesylate salt) | PubChem REST, ChEMBL API |
| **Formula / MW** | `C24H24ClFN2O` / **`410.92 g/mol`** (mesylate salt `C25H28ClFN2O4S`, `507.03 g/mol`) | `CHEMBL4297598`, `CHEMBL4298147` |
| **InChIKey** | `KRTIYQIPSAGSBP-KLAILNCOSA-N` (stereochemically flat-ring record) | PubChem `CID:121328278`, `CHEMBL4297598` |
| **Lipophilicity / Polarity** | `XLogP = 6.5` (PubChem), `aLogP = 6.58` (ChEMBL, **1 Ro5 violation**); `TPSA = 41.99 Å²` | PubChem, ChEMBL |
| **HBD / HBA / RTB / QED** | `HBD = 1` / `HBA = 2` (ChEMBL) or `3` (PubChem incl. F) / `RTB = 4` / `QED = 0.53` | ChEMBL, PubChem |
| **Known IDO1 Potency** | `IC50 = 0.5 nM` (`CHEMBL5108015`), `1.7 nM` (`CHEMBL5055685`); inactive on TDO / mIDO2 | ChEMBL API; `PMID:33298590` |

*Structural flag:* The exact task SMILES matches `(2R)-N-(4-chlorophenyl)-2-[4-(6-fluoroquinolin-4-yl)cyclohexyl]propanamide` (`trans`-1,4-cyclohexyl). The *para*-chloroanilide amide bond is the metabolic soft spot generating `4-chloroaniline` (`PMID:35839627`). High lipophilicity (`aLogP = 6.58`) strongly predicts extensive plasma protein binding (`fu <= 0.01`) and hepatobiliary/CYP clearance.

---

## 3. Verified Human Clinical Pharmacokinetics & ADME

Human PK data are extracted directly from ClinicalTrials.gov results posted for `NCT02658890` (`CA017-001`, Phase 1/2, `n = 627`; final paper `PMID:39670852`) and `NCT03792750` (Chinese cohort, `n = 12`). **Note on unpublished Phase 1 endpoints:** BMS completed dedicated Phase 1 studies for absolute bioavailability, food effect, formulation, mass balance, CYP3A4 DDI, and omeprazole pH interaction, but **posted no numeric results** to ClinicalTrials.gov or open-access EuropePMC papers.

### 3.1 Clinical PK Parameter Table (Geometric Mean, `%CV` where reported)

| Regimen / Study | Phase / Timepoint | `Cmax,total` (`ng/mL`) | `Cmax,total` (`nM` / `µM`) | `AUC(tau)` (`h·ng/mL` / `µM·h`) | `Ctrough` (`ng/mL` / `nM`) | `Tmax` median (`h`) | `CLt/F` (`L/h`) | `AI_AUC` / `t1/2,eff` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **25 mg QD** (`NCT02658890`) | D1 / **D14 (SS)** | `94.9` (43%) / **`152.1`** (33%) | `231` / **`370 nM`** (`0.37 µM`) | `701` / **`2,079`** (`5.06 µM·h`) | `12.0` / **`53.5`** (`130 nM`) | `3.05` / `3.00` | `12.02` (23%) | `2.97` / ~`40.5 h`* |
| **50 mg QD** (`NCT02658890`; GBM RP2D) | D1 / **D14 (SS)** | `149.0` (69%) / **`220.2`** (44%) | `363` / **`536 nM`** (`0.54 µM`) | `1,126` / **`2,531`** (`6.16 µM·h`) | `22.2` / **`65.6`** (`160 nM`) | `3.00` / `4.00` | `19.75` (65%) | `2.38` / ~`30.5 h`* |
| **100 mg QD** (`NCT02658890`; **Ph3/RP2D**) | D1 / **D14 (SS)** | `349.8` (57%) / **`475.7`** (32%) | `851` / **`1,158 nM`** (`1.16 µM`) | `2,272` / **`4,950`** (`12.05 µM·h`) | `33.9` / **`112.2`** (`273 nM`) | `4.03` / `3.03` | `20.20` (54%) | `2.29` / ~`29.0 h`* |
| **200 mg QD** (`NCT02658890`; **MTD**) | D1 / **D14 (SS)** | `613.2` (60%) / **`1,091.5`** (50%) | `1,492` / **`2,656 nM`** (`2.66 µM`) | `5,091` / **`13,073`** (`31.81 µM·h`) | `90.6` / **`332.2`** (`808 nM`) | `4.01` / `3.02` | `15.30` (41%) | `2.36` / ~`30.2 h`* |
| **400 mg QD** (`NCT02658890`; max Ph1) | D1 / **D14 (SS)** | `1,248.1` (107%) / **`1,912.7`** (61%) | `3,037` / **`4,655 nM`** (`4.65 µM`) | `10,480` / **`19,473`** (`47.39 µM·h`) | `225.1` / **`373.5`** (`909 nM`) | `4.30` / `3.00` | `20.54` (46%) | `1.90` / ~`22.3 h`* |
| **~100 mg QD**† (`NCT03792750`, Chinese, `n=12`) | D1 / **D14 (SS)** | `596.0` (44%) / **`701.9`** (25%) | `1,450` / **`1,708 nM`** (`1.71 µM`) | `3,381` / **`6,048`** (`14.72 µM·h`) | `51.2` / **`117.4`** (`286 nM`)‡ | `2.5` / `2.5` | `16.5–16.9` | `1.80` / **`22.9 h`** (mean) |

*Conversions use exact freebase MW = `410.92 g/mol` (`nM = ng/mL × 1000 / 410.92`). `AI_Cmax` = `1.36–1.65` (`NCT02658890`), `1.2` (`NCT03792750`). \*Implied `t1/2,eff = ln(2)·24 / [-ln(1 - 1/AI_AUC)]`. †Protocol lists "Specified Dose"; `CLt/F × AUC(tau,ss) = 16.5 L/h × 6.048 µg·h/L = 99.8 mg` confirms `100 mg QD` (matching `20.20 × 4.950 = 100.0 mg` in `NCT02658890`). ‡CT.gov lists `ug/mL` unit typo; consistent with `Cmax` and `AI`, actual units are `ng/mL`.*

### 3.2 ADME, DDI, Food Effect & BBB Summary

| ADME Attribute | Status / Evidence | Key References |
| :--- | :--- | :--- |
| **Oral Bioavailability (`%F`)** | **Human `%F` not publicly disclosed.** Preclinical species showed *"high oral bioavailability"* and low-to-moderate CL. Dedicated human `[13C]`-IV microtracer study completed (`n = 7`); LC-MS/MS assay (`[13C7,15N]`-BMS-986205) validated in dog & human plasma. | `NCT03374228`, `PMID:33298590`, `PMID:30553110` |
| **Food Effect / Formulation / pH** | Dedicated trials completed without public numeric readouts: 100 mg fasted vs. light/high-fat meal (`n = 32`), free-base vs. reference tablet (`n = 16`), intact vs. crushed/NG tube (`n = 40`), omeprazole pH DDI (`n = 16`). | `NCT03312426`, `NCT03378310`, `NCT03362411`, `NCT03936374` |
| **Plasma Protein Binding (`fu`)** | **Exact experimental human `fu` unpublished.** High lipophilicity (`aLogP = 6.58`, `XLogP = 6.5`) and structurally related BMS clinical follow-on `BMS-986242` (`fu = 0.003`, 99.7% bound; `PMC7883469` Table 3) support `fu = 0.003–0.01` (`99.0–99.7%` bound). | `CHEMBL4297598`, `PMID:33603977` |
| **Metabolism & Excretion** | Healthy male ADME completed (`NCT03247283`, `n=9`, undisclosed); CYP3A4 perpetrator DDI with itraconazole/inducer completed (`NCT03346837`, `n=53`, undisclosed). **Minimal renal excretion** (`percentUR24`: minimal evaluable parent in urine). Amide hydrolysis yields **`4-chloroaniline` (`p-chloroaniline`)** and toxic downstream oxidized metabolites. | `NCT03792750`, `NCT03247283`, `NCT03346837`, `PMID:35839627`, `PMID:42967603` |
| **Pharmacodynamics (`IDO1`)** | `NCT02658890` serum kynurenine fell **`-37.7%`** (`25 mg`), **`-46.6%`** (`50 mg`), **`-56.4%`** (`100 mg`), `-44.7%` (`200 mg`), `-44.1%` (`400 mg`); Part 2 expansions `-46.9%` to `-61.5%`. In GBM (`NCT04047706`), plasma Kyn/Trp decreased without dose separation. | `NCT02658890`, `PMID:39670852`, `PMID:42189896` |
| **BBB / CNS Penetration** | **No human CSF, brain, or `Kp,uu,brain` values disclosed.** Physicochemistry (`MW 410.9`, `TPSA 42 Å²`, `HBD 1`) favors passive BBB permeability, though `aLogP 6.58` drives extensive nonspecific brain-tissue/protein binding and low free `Kp,uu`. In newly diagnosed GBM (`NCT04047706`, `n=18`), systemic Kyn dropped, and autophagy/autopsy showed diffuse brain spread without clear CNS efficacy signal. | `CHEMBL4297598`, `NCT04047706`, `PMID:42189896` |

---

## 4. Free-Concentration Target-Engagement Math (`Cmax,u` vs. Assumed `IC50`)

Using `Cmax,u = Cmax,total × fu` at steady state (Cycle 0 Day 14, `NCT02658890` and `NCT03792750`), with sensitivity bracket `fu = 0.003` (BMS-986242 analog), `0.005`, **`0.01` (primary conservative estimate)**, and `0.05` (generous upper bound):

| Dose Regimen (`Cmax,total` SS) | Assumed `fu` | `Cmax,u` (`nM`) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` | `Cmax,u / IDO1 (0.5–1.7 nM)` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **50 mg QD** GBM RP2D (`535.9 nM`) | `0.003` / **`0.01`** / `0.05` | `1.61` / **`5.36`** / `26.79` | `0.016×` / **`0.054×`** / `0.268×` | `0.0016×` / **`0.0054×`** / `0.0268×` | `0.00016×` / **`0.00054×`** / `0.00268×` | `0.95–3.2×` / **`3.2–10.7×`** / `15.8–53.6×` |
| **100 mg QD** Ph3/RP2D (`1,157.8 nM`) | `0.003` / **`0.01`** / `0.05` | `3.47` / **`11.58`** / `57.89` | `0.035×` / **`0.116×`** / `0.579×` | `0.0035×` / **`0.0116×`** / `0.0579×` | `0.00035×` / **`0.00116×`** / `0.00579×` | `2.0–6.9×` / **`6.8–23.2×`** / `34.1–115.8×` |
| **100 mg QD** CN `NCT03792750` (`1,708.1 nM`) | `0.003` / **`0.01`** / `0.05` | `5.12` / **`17.08`** / `85.41` | `0.051×` / **`0.171×`** / `0.854×` | `0.0051×` / **`0.0171×`** / `0.0854×` | `0.00051×` / **`0.00171×`** / `0.00854×` | `3.0–10.2×` / **`10.0–34.2×`** / `50.2–170.8×` |
| **200 mg QD** MTD (`2,656.4 nM`) | `0.003` / **`0.01`** / `0.05` | `7.97` / **`26.56`** / `132.82` | `0.080×` / **`0.266×`** / `1.328×` | `0.0080×` / **`0.0266×`** / `0.1328×` | `0.00080×` / **`0.00266×`** / `0.01328×` | `4.7–15.9×` / **`15.6–53.1×`** / `78.1–265.6×` |
| **400 mg QD** max Ph1 (`4,654.6 nM`) | `0.003` / **`0.01`** / `0.05` | `13.96` / **`46.55`** / `232.73` | `0.140×` / **`0.465×`** / `2.327×` | `0.0140×` / **`0.0465×`** / `0.2327×` | `0.00140×` / **`0.00465×`** / `0.02327×` | `8.2–27.9×` / **`27.4–93.1×`** / `136.9–465.5×` |

*Internal PK/PD validation:* `Cav,ss` at `100 mg QD` is `206.2 ng/mL (501.9 nM)`, giving `Cav,u = 1.51 nM` (`fu=0.003`) to `5.02 nM` (`fu=0.01`) — right at IDO1 `IC50` (`0.5–1.7 nM`), accurately predicting the observed **~50–56%** clinical kynurenine suppression! Conversely, achieving `Cmax,u = 100 nM` or `1 µM` at `fu = 0.01` would require **`~860 mg–8,600 mg QD`** (`2×–21×` above the highest tested Phase 1 dose and `4×–43×` above the `200 mg` MTD). **Even if `fu = 1.0` (physically impossible), `100 mg QD` `Cmax,total = 1.16 µM` still falls `8.6×` short of `10 µM`.**

---

## 5. Safety, Toxicity & Translational Aging-Trial Audit

### 5.1 Major Safety Red Flags (Chronic Longevity Blockers)
- **Mutagenic metabolite (`4-chloroaniline` / `p-chloroaniline`):** Verified in BMS Clinical Pharmacology review (`PMID:42967603` / `PMC13724233`, Table 2): parent is negative in vitro/in vivo, but **`p-chloroaniline` is a known bacterial mutagen**. Short-term HP studies relied on exposures staying below ICH M7(R2) thresholds (`2–10×` animal margin), and `PMID:35839627` flags toxic downstream oxidized metabolites (N-hydroxy / nitroso species) as a greater concern — unacceptable for multi-decade aging prevention.
- **Methemoglobinemia & hemolytic anemia:** `NCT02658890` (`n=626`) reported **Methaemoglobinaemia** (Part 1 `100 mg`: `1/12`; `400 mg`: `1/6`) and **Blood methaemoglobin present** (Part 1 `200 mg`: `1/18`; Bladder `200 mg`: `1/16`; Melanoma IO-naive: `1/79`; Renal: `1/42`; QTc substudy: `2/20`), plus SAE **Haemolytic anaemia** (`1/35`, DLBCL). `NCT03519256` Arm D (nivo+BMS-986205+BCG) reported `1/10` (`10%`) blood methemoglobin present.
- **Hepatotoxicity / early trial termination:** `NCT03854032` (Phase 2 HNSCC, `100 mg QD` + nivo, `n=65`) was **terminated early for toxicity concerns by the Sponsor** (SAE `Hepatic Failure` `1/31`; overall SAEs `6/31 = 19.4%` vs `1/11 = 9.1%` nivo alone). In `NCT04047706` (`PMID:42189896`), **Grade 3 AST/ALT elevations were the sole DLT** (1/6 at `50 mg` in initial escalation, 2/3 at `100 mg`; paper notes 2 patients at `50 mg` and 2–3 across body/abstract at `100 mg`), forcing RP2D down to `50 mg QD`. `NCT02658890` recorded `Autoimmune hepatitis`, `Immune-mediated hepatitis`, `Hepatic cytolysis`, `Hepatotoxicity`, `Hepatitis cholestatic`, and `Hepatic failure` across 17 arms (confounded by PD-1/CTLA-4 blockade).
- **On-target & non-enzymatic IDO1 liabilities:** Any dose near `50–100 mg` potently suppresses IDO1 (`-47%` to `-56%` Kyn), risking loss of immune tolerance. Moreover, linrodostat (`1 µM`) stabilizes a **non-enzymatic pro-tumorigenic conformation of IDO1** driving proliferation/migration in FTC-133 cells (`PMID:41262240` / `PMC12623407`).

### 5.2 ClinicalTrials.gov Portfolio (`25` total studies; `9` EudraCT matches)
- **Aging / Longevity / Frailty / NLRP3 / Inflammaging / Autoimmune / Neurodegeneration trials:** **`0 / 25`**. All 25 trials evaluate oncology (`n = 19` studies) or healthy-volunteer Phase 1 PK/BA/DDI (`n = 6` studies: `NCT03374228`, `NCT03378310`, `NCT03312426`, `NCT03362411`, `NCT03247283`, `NCT03346837`, plus `NCT03936374` = `7` HV PK studies total — zero inflammation or longevity indications).
- **Key Oncology Status:** Completed Ph1/2 `NCT02658890` (`n=627`), `NCT03792750` (`n=12`), `NCT03459222` (`n=229`), `NCT02996110` (`n=182`), `NCT02935634` (`n=190`); Ph3 `NCT03661320` (`n=855`, ENERGIZE) & `NCT03329846` (`n=20`); Terminated `NCT03854032` (toxicity), `NCT03519256` (enrollment), `NCT03695250` (funding), `NCT02750514` (SOC change); Withdrawn Ph3 `NCT03417037` & `NCT03386838`.

---

## 6. Final Verdict & Recommendation

**Verdict: `PK_SAFETY_BLOCK`**  
Do **not** advance BMS-986205 (`nlrp3_BROAD_00763`) for NLRP3-targeted aging/longevity repurposing. No published experimental link connects linrodostat to NLRP3 inhibition (EuropePMC contains zero direct NLRP3 bioactivity data), unbound human exposure at the `100 mg QD` clinical dose (`Cmax,u ≈ 3.5–11.6 nM`) cannot engage `0.1–10 µM` off-target potency, and dose escalation is strictly blocked by mutagenic `4-chloroaniline` generation, methemoglobinemia/hemolysis, Grade 3 hepatotoxicity/hepatic failure, and potent IDO1 immunomodulation/stabilization. Any scaffold follow-up would require complete de novo redesign replacing the *para*-chloroanilide (as BMS pursued in `PMID:33738077` / `PMID:33603977`), eliminating IDO1 potency, lowering `aLogP`, and proving direct NLRP3 biochemical/cellular potency `<10 nM`.

**Key Verified Citations:** `PMID:33298590`, `PMID:39670852`, `PMID:42189896` (`PMC13473868`), `PMID:42967603` (`PMC13724233`), `PMID:35839627`, `PMID:30553110`, `PMID:33603977` (`PMC7883469`), `PMID:33738077` (`PMC7958151`), `PMID:41262240` (`PMC12623407`), `PMID:42918420`, `PMID:31823654`, `PMID:34292726`, `CHEMBL4297598`, `CHEMBL4298147`, `PubChem CID:121328278`, `NCIt:C141135`, `UniProt:Q96P20`, `UniProt:P14902`.