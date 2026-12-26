<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01743 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK & Exposure Audit: Ezetimibe (`nlrp3_BROAD_01743`)
**Molecule:** Ezetimibe (`CHEMBL1138`, launched 2002, FDA `NDA021445`, UNII `EOR26LQQ24`) | **Target:** NLRP3 (`UniProt:Q96P20`, 1,036 aa, `CHEMBL1741208`) | **Consensus Docking:** `-9.42 kcal/mol` (`md_verdict`: `null`) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Executive Summary
At the approved **`10 mg` PO QD** regimen, parent ezetimibe attains only **`Cmax = 3.4–5.5 ng/mL` (`8.30–13.43 nM` total)** after a fasted single dose (`NDA021445`). With plasma protein binding **`>90%`** (FDA-label conservative upper bound **`fu ≤ 0.10`**), unbound parent peak exposure is **`Cmax,u ≤ 0.83–1.34 nM` (SD)** and **`≤ 1.66–2.69 nM` (steady state, `Rac = 1.88×`, `t1/2 ≈ 22 h`)**, with **`Cav,u,ss ≤ 0.57–0.74 nM`**. Against assumed direct NLRP3 `IC50` values of `100 nM`, `1 µM`, and `10 µM`, parent steady-state **`Cmax,u / IC50`** is **`≤ 0.027`, `≤ 0.0027`, and `≤ 0.00027`** (10–33× lower if actual `fu` is `0.003–0.01`). Its predominant circulating metabolite **ezetimibe-glucuronide** (`CHEMBL321017`, `80–90%` of plasma drug, `MW 585.56 Da`, `PSA 156.99 Å²`, `HBD 5`) reaches `Cmax,u,ss ≤ 24.3 nM` (`fu ≤ 0.10`) but is polar, anionic, and poorly suited for passive intracellular NLRP3 or BBB entry. ChEMBL lists **0 direct NLRP3 binding assays** for `CHEMBL1138`; published NLRP3 suppression is indirect (via `NPC1L1` cholesterol reduction or `AMPK/TFEB` autophagy). Despite benign chronic safety (no boxed warning), systemic/CNS exposure falls **37–3,700× short** of direct `100 nM–10 µM` target engagement → **`PK_LOW_EXPOSURE`**.

## 2. Physicochemical Identity (ChEMBL-Verified)
| Property | Ezetimibe (`CHEMBL1138`) | Ezetimibe-Glucuronide (`CHEMBL321017`) |
| :--- | :--- | :--- |
| **SMILES / InChIKey** | `O=C1[C@H](CC[C@H](O)c2ccc(F)cc2)[C@@H](c2ccc(O)cc2)N1c1ccc(F)cc1` / `OLNTVTPDXPETLC-XPWALMASSA-N` *(exact match)* | `UOFYCFMTERCNEW-ADEYADIWSA-N` *(SCH 60663 phenolic glucuronide)* |
| **MW / ALogP / PSA** | `409.43 Da` / `4.89` / `60.77 Å²` | `585.56 Da` / `2.45` / `156.99 Å²` |
| **HBD / HBA / RTB / Ro5** | `2` / `3` / `6` / `0` violations | `5` / `8` / `9` / `1` violation |
| **BCS / Canonical Target** | Class II (`PMID:23246797`, `PMID:26077622`) / `NPC1L1` (`UniProt:Q9UHC9`, `CHEMBL2027`, 1,359 aa) | Active `NPC1L1` ligand: `KD = 220 nM` (human), `40 nM` (rhesus), `540 nM` (rat), `12,000 nM` (mouse) (`PMID:15928087`) |

## 3. Human Clinical PK Parameters (`10 mg` PO Standard Dose)
Primary label: **FDA Zetia `NDA021445`** (Organon LLC, DailyMed `set_id: 174e45e0-45bb-48b7-9e60-8f6cfc1d22bb`, eff. `2026-11-16`), cross-checked with `Vytorin` and `Nexlizet` FDA labels.

