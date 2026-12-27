<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL3669417 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-pro) -->

# Clinical PK/Cmax & Target-Engagement Audit: BI-187004 (`CHEMBL3669417`)

**Verdict:** `PK_REACHABLE_CHRONIC` *(peripheral 11β-HSD1; CNS/BBB unconfirmed; Phase 2 halted for lack of T2DM efficacy)*

## 1. Identity, Target Potency & Regulatory Status

- **Compound:** BI-187004 (BI 187004; VTP-34072) | `CHEMBL3669417` | PubChem `CID 67223373` | CAS `1303515-32-3` | UNII `280XKM6Z2K` | DrugBank `DB18897` | Pharos `XDPKMXNRMAH1` | InChIKey `VVZNCSHIBODHMZ-UZLBHIALSA-N`
- **Target:** Human 11β-HSD1 (`HSD11B1`; `UniProt: P28845`; `CHEMBL4235`, 292 aa). Docking: `−11.33 kcal/mol` (`STABLE_BINDER`).
- **Patents:** `US-8497281-B2` (`CHEMBL3638823`), `US-9120769-B2` (`CHEMBL3886210`), `US-9663470-B2` (`CHEMBL5726245`), `EP-2496559-B1`.
- **Potency & TMDD Kinetics:** Human liver microsome (HLM) HTRF `IC50 = 26.0 nM` (`pChEMBL = 7.58`; `CHEMBL3705291`, `CHEMBL3887205`, `CHEMBL5732340`; `80 nM` cortisone, `200 µM` NADPH, `37 °C`). Population TMDD modeling of human SRD PK/PD (`PMID: 38652112`) derives `kon = 0.102 nM⁻¹·h⁻¹`, `koff = 0.11 h⁻¹` ⇒ **`Kd = 1.08 nM`** (residence time `9.1 h`, dissociative `t1/2 = 6.3 h`), hepatic target pool `8,000 nmol` (`~2.74 mg`).
- **Regulatory Status:** Investigational; halted after Phase 2 (`NCT02150824`). **No FDA label** (openFDA exact queries return `404`), DailyMed entry, or EMA EPAR (`PMID: 36478142`).
- **Physicochemistry (PubChem/ChEMBL):** `C21H18N4O` | `MW = 342.40 g/mol` | `XLogP3 = 3.0` (`ALogP = 3.38`) | `TPSA = 72.8 Å²` | `HBD = 1`, `HBA = 3` | `RotB = 1` | charge `0` | `QED = 0.74` | `0` Ro5 violations.

## 2. Dosing, Bioavailability, Metabolism, Binding & Tissue Distribution

