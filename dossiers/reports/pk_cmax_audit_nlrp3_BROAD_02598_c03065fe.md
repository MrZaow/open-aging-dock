<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02598 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacokinetics & Translational Exposure Audit: LY2157299 (Galunisertib) vs. NLRP3

**Task Key:** `pk_cmax_audit:nlrp3_BROAD_02598` | **Candidate:** `nlrp3_BROAD_02598` (`BROAD_02598`)  
**Compound:** Galunisertib (`LY2157299`, `CHEMBL2364611`, InChIKey: `IVRXNBXKWIJUQB-UHFFFAOYSA-N`)  
**Target:** NLRP3 (`UniProt: Q96P20`, `CHEMBL1741208`) | **In Silico Docking / MD:** `-9.43 kcal/mol`, `STABLE_BINDER`  
**Regulatory Status:** Investigational; **NO FDA/EMA approval** (`DailyMed`: 0 SPLs; `OpenFDA`: 404). ChEMBL `max_phase = 2.0` (CT.gov includes Phase 2/3 trials `NCT02008318`, `NCT07321860`). Discontinued by Eli Lilly in January 2020.  
**Verdict:** **`PK_SAFETY_BLOCK`**

---

## 1. Executive Verdict & Translational Rationale

**`PK_SAFETY_BLOCK`** — Although oral galunisertib (`150 mg BID`, `300 mg/day` free-base equivalent) achieves total steady-state plasma `Cmax` of **`990 ng/mL` (`2.68 μM`, Cycle 1 Day 14)** and **`800 ng/mL` (`2.17 μM`, Cycle 2 Day 14)**, it **cannot be repurposed safely for chronic NLRP3 inhibition in aging or inflammaging**. Four convergent barriers block translation:

1. **Class-Based Cardiovascular Toxicity Wall (Chronic Dosing Blocked):** Continuous dosing for 1–6 months in rats and dogs caused **heart valve lesions (valvulopathy with inflammatory infiltrates)** and **ascending aorta/aortic arch aneurysms**, mimicking Loeys–Dietz syndrome (`PMID:26309397`, `PMID:25488804`, `PMID:35122773`). Additional class toxicities include **bone physeal dysplasia** and **chronic skin/gut inflammation** (`PMID:26309397`). Consequently, Eli Lilly restricted *every* human trial to an **intermittent 14 days ON / 14 days OFF (28-day cycle)** oncology schedule with intensive cardiac surveillance.
2. **Severe Nanomolar Off-Target Polypharmacology vs. Unvalidated NLRP3 Activity:** ChEMBL contains **0 bioactivity records** linking `CHEMBL2364611` to human NLRP3 (`CHEMBL1741208`), whereas validated kinase affinities span **`Kd = 11–79 nM`** across **RIPK3, ALK4 (ACVR1B), MINK1, RIPK2, and TGFBR1/ALK5** (`CHEMBL3991601`, `PMID:26309397`, `PMID:29467918`). Even at low unbound fractions (`fu = 0.05–0.10`), clinical exposure saturates these kinases long before reaching any unverified `1–10 μM` direct NLRP3 binding threshold.
3. **Intact-BBB Efflux Restriction (`~24-fold`):** Galunisertib is a potent substrate of human **ABCB1 (P-gp/MDR1)**; brain-to-plasma exposure rises **~24-fold** in `Abcb1a/1b-/-` mice (`PMID:31304590`), sharply limiting CNS free concentrations for microglial NLRP3 indications.
4. **Incomplete Public ADME Disclosure & CYP3A4 DDI Risk:** Because no NDA/MAA was filed, **human absolute oral bioavailability (`%F`)**, **high-fat food effect (`NCT01965808`)**, and **human plasma protein binding (`fu`)** are absent from regulatory labels and peer-reviewed abstracts. Radiolabeled mass balance (`NCT01746004`, `PMID:28436712`) established hepatic **CYP3A4-mediated metabolism** as the primary human elimination route, with static modeling predicting a **4.7-fold AUC increase** with itraconazole.