| Parameter | Verified Value | Source / Details |
| :--- | :--- | :--- |
| **Dosing / Linearity** | `10 mg` PO QD, ± food; dose-proportional `5–20 mg` | `NDA021445` Sec. 2 & 12.3; ≥2 h before / ≥4 h after bile acid sequestrants |
| **Bioavailability (`%F`)** | **Indeterminable** (practically insoluble in aqueous IV media); `>80%` first-pass glucuronidation | `NDA021445` Sec. 12.3; `PMID:15871634` |
| **Food Effect** | AUC unchanged; **high-fat meal raises parent `Cmax` `+38%`** (Nexlizet FDC fed: parent `Cmax −12%`, gluc `Cmax −42%`/AUC `−12%`) | `NDA021445` Sec. 12.3; Nexlizet label |
| **`Cmax` Parent (SD fasted)** | **`3.4–5.5 ng/mL`** (`8.30–13.43 nM`); Nexlizet `3.56±1.90`; CTR20170817 (n=59) `3.23±1.41` fasted / `5.94±4.12` fed | `NDA021445`; Nexlizet label; preprint `DOI:10.21203/rs.3.rs-1797801/v1` |
| **`Cmax` Glucuronide (SD fasted)** | **`45–71 ng/mL`** (`76.9–121.3 nM` at MW `585.56`); Nexlizet `107±46`; CTR20170817 `63.21±47.14` fasted / `77.68±37.25` fed | `NDA021445`; Nexlizet label; preprint `DOI:10.21203/rs.3.rs-1797801/v1` |
| **`Tmax` / Plasma Split** | Parent `4–12 h` (med `5 h`), `10–20%`; Gluc `1–2 h`, **`80–90%`** (`93%` of plasma `14C`) | `NDA021445`; Patrick 2002 (`PMID:11901097`); `PMID:29255347` |
| **AUC (Single-Dose)** | `10 mg` fasted (CTR20170817): parent `58.49±25.76`, gluc `575.78±408.26`, total `643.34±400.77 ng·h/mL`. `20 mg` (`OATP1B1*1a/*1a`, `PMID:18551036`): parent `112±66` (`56` scaled to `10 mg`), gluc `704±296 ng·h/mL` | `PMID:18551036`; preprint `DOI:10.21203/rs.3.rs-1797801/v1` |
| **Protein Binding (`fu`)** | **`>90%` bound** for parent & glucuronide (**FDA-label upper bound `fu ≤ 0.10`**; exact % not reported in label) | `NDA021445` Sec. 12.3 |
| **`t1/2` / Accumulation** | **`~22 h`** both species (`t1/2,ss` total `17.3 h`, `PMID:29255347`); **`~2×` SS acc.** (`Rac = 1/(1−e^(−ln2/22×24)) = 1.88×`); enterohepatic recycling **`17–20%`** | `NDA021445`; `PMID:15871634`; Ezzet 2001 (`PMID:11440287`) |
| **Metabolism (CYP / UGT)** | Minimal Phase I; **no CYP1A2/2D6/2C8-9/3A4 inh/ind**. Phase II via **UGT1A1** (`Km 64 µM`, `Vmax 710 pmol/min/mg`), **UGT1A3** (`Km 42 µM`, `Vmax 480`), **UGT2B15** → SCH 60663; trace **UGT2B7** (`Km 21 µM`, `Vmax 50`) → SCH 488128 | `NDA021445`; Patrick 2004 (`PMID:14977865`); `CHEMBL1908105` |
| **Transporters & Excretion** | Parent interacts w/ **P-gp (`ABCB1`)** & **MRP2 (`ABCC2`)**; glucuronide is **MRP2** (high aff.), **OATP1B1/1B3/2B1** (`IC50 0.14–0.26 µM`). Rifampin cuts AUC `116→49.9` (parent), `635→225` (gluc). `[14C]` 20 mg (n=8): **78% feces** (`69%` parent), **11% urine** (`9%` gluc) | `PMID:16513445`; `PMID:18551036`; `PMID:11901097`; `PMID:10780982`; `CHEMBL2163248` |
| **Populations & DDIs** | ≥65 yr: `~2×` total (not clinically meaningful). Severe CKD: `1.5×`. Child-Pugh A `1.7×`; **B/C `3–4×` total / `5–6×` parent (avoid)**. **Cyclosporine: AUC `+240%`, `Cmax +290%`** (up to `12×` w/ severe CKD). Fenofibrate `+48%/+64%`; gemfibrozil `+64%/+91%`; cholestyramine `−55%` | `NDA021445` Sec. 8 & 12.3 (Tables 4–5) |