| Parameter | Verified Clinical / ADME Evidence | Source |
| :--- | :--- | :--- |
| **Oral dosing** | **SRD:** `2.5–360 mg` oral solution (HP-β-CD `100 mg/mL`). **MRD 14 d:** `10–360 mg QD` solution. **Ph2 28 d:** `20, 80, 240 mg QD` tablet (± metformin `850–2,500 mg/d`), **fasted**. Target active dose: `≥40–80 mg QD`. | `PMID: 34391480`; `36343645`; `36478142` |
| **Absolute `%F`** | **Not disclosed** (no human IV arm). Low `CL/F` (`2.01–6.47 L/h` vs hepatic flow `Qh ≈ 90 L/h`) suggests low hepatic extraction (`EH,max ≈ 0.04–0.05` if `Fa·Fg ≈ 1`). | `PMID: 36343645` |
| **Tablet BA / food** | Tested in `NCT02161432` (BI `1307.3`; EudraCT `2013-004627-37`, completed Sep 2014). **Results unpublished.** Ph2 dosed fasted. | `NCT02161432`; `PMID: 36478142` |
| **Metabolism** | Major non-CYP **benzimidazole *N*-methylation** to regioisomer **M1** via microsomal **thiol *S*-methyltransferase (TMT)** (DCMB-sensitive); **7-fold inter-patient M1 exposure variance** (`n = 8` T2DM). Minor *in vitro* regioisomer **M14** via HNMT/TMT. | `PMID: 29514826` (`DMD 2018;46:770-778`) |
| **CYP / DDI** | CYP/UGT phenotyping undisclosed. Completed DDIs **unpublished**: `NCT02254148` (CYP1A2/2C9/2C19/2D6/3A4, P-gp/digoxin), `NCT02305901` (CYP2C8 repaglinide, CYP2B6 bupropion), `NCT02109679` (metformin). In Ph2, metformin raised BI-187004 exposure `~7%` (D1) / `~9%` (ss). | `NCT02254148`; `NCT02305901`; `PMID: 36478142` |
| **Renal (`fe`, `CLR`)** | Minor: `fe0–72h = 3.00–4.93%` (SD); `fe0–24h = 3.82–6.14%` (D1); `fe0–24,ss = 5.83–10.3%` (D14). `CLR,0–24 = 0.161–0.384 L/h` (`2.2–5.3%` of `7.2 L/h` GFR; `2.8–6.7%` of Ph2 eGFR `~95 mL/min`). | `PMID: 34391480`; `36343645` |
| **Protein binding (`fu`)** | **Numeric `fu` not disclosed.** Internal BI *in vitro* data (`PMID: 36343645`) report no PPB increase down to `10 nM` and unchanged blood-cell partitioning at `10–100 nM`. Evaluated below at `fu = 0.01–0.10`. | `PMID: 36343645` |
| **TMDD / nonlinearity** | `AUC0–24/dose` jumps `3.5×` from `2.5→5 mg` SD (`84.8→298 nM·h/mg`). SD `t1/2` falls `33.5→13.4–14.5 h` (`5→160–360 mg`), whereas D14 ss `t1/2` hits **`106–124 h`** with extended sampling. At `>80 mg` QD, Ph2 `CL/F,ss` rises `~79%` (`240` vs `20 mg`). | `PMID: 34391480`; `36343645`; `36478142`; `38652112`; `36479709` |
| **AT & BBB distribution** | Subcutaneous **AT:plasma = `8.58–11.4%`** (24 h SD) and **`9.79–16.3%`** (D15 trough ss; `13.9–36.2%` early D2). **Human BBB/CSF/PET unmeasured.** Neutral low-TPSA scaffold (`MW 342.4`, `TPSA 72.8 Å²`, `HBD 1`, `XLogP 3.0`) permits passive diffusion, but P-gp/BCRP efflux and `Kp,uu,brain` are unknown. | `PMID: 34391480`; `36343645`; cf. `PMID: 39748632` |

## 3. Human Clinical PK Parameters (Geometric Means, `MW = 342.40 g/mol`)

LC-MS/MS plasma assay (`3–3,000 nM`). **SRD:** healthy overweight/obese men (`NCT01587417`, `n = 6/dose`, `PMID: 34391480`). **MRD D14:** overweight/obese T2DM (`NCT01874483`, `n = 8/dose`, `PMID: 36343645`). Ph2 tablet PK (`NCT02150824`, `PMID: 36478142`) is in unpublished Table S2 (qualitatively consistent).

| Cohort / Dose | `tmax` [h] | `Cmax` [nM] (`µM` / `ng/mL`) | `C24` [nM] (`ng/mL`) | `AUC` [nM·h/L] (`ng·h/mL`)* | `t1/2` [h] | `CL/F` [L/h] | `Vz/F` [L] | AT `C24` [nM] | AT Inh. 24 h |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| SRD 2.5 mg | 1.0 | 11.8 (0.012 / 4.0) | 4.54 (1.6) | 212 (73)† | ND | ND | ND | — | — |
| SRD 5 mg | 1.0 | 150 (0.15 / 51.4) | 30.0 (10.3) | 2,500 (856) | 33.5 | 5.82 | 281 | — | — |
| SRD 40 mg | 1.0 | 2,210 (2.21 / 757) | 321 (110) | 25,900 (8,868) | 18.9 | 4.50 | 123 | 27.5 | 84.6% |
| SRD 80 mg | 2.25 | 2,460 (2.46 / 842) | 878 (301) | 51,100 (17,497) | 17.1 | 4.56 | 113 | 84.5 | 93.5% |
| SRD 160 mg | 1.0 | 8,310 (8.31 / 2,845) | 1,630 (558) | 111,000 (38,006) | 14.5 | 4.21 | 87.9 | 168 | 97.9% |
| SRD 360 mg | 1.0 | 13,400 (13.4 / 4,588) | 2,690 (921) | 191,000 (65,398) | 13.9 | 5.48 | 110 | 307 | 98.6% |
| MRD D14 10 mg | 0.83 | 1,240 (1.24 / 425) | 322 (110) | 14,500 (4,965) | **106**‡ | 2.01 | 308 | 45.5 | 73.8% |
| MRD D14 20 mg | 0.83 | 1,940 (1.94 / 664) | 520 (178) | 23,000 (7,875) | 69.2 | 2.53 | 253 | 66.1 | 78.1% |
| MRD D14 40 mg | 0.83 | 3,400 (3.40 / 1,164) | 744 (255) | 26,900 (9,211) | 42.8 | 3.16 | 195 | 74.2 | 87.6% |
| MRD D14 80 mg | 1.25 | 4,930 (4.93 / 1,688) | 1,360 (466) | 58,800 (20,133) | 60.3 | 3.97 | 346 | 140 | **94.1%** |
| MRD D14 160 mg | 0.67 | 12,100 (12.1 / 4,143) | 2,430 (832) | 127,000 (43,485) | 43.1 | 3.69 | 230 | 238 | **96.3%** |
| MRD D14 240 mg | 0.67 | 15,000 (15.0 / 5,136) | 2,280 (781) | 145,000 (49,648) | 51.5 | 4.84 | 359 | 245 | **93.1%** |
| MRD D14 360 mg | 1.50 | 15,500 (15.5 / 5,307) | 2,780 (952) | 162,000 (55,469) | **124**‡ | 6.47 | 1,160 | 454 | **97.5%** |