*(Note vs. `PK_PULSE_ONLY`: Intermittent 14-on/14-off pulsing mitigated overt clinical valvulopathy in short oncology trials and is being explored for fatal ALS in `NCT07321860`; however, for an OpenAgingLab chronic NLRP3/inflammaging target without validated NLRP3 potency, on-target ALK5/ALK4/RIPK3 toxicity dictates **`PK_SAFETY_BLOCK`**.)*

---

## 2. Physicochemical Identity & Curated Bioactivity Profile

| Property / Target | Verified Value | Source |
| :--- | :--- | :--- |
| Formula / MW (anhydrous free base) | `C22H19N5O` / **`369.43 Da`** (`monohydrate` dosed clinically) | `CHEMBL2364611` |
| Canonical SMILES | `Cc1cccc(-c2nn3c(c2-c2ccnc4ccc(C(N)=O)cc24)CCC3)n1` | `CHEMBL2364611` (exact task match) |
| ALogP / TPSA / HBD / HBA / Ro5 | `3.51` / `86.69 Å²` / `1` / `5` / `0 violations` | `CHEMBL2364611` |
| Primary Target: **TGFBR1 / ALK5** (`P36897`) | `Kd = 79 nM`; `Ki = 86 nM`; `IC50 = 51–172 nM` (T204D `4.1 nM`); `p3TP-lux IC50 = 47 nM` | `CHEMBL4439`, `CHEMBL3991601`, `PMID:26309397`, `PMID:29467918` |
| **RIPK3** (`CHEMBL1795199`) | **`Kd = 11.0 nM`** (kinobeads) | `CHEMBL3991601` |
| **ACVR1B / ALK4** (`CHEMBL5310`) | **`Kd = 16.0 nM`**; `IC50 = 77.7–199 nM` | `CHEMBL3991601`, `CHEMBL3259733`, `PMID:29467918` |
| **MINK1** (`CHEMBL5518`) | **`Kd = 18.0 nM`**; `IC50 = 190 nM` | `CHEMBL3991601`, `PMID:29467918` |
| **RIPK2** (`CHEMBL5014`) | **`Kd = 38.0 nM`**; `IC50 = 44–220 nM` | `CHEMBL3991601`, `CHEMBL3259733`, `PMID:26309397` |
| **TGFBR2** | `IC50 = 210 nM` (DiscoverX, no ATP) | `PMID:26309397`, `PMID:29467918` |
| **MAP4K4** (`CHEMBL6166`) / **VEGFR2** (`CHEMBL279`) | `IC50 = 263–280 nM` / `IC50 = 442 nM` | `CHEMBL4842363`, `CHEMBL3259733` |
| **MAPK14 / p38α** (`CHEMBL260`) / **GAK** (`CHEMBL4355`) | `IC50 = 405–783 nM` / `Kd = 495 nM` | `CHEMBL3632597`, `CHEMBL3991601` |
| **NLRP3** (`Q96P20`, `CHEMBL1741208`) | **No curated direct binding/IC50 data (`n = 0`)** | ChEMBL API query |

*Mechanistic caveat:* Literature mentioning LY2157299 and NLRP3/cytokines (`PMID:35279552`, `PMID:39949498`) reflects **indirect pathway crosstalk** via TGF-β/Smad signaling (and potentially potent RIPK3/RIPK2/MINK1 inhibition in innate immune cells), *not* direct NLRP3 NACHT ATPase blockade. In TAA-induced liver fibrosis, pyrazole derivative J-1063 outperformed LY2157299 (`PMID:35279552`).

---

## 3. Clinical Pharmacokinetics & ADME Parameter Table