## 4. Free Exposure Math (`Cmax,u = Cmax,total × fu`) vs. Assumed NLRP3 `IC50`
Conversion: `C [nM] = (C [ng/mL] / MW) × 1,000` (`MW_parent = 409.43`, `MW_gluc = 585.56`). Primary rows use the permissive FDA-label ceiling **`fu = 0.10`** (`>90%` bound); lower `fu` rows show illustrative sensitivity for lipophilic (`ALogP 4.89`) binding. Hill occupancy assumes `n_H = 1`: `Occ = Cmax,u / (Cmax,u + IC50)`.

| Scenario (`10 mg` PO) | `Cmax,total` (`ng/mL` / `nM`) | `fu` | `Cmax,u` (`nM` / `µM`) | `Ratio @ 100 nM` (Occ) | `Ratio @ 1 µM` (Occ) | `Ratio @ 10 µM` (Occ) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Parent SD fasted (low) | `3.4` / `8.30` | `0.10` | `0.830` / `0.00083` | `0.0083` (`0.82%`) | `0.00083` (`0.08%`) | `0.000083` (`0.01%`) |
| Parent SD fasted (high) | `5.5` / `13.43` | `0.10` | `1.343` / `0.00134` | `0.0134` (`1.33%`) | `0.00134` (`0.13%`) | `0.000134` (`0.01%`) |
| **Parent SS QD (`×2` acc.)** | `11.0` / `26.87` | `0.10` | **`2.687` / `0.00269`** | **`0.0269` (`2.62%`)** | **`0.00269` (`0.27%`)** | **`0.000269` (`0.03%`)** |
| Parent SS + high-fat (`+38%`) | `15.18` / `37.08` | `0.10` | `3.708` / `0.00371` | `0.0371` (`3.58%`) | `0.00371` (`0.37%`) | `0.000371` (`0.04%`) |
| Parent SS (`99%` bound sens.) | `11.0` / `26.87` | `0.01` | `0.269` / `0.00027` | `0.0027` (`0.27%`) | `0.00027` (`0.03%`) | `0.000027` (`0.00%`) |
| Parent SS (`99.7%` bound sens.) | `11.0` / `26.87` | `0.003` | `0.081` / `0.00008` | `0.0008` (`0.08%`) | `0.00008` (`0.01%`) | `0.000008` (`0.00%`) |
| Glucuronide SD (high) | `71.0` / `121.25` | `0.10` | `12.13` / `0.0121` | `0.121` (`10.8%`) | `0.0121` (`1.20%`) | `0.00121` (`0.12%`) |
| Glucuronide SS (`×2`) | `142.0` / `242.50` | `0.10` | `24.25` / `0.0243` | `0.243` (`19.5%`) | `0.0243` (`2.37%`) | `0.00243` (`0.24%`) |
| Glucuronide SS (Nexlizet `×2`) | `214.0` / `365.46` | `0.10` | `36.55` / `0.0365` | `0.365` (`26.8%`) | `0.0365` (`3.53%`) | `0.00365` (`0.36%`) |
| Total Ez SS (76.5×2 eq) | `153.0` / `373.69` | `0.10` | `37.37` / `0.0374` | `0.374` (`27.2%`) | `0.0374` (`3.60%`) | `0.00374` (`0.37%`) |
| Total Ez SS + CsA (`×3.9` Cmax) | `596.7` / `1,457` | `0.10` | `145.7` / `0.146` | `1.457` (`59.3%`) | `0.146` (`12.7%`) | `0.0146` (`1.44%`) |

- **`Cav,u,ss` (parent):** `AUC 56–73 ng·h/mL ÷ 24 h = 2.33–3.03 ng/mL` (`5.70–7.40 nM` total) → **`≤ 0.57–0.74 nM` unbound**. Achieving `Cmax,u/IC50 ≥ 1` at `100 nM` or `1 µM` would demand **`~37×` to `~370×`** higher parent exposure (`~370–3,700 mg/day`), untenable with solubility-limited BCS II oral absorption. Cyclosporine DDI is an unviable clinical stress case, not a dosing strategy.