*\*SRD: `AUC0–∞`; MRD D14: `AUCτ,ss`. †`AUC0–24`. ‡`≥14 d` post-dose sampling. `Rac(AUC)` D14/D1 = `0.97–1.93×`. Urinary `(aTHF+THF)/THE` fell `54.8%` (`2.5 mg`) and plateaued at **`66.7–71.3%`** (`5–360 mg` SD, `PMID: 34391480`).*

## 4. Free-Concentration Math (`Cmax,u = Cmax,total × fu`) & Target Engagement

Since exact human `fu` is **undisclosed**, sensitivity is shown across `fu = 0.01–0.10` (`90–99% PPB`; cf. `CLR/GFR = 0.022–0.053` where `CLR = fu·GFR + CLsec − CLreabs`). Notably, **`fu = 0.01`** combined with TMDD **`Kd = 1.08 nM`** (`PMID: 38652112`) predicts `Occ = C24,u/(C24,u + Kd)` matching observed D15 AT trough inhibition across all 7 MRD doses (`10 mg`: `74.9%` vs `73.8%`; `40 mg`: `87.3%` vs `87.6%`; `80 mg`: `92.7%` vs `94.1%`; `160 mg`: `95.8%` vs `96.3%`; `240 mg`: `95.5%` vs `93.1%`; `360 mg`: `96.3%` vs `97.5%`).