| PK / ADME Parameter | Value (Human Clinical / ADME) | Variability / Notes | Source |
| :--- | :--- | :--- | :--- |
| Standard Clinical Regimen | **150 mg PO BID (300 mg/day)**, **14d ON / 14d OFF** (28-d cycle) | No continuous dosing approved; therapeutic window `160–360 mg/day` | `PMID:24868575`, `PMID:25424852`, `PMID:25529192` |
| Absolute Oral Bioavailability (`%F`) | **Not publicly disclosed** | No human IV microdose/NDA data published; RBA study showed RC tablets reduced `Cmax` ~22% and delayed `tmax` ≥1 h vs. HSWG with similar `AUC` | `PMID:27990167` (`PMC5147053`) |
| Food Effect (`NCT01965808`) | **Completed, unpublished / no CT.gov results** | Single 150 mg fasted vs. high-fat meal; **PPIs (omeprazole)** showed no apparent PK impact in Phase 1 | `NCT01965808`, `PMID:25529192` |
| `tmax,ss` | **0.5–2.0 h** (dose-independent) | Rapid oral absorption; Japanese Ph1 `≤2 h` | `PMID:25529192`, `PMID:31482224`, `PMID:26526984` |
| `Cmax,ss` — **300 mg/day (150 mg BID)** | **C1 D14: `990 ng/mL` (`2.680 μM` / `2,680 nM`)**<br>**C2 D14: `800 ng/mL` (`2.165 μM` / `2,165 nM`)** | Mean (`%CV = 57%` C1; `58%` C2); pooled BSV `55%`, WSV `31%`; linear 40–300 mg/day (`1.61×` per 2× dose) | `PMID:25529192` (`PMC4387272`, Table 2) |
| `Cmax,ss` — 40 / 80 / 160 / 240 mg/day | `220` / `350` / `630` (C2: `790`) / `660 ng/mL` (`0.60` / `0.95` / `1.71` / `1.79 μM`) | Day 14 steady state, mean (`%CV = 44–92%`) | `PMID:25529192` (Table 2) |
| `AUC(0,∞)` (150 mg dose / τ = 12 h) | **C1 D14: `3,730 ng·h/mL` (`10.10 μM·h`)**<br>**C2 D14: `2,930 ng·h/mL` (`7.93 μM·h`)** | `%CV = 46%` (C1), `63%` (C2); matches `150 mg / 38 L/h = 3,947 ng·h/mL`. Daily `AUC0–24 ≈ 7,895 ng·h/mL` (`21.37 μM·h`); `Cavg,ss` ON-days = `329 ng/mL` (`0.89 μM`) | `PMID:25529192`, `PMID:24868575` (`2.43–3.7 mg·L⁻¹·h`) |
| Accumulation | **None** over 14-d BID dosing | Day 1 and Day 14 `AUC(0–∞)` comparable | `PMID:25529192` |
| Terminal Half-Life (`t1/2`) | **`8.0–8.6 h`** (parent); **`10.0 h`** (total `¹⁴C`); **`9 h`** (Japanese) | Preclinical `t1/2`: mouse `0.3 h`, rat `0.53 h`, dog `2.26 h` | `PMID:25529192`, `PMID:28436712`, `PMID:26526984`, `PMID:26309397` |
| Apparent Clearance (`CL/F`) & `Vss/F` | **`CL/F = 32.0–38.0 L/h`**; **`Vss/F = 175–210 L`** | FIH: `38 L/h`, `210 L`; HCC `NCT01246986`: `33.6 L/h` (48% CV); MDS `NCT02008318`: `32 L/h` (52% CV); GBM `NCT01582269`: `37.5 L/h`, `175 L`, `ka = 2.28 h⁻¹`. Age was sole significant covariate (`n = 297`, 22–84 yr) | `PMID:25529192`, `PMID:31482224`, CT.gov results |
| Plasma Protein Binding (`fu`) | **Not publicly disclosed** | Evaluated quantitatively via sensitivity grid (`fu = 0.05–1.00`) in Section 4 | Literature/DB audit |
| Circulating Species & Metabolism | Parent **`40.3%`** of `¹⁴C AUC0–24h`; 7 plasma metabolites: **M5/LSN3199597** (`10.7%`, mono-oxidation, much weaker), **M4** (`9.0%`, glucuronide of M3) | Primary human enzyme: **CYP3A4** (slow in hepatocytes); predicted **itraconazole DDI AUC ratio = `4.7×`** (`~17,531 ng·h/mL`, `47.5 μM·h`). Mouse `Cyp3a-/-` `1.9×` `AUC0–1h`; human `CYP3A4-Tg` unchanged; no EIAE impact in 3 pts | `PMID:28436712`, `PMID:29405089`, `PMID:31304590`, `PMID:25529192` |
| Mass Balance & Excretion (`NCT01746004`) | **Feces `64.5%` / Urine `36.8%`** (total `101.3%`) | Single 150 mg `[¹⁴C]` dose (`100 µCi`, `n = 6` healthy). Only **`13.0%` parent unchanged** in excreta (hepatic clearance dominant) | `PMID:28436712` |
| BBB / CNS Penetration | **Strongly restricted by ABCB1 (P-gp)** | Brain-to-plasma ratio **`~24×` higher** in `Abcb1a/1b-/-` vs. WT mice (elacridar restores WT to KO level); `Abcg2-/-` alone unchanged. Human CSF data not reported | `PMID:31304590` |