## 5. BBB Penetration, Target Mechanism & Clinical Trials
- **BBB / CNS:** No human CSF or `Kp,uu` data confirm CNS entry; unlike simvastatin (rodent BBB entry noted in `Vytorin` label), ezetimibe labels report none. Parent interacts with **P-gp/MRP2** (`PMID:16513445`) with `>90%` PPB, while anionic glucuronide (`PSA 156.99 Å²`, `HBD 5`) is BBB-impermeant. Rat MCAO NLRP3/IL-1β suppression required **intranasal** delivery bypassing the BBB (`PMID:31998437`), and Mendelian randomization (`24,718` AD cases / `56,685` controls, `PMID:31714636`) found **no AD risk reduction for `NPC1L1`**.
- **Direct vs. Indirect NLRP3:** ChEMBL has **0 bioactivities** for `CHEMBL1138` on `CHEMBL1741208` (NLRP3) or `CHEMBL6195683` (`LC3B/NLRP3`). Benchmark NACHT inhibitor **`MCC950/CRID3`** (`CHEMBL4288808`, `PMID:31525186`) targets NLRP3 directly, whereas ezetimibe's reported inflammasome effects are **indirect**—cholesterol-crystal dissolution in `foz/foz` NASH mice (`5 mg/kg/d`, `PMID:25520429`), `AMPK–TFEB` autophagy in MCD NASH mice (`10 mg/kg/d`, `PMID:28933629`), and `AMPK/Nrf2/TXNIP` in rat cisplatin nephrotoxicity (`10 mg/kg/d`, `PMID:38145344`). Enterocyte/portal exposure is far higher than systemic plasma, explaining local/indirect lipid and `hs-CRP` benefit without systemic cytosolic NLRP3 engagement.
- **ClinicalTrials.gov (0 `ezetimibe + NLRP3` trials registered):**

| Trial ID | Focus / Indication | Phase / Status / N | Key Aging / Inflammation Signal |
| :--- | :--- | :--- | :--- |
| `NCT00202878` | **IMPROVE-IT** (simva ± Ez, ACS) | Ph3, `COMPLETED`, `18,144` | Age ≥75 yr: `ARR 8.7%`, `HR 0.80` (`PMID:31314050`); dual `LDL-C <70` + `hs-CRP <2 mg/L` `50%` vs `29%` (`P<0.001`; `PMID:26330412`) |
| `UMIN000001988` | **EWTOPIA 75** (`10 mg` QD, ≥75 yr) | Open RCT, `3,796` | Primary CVD prevention (`HR 0.66`, `P=0.002`; `PMID:31434507`) |
| `NCT00125593` | **SHARP** (simva + Ez, CKD) | Ph4, `COMPLETED`, `9,438` | `17%` MACE reduction (`PMID:21663949`); CKD safety confirmed |
| `NCT01766713` | **MOZART** (`10 mg` QD, NASH) | Ph2, `COMPLETED`, `50` | **Missed primary MRI-PDFF** vs placebo (`−1.3%`, `P=0.4`; `PMID:25482832`) |
| `NCT01420328` / `NCT00474123` | Obesity inflammation / stable angina | `NA`, `COMPLETED`, `20`/`78` | Direct biomarker trials (see also `+10%` `hs-CRP` drop, `PMID:12719279`) |
| `NCT03877783` / `NCT07605130` | **DEMAND** (T2DM/MCI) / cognitive ICAS | `UNKNOWN` (`10`) / Ph4 (`440`) | Small/pending vascular cognitive studies |
| `NCT07307989` / `NCT06649240` | Ischemic / small-vessel stroke | Ph2 / `NA`, `RECRUITING` | Cerebrovascular aging (also `NCT06784557` gut microbiota; `NCT03001076`, `NCT02584504`, `NCT01644188` lipid Ph3) |

## 6. Safety & Final Verdict: **`PK_LOW_EXPOSURE`**
Safety is **not limiting**: no boxed warning; mild monotherapy AEs ≥2% vs placebo (URTI `4.3%`, diarrhea `4.1%`, arthralgia `3.0%`, sinusitis `2.8%`, `n=2,396`, `NDA021445`); monitor transaminases (`1.3%` ≥3× ULN w/ statin vs `0.4%` statin alone), rare myopathy/cholelithiasis, and avoid in Child-Pugh B/C; negative Ames/genotoxicity/104-wk rodent carcinogenicity (`20×` rat / `>150×` mouse AUC). **Verdict: `PK_LOW_EXPOSURE`**—oral ezetimibe `10 mg` QD cannot achieve direct systemic or CNS NLRP3 target engagement (`Cmax,u,ss ≤ 2.69 nM` parent, `37–3,700×` below `100 nM–10 µM`). Deprioritize as a direct NLRP3 binder (`-9.42 kcal/mol` requires CETSA/SPR/THP-1 IL-1β validation before chemistry); retain only as an indirect lipid/cholesterol-crystal-lowering comparator.