| D14 Dose (`Cmax` / `C24`) | `fu` | `Cmax,u` (`Cmax×fu`) [nM (`µM`)] | `C24,u` [nM] | `/ Kd 1.08 nM` | `/ IC50 26 nM` | `/ 100 nM` | `/ 1 µM` | `/ 10 µM` | `C24,u/26 nM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 80 mg (`4,930`/`1,360`) | 0.01 | `4,930×0.01 = 49.3` (0.049) | 13.6 | 45.6× | 1.90× | 0.49× | 0.049× | 0.0049× | 0.52× |
| 80 mg (`4,930`/`1,360`) | 0.03 | `4,930×0.03 = 147.9` (0.148) | 40.8 | 136.9× | 5.69× | 1.48× | 0.148× | 0.0148× | 1.57× |
| 80 mg (`4,930`/`1,360`) | 0.05 | `4,930×0.05 = 246.5` (0.247) | 68.0 | 228.2× | 9.48× | 2.46× | 0.246× | 0.0246× | 2.62× |
| 80 mg (`4,930`/`1,360`) | 0.10 | `4,930×0.10 = 493.0` (0.493) | 136.0 | 456.5× | 18.96× | 4.93× | 0.493× | 0.0493× | 5.23× |
| 240 mg (`15,000`/`2,280`) | 0.01 | `15,000×0.01 = 150.0` (0.150) | 22.8 | 138.9× | 5.77× | 1.50× | 0.150× | 0.0150× | 0.88× |
| 240 mg (`15,000`/`2,280`) | 0.03 | `15,000×0.03 = 450.0` (0.450) | 68.4 | 416.7× | 17.31× | 4.50× | 0.450× | 0.0450× | 2.63× |
| 240 mg (`15,000`/`2,280`) | 0.05 | `15,000×0.05 = 750.0` (0.750) | 114.0 | 694.4× | 28.85× | 7.50× | 0.750× | 0.0750× | 4.38× |
| 240 mg (`15,000`/`2,280`) | 0.10 | `15,000×0.10 = 1,500.0` (1.500) | 228.0 | 1,388.9× | 57.69× | 15.00× | 1.500× | 0.1500× | 8.77× |

Even at `fu = 0.01`, `80–240 mg QD` sustains `C24,u/Kd(1.08 nM) = 12.6–21.1×` and `Cmax,u/IC50(26 nM) = 1.9–5.8×`, explaining continuous 24-h inhibition and `13 d` post-cessation PD persistence (`PMID: 36478142`). For hypothetical `1–10 µM` targets, exposure is sub-saturating (`≤0.75×` at `fu ≤ 0.05`).

## 5. ClinicalTrials.gov, Aging Context & Safety Signals

- **All 7 BI-187004 Trials (`COMPLETED`; no CT.gov results; EU-CTR `2013-003646-16` posted):** `NCT01587417` (`1307.1`, Ph1 SRD, `n=72`), `NCT01874483` (`1307.2`, Ph1 MRD 14 d, `n=71`), `NCT02161432` (`1307.3`, Ph1 tablet/food effect), `NCT02150824` (`1307.4`, Ph2 28 d, `n=103`, T2DM ages 18–80), `NCT02109679` (`1307.7`, metformin DDI, `n=16`), `NCT02254148` (`1307.19`, CYP/P-gp DDI, `n=24`), `NCT02305901` (`1307.20`, CYP2C8/2B6 DDI, `n=18`). **None target aging, AD, sarcopenia, or inflammation.**
- **11β-HSD1 Class Aging/CNS/Metabolic Trials:** Emestedastat/Xanamem (`CHEMBL6068050`: `NCT03830762` healthy elderly, `NCT02727699`/`NCT06125951` AD, `NCT05657691` MDD cognition; `PMID: 39748632`, `37941106`); ABT-384 (`CHEMBL4297256`: `NCT01137526` AD); AZD-4017 (`CHEMBL2153191`: `NCT03313297` diabetic skin healing, `NCT03111810` Cushing's, `NCT02017444` IIH); RO5093151 (`NCT01277094` NAFLD). Benchmarks: INCB-13739 (`CHEMBL5095347`, `PMID: 20413513`), BI-135585 (`PMID: 26799632`, `25445047`), BMS-823778 (`CHEMBL4297457`), clofutriben/SPI-62 (`CHEMBL5314513`, `PMID: 36479709`).
- **Safety Nuances (`244` treated, `0` deaths, `0` SAEs):** (1) **Resting pulse rise** at D28 (`+1.8±8.2`, `+2.3±8.3`, **`+8.5±6.4 bpm`** at `20/80/240 mg`; `+3.4±8.3` with metformin vs `+0.3`/`−0.8` placebo, `PMID: 36478142`); (2) **1 SVT discontinuation** at `360 mg QD` (D6, propafenone-cardioverted, `PMID: 36343645`); (3) **HPA-axis activation** (`1.7–2.5×` urinary corticosteroids; zona fasciculata hypertrophy preclinically; class `11KT` `2–3×` rise with AZD-4017, `PMID: 38551804`); (4) **WMG increase** vs placebo (`+18.5/+15.1/+15.4 mg/dL` at `20/80/240 mg` Arm 1; `p < 0.05` reported for `80` & `240 mg`, `PMID: 36478142`).

## 6. Conclusion

**`PK_REACHABLE_CHRONIC`** — BI-187004 achieves durable once-daily peripheral 11β-HSD1 inhibition (`~70%` hepatic; `93–98%` 24-h adipose trough) at `40–80 mg QD` with long ss `t1/2` (`43–124 h`) and `Cmax,u` well above `Kd` (`1.08 nM`) and `IC50` (`26 nM`). Any geroscience repurposing should cap dose at `≤40–80 mg QD` (avoiding `≥240 mg` tachycardia risk) and resolve experimental `fu`, `%F`, `Kp,uu,brain`, TMT/M1 pharmacogenetics, and chronic HPA/11KT effects.