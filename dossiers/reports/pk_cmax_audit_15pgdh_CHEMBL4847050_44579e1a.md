<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4847050 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 PK & Cmax Audit: Aficamten (`CHEMBL4847050`) → 15-PGDH (`HPGD`, `P15428`)

**Verdict: `PK_SAFETY_BLOCK`** — Unbound MRHD exposure (`54.4–101.1 nM`) is sub-µM against ≥1 µM off-target potency, AND on-target cardiac myosin inhibition carries an **FDA Boxed Warning (Heart Failure / LVEF drop)** + **mandatory REMS**, blocking unmonitored chronic repurposing or dose escalation.

## 1. Identity, Approval Currency & Target Context

> **Regulatory Update:** Task JSON/ChEMBL still list Phase 3 (`oral: false`), but aficamten (**MYQORZO**, Cytokinetics) was approved for adult symptomatic oHCM by **US FDA (Dec 19, 2025)**, **China NMPA (Dec 2025)**, and **EU (Feb 2026)** (`PMID: 41941083`, `PMID: 42883213`). Label data: FDA DailyMed SPL `fd778507-1274-4d1a-a659-5431d55c543a` (v3, rev. 11/2026).

| Property | Value | Source |
| :--- | :--- | :--- |
| **IDs / Codes** | `CHEMBL4847050` · `CID: 139331495` · `CAS: 2364554-48-1` · `UNII: B1I77MH6K1` · CK-3773274 / CK-274 | ChEMBL; PubChem |
| **Formula / MW / Key** | `C18H19N5O2` · **337.38 g/mol** · `IOVAZWDIRCRMTM-OAHLLOKOSA-N` | FDA Label §11; ChEMBL |
| **SMILES** | `CCc1nc(-c2ccc3c(c2)CC[C@H]3NC(=O)c2cnn(C)c2)no1` | Task JSON / ChEMBL |
| **Physchem** | ALogP `2.45` (XLogP `2.1`) · TPSA `85.84 Å²` · HBA `6` · HBD `1` · RTB `4` · QED `0.79` · Ro5 `0` | ChEMBL; PubChem |
| **Primary MoA** | Allosteric cardiac myosin inhibitor: bovine myofibril ATPase **IC50 = 1,400 nM** (`pChEMBL 5.85`); rat **IC50 = 800 nM**; free **IC10**: `14.4 nM` (rat), `178 nM` (dog) | `CHEMBL4831540` (`PMID: 34606259`) |
| **Repurposing Target** | 15-PGDH (`HPGD`, UniProt `P15428`, 266 aa); consensus dock `-9.968 kcal/mol` | UniProt; Task JSON |
| **15-PGDH Evidence** | **None.** 0 ChEMBL `HPGD` entries (74 records total); 0 PubMed/EuropePMC links to 15-PGDH/PGE2 | ChEMBL; EuropePMC |
| **Approved Dosing** | `5, 10, 15, 20 mg` PO QD (`±` food); start `5 mg`, echo-titrate `+5 mg` q2–8 wk, **MRHD `20 mg QD`** | FDA Label §2.2, §3 |

## 2. Human Clinical Pharmacokinetics & Disposition