*Preclinical PK/PD anchor:* Mouse tumor `TEC50` for pSMAD inhibition = `0.30–0.34 μM`, requiring `3–6 μM` total `Cmax` for maximal inhibition (`PMID:29467918`). Human PBMC pSMAD2 inhibition at `160 mg/day` reached `39%` observed (`34%` fitted, 95% CI: `−26%` to `65%`) post-dose Day 12/15 (`PMID:25529192`).

---

## 4. Unbound Concentration Math & Target-Engagement Sensitivity (`Cmax,u / IC50`)

Using molecular weight **`369.43 g/mol`** (free base `C22H19N5O`):  
- **300 mg/day (150 mg BID), Cycle 1 Day 14:** `Cmax,total = 990 ng/mL ÷ 369.43 = 2.680 μM` (**`2,679.8 nM`**)  
- **300 mg/day (150 mg BID), Cycle 2 Day 14:** `Cmax,total = 800 ng/mL ÷ 369.43 = 2.165 μM` (**`2,165.5 nM`**)  
- **Formula:** `Cmax,u = Cmax,total × fu` (sensitivity grid because human `fu` is undisclosed)

| Assumed Human `fu` | `Cmax,u` (C1 D14) | `Cmax,u` (C2 D14) | `Cmax,u / 100 nM` (C1) | `Cmax,u / 1 μM` (C1) | `Cmax,u / 10 μM` (C1) | Off-Target Risk (`ALK5 Kd 79 nM`; `RIPK3 Kd 11 nM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `0.05` | **`134.0 nM`** (`0.134 μM`) | `108.3 nM` | **`1.34×`** | `0.13×` | `0.013×` | **`1.7×` ALK5**; **`12.2×` RIPK3** |
| `0.10` | **`268.0 nM`** (`0.268 μM`) | `216.5 nM` | **`2.68×`** | `0.27×` | `0.027×` | **`3.4×` ALK5**; **`24.4×` RIPK3** |
| `0.20` | **`536.0 nM`** (`0.536 μM`) | `433.1 nM` | **`5.36×`** | `0.54×` | `0.054×` | **`6.8×` ALK5**; **`48.7×` RIPK3** |
| `0.50` | **`1,339.9 nM`** (`1.340 μM`) | `1,082.7 nM` | **`13.40×`** | **`1.34×`** | `0.134×` | **`17.0×` ALK5**; **`121.8×` RIPK3** |
| `1.00` *(total upper bound)* | `2,679.8 nM` (`2.680 μM`) | `2,165.5 nM` | `26.80×` | `2.68×` | `0.268×` | `33.9×` ALK5; `243.6×` RIPK3 |

**Illustrative Intact-BBB Brain Free Exposure (`PMID:31304590`, ~24× P-gp efflux → `Kp,uu,brain ≈ 1/24 = 0.042`):**  
- At `fu = 0.10`: `Cmax,u,brain ≈ 268.0 ÷ 24 =` **`11.2 nM`** (`0.11×` at `100 nM`; `0.011×` at `1 μM`).  
- At `fu = 0.20`: `Cmax,u,brain ≈ 536.0 ÷ 24 =` **`22.3 nM`** (`0.22×` at `100 nM`; `0.022×` at `1 μM`).

**Critical Takeaway:** Achieving `Cmax,u / IC50 ≥ 1` for NLRP3 requires a **genuine direct NLRP3 `IC50 ≤ 100–300 nM`**, which is completely unproven (0 ChEMBL assays) and *still* fails in the CNS due to P-gp efflux — while simultaneously achieving `1.7–48.7× Kd` coverage over ALK5/ALK4/RIPK2/RIPK3/MINK1!

---

## 5. Safety, Cardiovascular Signals & ClinicalTrials.gov Landscape

- **Total Trials Identified:** **26 interventional studies** on ClinicalTrials.gov (23 oncology, 3 healthy-volunteer PK/QT, **0 healthy-aging/longevity trials**, and **1 planned neurodegenerative trial**).
- **Cardiac & Safety Data:** In FHD monitoring (`n = 79`, `PMID:25488804`), 1 asymptomatic patient showed a 2-grade mitral/tricuspid regurgitation increase with no troponin I elevations or aortic aneurysms over intermittent cycles. However, in CT.gov SAE tables: **Phase 2/3 MDS (`NCT02008318`) reported serious cardiac failure in `2/41` (`4.9%`) patients at 150 mg BID intermittent**; **HCC (`NCT01246986`)** logged isolated serious left ventricular dysfunction/failure, cardiac failure, and acute MI events in comorbid advanced-cancer cohorts. Japanese Phase 1 (`NCT01722825`, `PMID:26526984`) reported BNP increases (`2/12`), leukopenia (`2/12`), and rash (`2/12`).
- **Key Trials:**
  - *PK / ADME / QT:* `NCT01746004` (`[¹⁴C]` ADME, `PMID:28436712`), `NCT01965808` (food effect, unpublished), `NCT02752919` (QT, unpublished).
  - *Phase 2/3 Oncology:* `NCT02008318` (MDS, HI-E `24.4%` IWG 2006, `PMID:31481511`), `NCT01246986` (HCC, `PMID:30963691`, `PMID:31295152`), `NCT01582269` (recurrent GBM, negative OS `8.0` vs. `7.5 mo`, `PMID:26902851` — note CT.gov summary typo says "300 mg BID" whereas the published paper confirms **`300 mg/day` = 150 mg BID**), `NCT01220271` (newly diagnosed glioma, negative, `PMID:32140889`), `NCT01373164` (pancreatic, `PMID:30318515`), `NCT02688712` (rectal, `PMID:35952709`), `NCT02423343` (+nivolumab), `NCT02734160` (+durvalumab), `NCT02452008` (+enzalutamide, active not recruiting), `NCT05700656` (CRC peritoneal, active not recruiting).
  - *Age-Related Neurodegeneration (Non-Oncology):* **`NCT07321860`** (`NOT_YET_RECRUITING`, est. start `2026-06-30`, Gipfel Life Sciences GmbH; Phase 2/3, `n = 60`): *partial* TGF-βR1 inhibition with galunisertib + nerandomilast (PDE4B inhibitor) in **GREM2-positive ALS** — underscoring that even new non-oncology repurposing restricts ALK5 blockade to severe fatal disease with *partial* inhibition.
- **Preclinical Anti-Fibrosis / Senescence Context:** Modest ex vivo antifibrotic activity in human precision-cut liver slices (`PMID:28691737`) and discarded human donor kidneys via localized normothermic machine perfusion (`PMID:43053590`, avoiding systemic exposure), plus SASP modulation (`PMID:41634464`).

---

## 6. Final Recommendation

**Verdict: `PK_SAFETY_BLOCK`.** Do **not** advance systemic galunisertib (`LY2157299`) as an oral NLRP3 geroprotector or chronic inflammaging candidate. Before any scaffold-hopping effort can proceed, medicinal chemistry must: **(1)** experimentally measure direct NLRP3 ATPase/inflammasome `IC50` (currently `0` ChEMBL records) to separate direct NLRP3 binding from TGFBR1/ALK4/RIPK2/RIPK3/MINK1 off-targets, **(2)** eliminate TGF-βR1/ALK5 and RIPK3/ALK4 potency to remove valvulopathy/aortic aneurysm risk, and **(3)** redesign away from **ABCB1 (P-gp)** efflux (`~24×` CNS barrier) if targeting neuroinflammation. Localized organ delivery (e.g., ex vivo perfusion or inhaled/tissue-restricted analogs as in `PMID:35122773`, `PMID:43053590`) remains the only lower-risk translational path for the parent TGF-βR1 chemotype.