| PK Parameter | Value | Source |
| :--- | :--- | :--- |
| **Linearity** | Dose-proportional `1–75 mg` SD and `5–20 mg` QD MD | FDA §12.3; `PMID: 36061336` |
| **Oral Bioavailability (`%F`)** | **Human absolute `%F`: unknown** (no IV study). High Caco-2 permeability/low hepatic CL imply high `%F`. Preclinical: **98% mouse, 55–79% rat, 45% dog, 41% monkey** | FDA §12.3; `PMID: 39102472`; `CHEMBL4831540` |
| **`Tmax` / Food Effect** | `Tmax 1.5–2.0 h` (range `0.5–4.0 h`). High-fat meal: no clinically meaningful change (`Cmax +30%`, `AUC24 631 vs 601 ng·h/mL`); take with or without food | FDA §2.2/12.3; `PMID: 36061336` |
| **Steady State / Accum.** | `~17 d` (PopPK `16.6 d`; Ph1 `10–12 d`). `RA,AUC = 4.6–4.8` (label) / `4.2` (CN). **`Cmax/Ctau = 1.16–1.20`** | FDA §12.3; `PMID: 40820573`; `PMID: 37680714` |
| **`Vd/F` & Blood:Plasma** | `Vd/F = 313 L` (`Vc/F = 18.1 L`, `Vp/F = 295 L`, `Q/F = 57.6 L/h`). Preclinical `Vdss`: `0.53–11 L/kg`. **B:P = `0.94`** (preclinical `0.69–1.14`) | FDA §12.3; `PMID: 40820573`; `PMID: 39102472` |
| **Protein Binding (`fu`)** | **Label: ~90% bound (`fu ≈ 0.10`)**; in vitro `0.104` (linear to `3,400 ng/mL`); ChEMBL `0.095`. *Ex vivo RED:* **`0.056`** (gmean `0.055`, normal) / `0.064` (Child-Pugh B) | FDA §12.3; `PMID: 39102472`; `CHEMBL4831540`; `PMID: 39907965` |
| **CL/F & Half-Life** | `CL/F = 2.62 L/h` (oHCM 80 kg; IIV `28.7%`); `CLr <0.1%`. Median **`t1/2 ≈ 80 h`** (`54.5–155 h` oHCM; `81.4 h` healthy; `74–77 h` CN; `99.6 h` AME) | FDA §12.3; `PMID: 40820573`; `PMID: 39257068` |
| **Metabolism (CYP/UGT)** | **CYP2C9 (`fm 54%`), CYP2D6 (`21%`), CYP3A (`21%`), CYP2C19 (`3%`)** (minor in vitro CYP2C8). Inactive **M1a (`CK-3834282`, 56% of parent)** & **M1b (`CK-3834283`, 103% of parent)** → O-glucuronide **M5** (`10.3%` plasma `[14C]` AUC; UGT isoform unstated) | FDA §12.3; `PMID: 41784061`; `PMID: 39257068` |
| **Excretion (`[14C]` AME)** | `89.7%` recovered (26 d, `20 mg`): **feces `57.7%`** (`5.07%` parent; **`44.1%` M18** gut-microbial cleavage product), **urine `32.0%`** (`0.06%` parent; M5 `8.02%`, M1a `6.16%`, M1b `2.85%`) | FDA §12.3; `PMID: 39257068` |
| **CYPs / Transporters** | CYP1A2/2B6/2C8/2C9/2C19/2D6/3A4/3A5 **IC50 `>100 µM`**; no CYP induction or BCRP/OAT/OCT/OATP/MATE inhibition. Not a sensitive substrate; weak **P-gp inhibitor** (dabigatran `+26–27%`) | `CHEMBL4831540`; FDA §12.3; `PMID: 41784061` |
| **Covariates** | No clinically meaningful effect of **age (18–83 y)**, race, Child-Pugh A/B, or `eGFR ≥30`. Female AUC `+31%` (label) / `+14.7%` wt-adj.; Q4 vs Q1 weight `-34%`; healthy vs oHCM `-23%`. `eGFR <30` & Child-Pugh C unknown | FDA §12.3; `PMID: 40820573`; `PMID: 39907965` |
| **BBB / CNS Penetration** | **No human CSF, rodent `Kp`, or `Kp,uu,brain` data** in label/ChEMBL/PubMed. Neutral, `MW 337.38`, `ALogP 2.45`, `HBD 1`, non-sensitive transporter substrate, but **borderline `TPSA 85.84 Å²`** (Wager CNS MPO `4.69/6.0`, TPSA score `0.08`) → low-to-moderate passive entry unverified | ChEMBL; FDA §12.3; EuropePMC |

*Key DDIs (FDA §12.3, `PMID: 41784061`, `PMC13879700`):* **Fluconazole 400 mg QD**: AUC **`↑278%` (`3.78×`)**, `t1/2 76.7 → 226 h` (reduce to `5 mg`/avoid); PBPK **fluvoxamine `↑116%`**, **sulfaphenazole `↑113%`**, **voriconazole `↑94%`**. Single-CYP inhibitors weak: itraconazole `+26%`, paroxetine `+27%`, fluoxetine `+32%`. **Rifampin `↓79%` (contraindicated)**; carbamazepine `↓50–51%`.

## 3. Free Concentration Math (`Cmax,u`) & Target-Engagement Ratios

Formula (`MW = 337.38`): `Cmax,total [nM] = (Cmax [ng/mL] / 337.38) × 1000`; `Cmax,u [nM] = Cmax,total [nM] × fu`.

| Regimen / Cohort | Total (`ng/mL`) | Total (`nM`) | `fu` | **`Cmax,u` (`nM` / `µM`)** | `/100 nM` | `/1 µM` | `/10 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **5 mg QD ss** (SEQUOIA, `n=5`) | 115.0 | 340.9 | 0.100 | **34.1 nM** (`0.034 µM`) | `0.34×` | `0.034×` | `0.0034×` |
| **10 mg QD ss** (SEQUOIA, `n=22`) | 238.0 | 705.4 | 0.100 | **70.5 nM** (`0.071 µM`) | `0.71×` | `0.071×` | `0.0071×` |
| **15 mg QD ss** (SEQUOIA, `n=50`) | 277.0 | 821.0 | 0.100 | **82.1 nM** (`0.082 µM`) | `0.82×` | `0.082×` | `0.0082×` |
| **15 mg QD ss** (PopPK healthy, `n=264`) | 206.0 | 610.6 | 0.100 | **61.1 nM** (`0.061 µM`) | `0.61×` | `0.061×` | `0.0061×` |
| **20 mg QD ss MRHD (mean, `n=65`)** | **328.0** | **972.2** | **0.100** | **97.2 nM** (`0.097 µM`) | **`0.97×`** | **`0.097×`** | **`0.0097×`** |
| **20 mg QD ss** (*in vitro* `fu`) | 328.0 | 972.2 | 0.104 | **101.1 nM** (`0.101 µM`) | `1.01×` | `0.101×` | `0.0101×` |
| **20 mg QD ss** (ChEMBL `fu`) | 328.0 | 972.2 | 0.095 | **92.4 nM** (`0.092 µM`) | `0.92×` | `0.092×` | `0.0092×` |
| **20 mg QD ss** (*ex vivo* RED `fu`) | 328.0 | 972.2 | 0.056 | **54.4 nM** (`0.054 µM`) | `0.54×` | `0.054×` | `0.0054×` |
| **20 mg QD ss `Cavg,24`** (`7,570/24`) | 315.4 | 934.9 | 0.100 | **93.5 nM** (`0.093 µM`) | `0.93×` | `0.093×` | `0.0093×` |
| **20 mg QD ss `Ctau`** (trough, `n=65`) | 281.0 | 832.9 | 0.100 | **83.3 nM** (`0.083 µM`) | `0.83×` | `0.083×` | `0.0083×` |
| **20 mg QD ss max** (SEQUOIA T3)* | 813.0 | 2,409.7 | 0.100 | **241.0 nM** (`0.241 µM`) | `2.41×` | `0.241×` | `0.0241×` |
| **50 mg SD** (TQT gmean, `n=33`) | 298.3 | 884.2 | 0.100 | **88.4 nM** (`0.088 µM`) | `0.88×` | `0.088×` | `0.0088×` |
| **50 mg SD** (TQT max, `n=33`) | 1,660.0 | 4,920.3 | 0.100 | **492.0 nM** (`0.492 µM`) | `4.92×` | `0.492×` | `0.0492×` |

*\*`PMID: 40820573` T3 (`n=65`) & `PMID: 40200648` T2 give `179–813 ng/mL`; `PMID: 40200648` abstract cites `131–1,230 ng/mL` (`Cmax,u = 364.6 nM` at `1,230 ng/mL`, `fu=0.10`).*

At MRHD (`54.4–101.1 nM` free), competitive occupancy `Cmax,u / (Cmax,u + IC50)` is **`35.2–50.3%`** at `100 nM`, **`5.2–9.2%`** at `1 µM`, and **`0.54–1.00%`** at `10 µM`. Non-oHCM healthy adults run ~23% lower (`~75 nM` free).

## 4. Safety Block & Dose-Escalation Ceiling

- **Boxed Warning & REMS (FDA §5.1–5.2):** Systolic dysfunction / **heart failure**. Restricted to **MYQORZO REMS** (certified prescribers/pharmacies, enrolled patients, echo q2–8 wk titration / q3–6 mo maintenance; avoid if `LVEF <55%`, reduce `<50%`, interrupt `<40%`).
- **Clinical Negative Inotropy:** SEQUOIA-HCM (`NCT05186818`): LS mean ΔLVEF **`−7%` vs `−2%` placebo**; `4%` (`5/142`; `4.9%` site-read, `PMID: 39056349`) hit `LVEF <50%` (min `34%`). Hypertension: `8% vs 2%` (SEQUOIA), `15% vs 3%` (MAPLE-HCM, `NCT05767346`).
- **No Escalation Headroom (`PMID: 42101453`):** Core-lab **`ΔLVEF ≈ −2%` per `100 ng/mL Cavg,24`** (`−0.9%` site-read):
  - `100 nM` free (`337 ng/mL` total, `fu=0.10`): ~`21 mg QD` (already MRHD; `ΔLVEF ≈ −6.7%`).
  - `1 µM` free (`3,374 ng/mL` total): ~`206 mg QD` (~10× MRHD; catastrophic systolic collapse).
  - `10 µM` free (`33,738 ng/mL` total): ~`2,057 mg QD` (unachievable).
  - Fluconazole DDI (`3.78×` AUC → `Cavg ≈ 1,192 ng/mL`) already mandates reduction to `5 mg` or avoidance.
- **Secondary Safety:** **QTc clean** (`NCT05924815`, `PMID: 40200648`): **hERG IC50 `>10 µM`** (`3.7% ± 1.0%` inhibition; free margin `>103×`), ΔΔQTcF `−1.82 ms` (upper 90% CI `<10 ms` up to `1,660 ng/mL`). Non-genotoxic/non-carcinogenic at `4×` MRHD free AUC (§13.1). Embryo-fetal toxicity in rats at `4–5×` MRHD free AUC (§8.1).

## 5. ClinicalTrials.gov (`n = 15`, All HCM)

**0 trials** in aging, longevity, sarcopenia, frailty, inflammation, fibrosis, CNS, or 15-PGDH.
- **Phase 3 / Reg.:** `NCT05186818` (*SEQUOIA-HCM*, oHCM, `n=282`), `NCT05767346` (*MAPLE-HCM*, `n=175`), `NCT06081894` (*ACACIA-HCM*, nHCM, `n=548`, `PMID: 42667274`), `NCT06116968` (CN), `NCT07023341` (JP), `NCT06412666` (Ph2/3 pediatric).
- **Ph2 / OLE / Ph4:** `NCT04219826` (*REDWOOD-HCM*, `n=96`), `NCT04848506` (*FOREST-HCM* OLE), `NCT07600177` (switch).
- **Ph1 PK/QT:** `NCT03767855` (SAD/MAD/FE/2D6, `n=114`), `NCT04783766` (CN, `n=28`), `NCT05924815` (TQT, `n=44`).
- **Observational/Other:** `NCT07846176`, `NCT07054073`, `NCT07835854`. *(Geriatric: 40% ≥65 y in SEQUOIA, no PK shift, §8.5.)*

## 6. Verdict Rationale: `PK_SAFETY_BLOCK`

- **Not `PK_REACHABLE_CHRONIC`:** Sub-100 nM typical free exposure covers only `5–9%` of `1 µM` / `<1%` of `10 µM`, lacks 15-PGDH bioactivity, and is restricted by Boxed Warning + REMS.
- **Not `PK_PULSE_ONLY`:** Flat `t1/2 ≈ 80 h` (`Cmax/Ctau = 1.16–1.20`).
- **Why `PK_SAFETY_BLOCK` over `PK_LOW_EXPOSURE`:** While `Cmax,u` is also sub-µM, the definitive stopper is **on-target negative inotropy + FDA Boxed Warning/REMS at MRHD (`97 nM` free)**, eliminating chronic off-label use in older adults and any dose-escalation headroom.

*Next step:* Run biochemical `15-PGDH` (`P15428`) IC50; pursue only via novel analogues stripped of cardiac myosin ATPase activity (`>100×` selectivity).