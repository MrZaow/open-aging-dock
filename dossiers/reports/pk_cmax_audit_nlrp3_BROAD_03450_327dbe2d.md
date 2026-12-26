<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03450 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK / Cmax Exposure Audit: Pimodivir vs. NLRP3

- **Candidate:** `nlrp3_BROAD_03450` — **pimodivir** (`VX-787`, `JNJ-63623872`, `JNJ-872`)
- **Identifiers:** `CHEMBL3318007` (freebase; HCl hemihydrate salt `CHEMBL3989964`), `PubChem CID 67286591`, `DrugBank DB14974`, `CAS 1629869-44-8`, `UNII DFC121MXC3`, InChIKey `JGPXDNKSIXAZEQ-SBBZOCNPSA-N`
- **SMILES:** `O=C(O)[C@H]1C2CCC(CC2)[C@@H]1Nc1nc(-c2c[nH]c3ncc(F)cc23)ncc1F`
- **Target:** Human NLRP3 (`UniProt Q96P20`, `CHEMBL1741208`, 1,036 aa) — computational consensus `-9.287 kcal/mol` (`STABLE_BINDER`); **0 experimental NLRP3 bioactivities** in ChEMBL (out of 1,334 `IC50` records on `CHEMBL1741208`).
- **Regulatory Status:** **Not FDA/EMA approved; discontinued in Phase 3 (August 2020).** OpenFDA labels/NDC (HTTP 404), DailyMed SPLs (`0`), and RxNav return no marketed record. `CHEMBL3318007` lists `max_phase = 3.0`, `first_approval = null`.
- **Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Executive Summary & Physicochemical Profile

Pimodivir is a first-in-class non-nucleoside inhibitor of the influenza A polymerase basic protein 2 (PB2) cap-binding domain (`EC50` 0.1–2.8 nM in MDCK cells; `Kd` 2.4 nM cap-midlink double domain vs. 1.2 µM for influenza B, `PDB:6EUV`; `PMID:25019388`, `PMID:25547360`, `PMID:41685158`). It succeeds against PB2 only because PB2 inhibition occurs at single-digit nanomolar potency, where trough free plasma levels (`Cmin,u` = 8.6–15.1 nM) provide 5.4×–9.4× coverage of cellular `EC50` (1.6 nM).

For **chronic NLRP3 repurposing**, free systemic exposure is severely constrained by high plasma protein binding (**99%**, `fu = 0.01`, `PMID:30724789`), moderate oral bioavailability (**~46%**, tablet), high inter-subject variability (`CV` 83%–113% in hospitalized adults), and **likely poor CNS penetration** due to a carboxylic acid (`TPSA` 103.8 Å², `HBD` 3, P-gp substrate). Across Phase 1–3 data at **600 mg PO BID**, unbound `Cmax,u` ranges from **30.9–39.8 nM** (outpatient / adult reference steady state) to **76.3–148.6 nM** (hospitalized, often co-dosed with oseltamivir, which elevates `Cmax` by 31%). Against realistic repurposing potencies (`IC50` = **1–10 µM**), `Cmax,u / IC50` is only **0.004×–0.15×**, far below sustained target engagement.

| Property | Freebase (`CHEMBL3318007`) | Source / Note |
| :--- | :--- | :--- |
| Formula / MW | `C20H19F2N5O2` / **399.40 g/mol** | HCl hemihydrate `CHEMBL3989964`: MW 453.88 |
| Lipophilicity | `ALogP` 3.60; `XLogP` 3.8 | `CHEMBL3318007`; `PubChem CID 67286591` |
| Polarity / H-bonds | `TPSA` 103.79 Å²; `HBD` 3; `HBA` 5 (RDKit) / 8 (PubChem) | `RTB` 4; Ro5 violations 0; `QED` 0.62 |
| Ionization | Carboxylic acid (anionic at pH 7.4) | Negative charge required for PB2 potency & kinase selectivity (`PMID:25827523`) |
| Preclinical PK | Rat (3 mg/kg): `F` 26%, `CL` 26.0 mL/min/kg, `t1/2` 3.5 h<br>Mouse (10 mg/kg PO): `F` 100%, `Vd` 7.1 L/kg, `CL` 30.9 mL/min/kg, `t1/2` 1.9 h | `PMID:25019388` (`CHEMBL3352362`); `PMID:30448415` (`CHEMBL4325902`) |

---

## 2. Human Pharmacokinetics, ADME & BBB Table (600 mg PO BID)

*Primary clinical references:* Hayden & Shindo 2019 (`PMID:30724789`, `PMC6416007`, Table 2 — synthesizing Janssen Phase 1 data including Deleu et al. 2018, `PMID:30098042`), OPAL Phase 2b (`NCT02532283`, `PMID:32604406`, `PMC9373154`, Table 2), and Phase 3 FLZ3001/FLZ3002 (`NCT03376321` / `NCT03381196`, `PMID:39172627`, `PMC11793051`). Note: secondary review `PMC11026552` erroneously cites `~20%` bioavailability alongside misattributed PA `I38T` mutations and is excluded in favor of `PMID:30724789` (`~46%`).

| PK / ADME Parameter | Human Value | Cohort / Conditions & Source |
| :--- | :--- | :--- |
| Standard clinical regimen | **600 mg PO BID** (`2 × 300 mg` tablets) × 5 days (7 days OPAL; optional +5 d extension FLZ3001) | Phase 2b/3 (`NCT02342249`, `NCT02532283`, `NCT03376321`, `NCT03381196`). SAD tested up to 3,000–3,200 mg (`NCT02658825`, `PMID:30724789`). |
| Oral bioavailability (`%F`) | **`~46%`** (tablet, estimated) | `PMID:30724789` Table 2. Dedicated IV vs. 600 mg PO study (`NCT02860806`, n=66) completed without posted results. |
| Food effect | **No AUC change; `+~50%` `Cmax`** | `PMID:30724789` Table 2 (`NCT02659735` evaluated fed/fasted formulations). |
| `Tmax` | **0.5–6 h** | `PMID:30724789` Table 2. |
| **Total `Cmax` (adult ref, ss)** | **1,590 ng/mL (3.981 µM)** | Mean steady state (`PMID:30724789` Table 2); `Cmin` = **345 ng/mL (0.864 µM)**. |
| **Total `Cmax` (OPAL, Day 3)** | Overall (n=35): **5,616 ± 4,074 ng/mL (14.06 µM)**<br>Elderly 65–85 y (n=15): **5,933 ± 4,427 ng/mL (14.85 µM)**<br>Non-elderly 18–64 y (n=20): **5,378 ± 3,888 ng/mL (13.47 µM)** | Hospitalized + oseltamivir 75 mg BID (`NCT02532283`, `PMID:32604406`). Elderly/non-elderly GMR: `Cmax` 111.7%, `AUC12h` 116.1%, `Cmin` 104.9%. 80-y-old outlier: `Cmax` 17,300 ng/mL. |
| **Total `Cmin` (OPAL, Day 3)** | Overall (n=36): **603 ± 655 ng/mL (1.51 µM)**<br>Elderly: **738 ± 892 ng/mL**; Non-elderly: **507 ± 414 ng/mL** | `PMID:32604406` (`CV` 112.9%). |
| **Phase 3 mean plasma levels** | FLZ3001 Hosp Day 5 (1.5–6 h post-dose, n=79): **3,046.7 ± 3,860.5 ng/mL (7.63 µM)**; pre-dose (n=82): **940.3 ng/mL (2.35 µM)**<br>FLZ3002 Outpt Day 3 (n=200): **1,233.0 ± 1,912.6 ng/mL (3.09 µM)**; Day 6: **933.8 ng/mL** | `NCT03376321` & `NCT03381196` ClinicalTrials.gov v2 posted results (note sparse/random timing). |
| **`AUC0-12h` (OPAL, Day 3)** | Overall: **23,224 ± 18,522 ng·h/mL (58.15 µM·h)**<br>Elderly: **27,386**; Non-elderly: **20,101 ng·h/mL** | `PMID:32604406` (`CV` 82.7%). Derived `CL/F` = `600,000 / 23,224` = **25.8 L/h** (`431 mL/min`); est. `CL` at `F=0.46`: **~11.9 L/h** (`198 mL/min`). |
| Accumulation (Day 1 → 10) | `Cmax`: **1.2×**; `AUC12h`: **1.8×** | Healthy volunteers, 600 mg BID (`PMID:30098042`). Steady state reached Days 3–4 (`PMID:30724789`). |
| Terminal `t1/2` | **13–28 h** (mean ~24 h; review range ~15–20 h) | `PMID:30724789` (~24 h, 13–28 h); `PMID:42434556` (~15–20 h). |
| Plasma protein binding (`fu`) | **99% bound (`fu = 0.01`)** | `PMID:30724789` Table 2. No decimal refinement published in accessible primary sources; sensitivity tested down to `fu = 0.001`. |
| **Unbound `Cmax,u` (`Cmax × fu`)** | Adult ref: **39.81 nM (0.040 µM)**<br>OPAL Overall: **140.61 nM (0.141 µM)**<br>OPAL Elderly: **148.55 nM (0.149 µM)**<br>FLZ3001 D5 post-dose: **76.28 nM (0.076 µM)** | Arithmetic: `(ng/mL ÷ 399.40) × 1,000 × 0.01`. Unbound `Cav,ss,u` (OPAL Overall) = **48.46 nM**; `Cmin,u` = **8.64 nM** (ref) / **15.10 nM** (OPAL). |
| Metabolism & clearance | **<10% metabolized in humans**: CYP3A4 + **aldehyde oxidase (AOX)** oxidation of 7-azaindole C2, plus **UGT glucuronidation** of the carboxylic acid | `PMID:30724789`, `PMID:28197323`, `PMID:36838837`, `PMID:41531980`. `14C` mass balance study `NCT02448004` (n=6) completed, results unposted. |
| Excretion | **Feces ~95%**; **urine ~5%** | Low renal elimination (`PMID:30724789`). |
| Transporters & DDIs | **P-gp substrate; OATP1B1 substrate & inhibitor**; CYP450 inhibition `>30 µM`. Oseltamivir: `+31%` pimodivir `Cmax` (90% CI 0.92–1.85), no change in `Cmin`/`AUC12h`. No clinically relevant DDI vs. pitavastatin or oral contraceptives reported (`PMID:29162476`). | `NCT02262715` (`PMID:30098042`), `NCT02595268`, `NCT02652650`, `NCT03768609` (cyclosporine, completed/unposted), `NCT02888327`. |
| **BBB / CSF / CNS distribution** | **Not reported in humans or accessible preclinical datasets** | Physicochemical risk predicts **low CNS penetration**: anionic acid at pH 7.4, `TPSA` 103.8 Å², `HBD` 3, **P-gp substrate**. Illustrative `Kp,uu` = 0.05–0.10 yields brain `Cmax,u` ≈ **2.0–4.0 nM** (ref) or **7.0–14.9 nM** (OPAL). |

*Note on `Cmax` spread (1,590 vs. 5,616 ng/mL):* OPAL combined hospitalized illness, **+31% oseltamivir `Cmax` boost**, high variability (`CV` 93%), and arithmetic mean (skewed by an 80-y-old outlier at 17,300 ng/mL), whereas `PMID:30724789` summarizes healthy/outpatient adults. Both regimens are audited below.

---

## 3. Target-Engagement Math (`Cmax,u / IC50`) for NLRP3

Using **`MW = 399.40 g/mol`** and **`fu = 0.01`**, exact arithmetic follows:
`Cmax,total (µM) = Cmax,total (ng/mL) / 399.40` ; `Cmax,u (nM) = Cmax,total (µM) × 1,000 × fu`

| Exposure Metric (600 mg PO BID) | Total (ng/mL) | Total (µM) | `fu` | **Free (nM)** | Ratio at `100 nM` | Ratio at `1 µM` | Ratio at `10 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Adult ref steady-state `Cmax` (`PMID:30724789`) | 1,590 | 3.981 | 0.01 | **39.81** | **0.40×** | **0.040×** | **0.0040×** |
| Adult ref `Cmax` + 50% food effect (est.) | 2,385 | 5.971 | 0.01 | **59.71** | **0.60×** | **0.060×** | **0.0060×** |
| Adult ref steady-state `Cmin` (`PMID:30724789`) | 345 | 0.864 | 0.01 | **8.64** | **0.086×** | **0.0086×** | **0.00086×** |
| OPAL Overall Day 3 `Cmax` (`PMID:32604406`) | 5,616 | 14.061 | 0.01 | **140.61** | **1.41×** | **0.141×** | **0.0141×** |
| OPAL Overall Day 3 `Cav,ss` (`AUC0-12h/12`) | 1,935.3 | 4.846 | 0.01 | **48.46** | **0.48×** | **0.048×** | **0.0048×** |
| OPAL Overall Day 3 `Cmin` (`PMID:32604406`) | 603 | 1.510 | 0.01 | **15.10** | **0.15×** | **0.015×** | **0.0015×** |
| OPAL Elderly (65–85 y) `Cmax` (`PMID:32604406`) | 5,933 | 14.855 | 0.01 | **148.55** | **1.49×** | **0.149×** | **0.0149×** |
| OPAL 80-y-old extreme outlier (2.5 SD) | 17,300 | 43.315 | 0.01 | **433.15** | **4.33×** | **0.433×** | **0.0433×** |
| FLZ3001 Hosp D5 1.5–6 h (`NCT03376321`) | 3,046.7 | 7.628 | 0.01 | **76.28** | **0.76×** | **0.076×** | **0.0076×** |
| FLZ3002 Outpt D3 mean (`NCT03381196`) | 1,233.0 | 3.087 | 0.01 | **30.87** | **0.31×** | **0.031×** | **0.0031×** |
| *Sensitivity:* Adult ref `Cmax` (`99.5%` PPB) | 1,590 | 3.981 | 0.005 | **19.90** | 0.20× | 0.020× | 0.0020× |
| *Sensitivity:* OPAL Overall `Cmax` (`99.9%` PPB) | 5,616 | 14.061 | 0.001 | **14.06** | 0.14× | 0.014× | 0.0014× |

- **Fractional occupancy check (Hill `n = 1`):** At `IC50 = 1 µM`, predicted peripheral NLRP3 occupancy is **3.8%** (`Cmax,u` 39.8 nM) to **12.3%** (OPAL 140.6 nM). Even at an optimistic **`100 nM`**, standard adult steady state yields only **28.5%** peak / **8.0%** trough occupancy; only OPAL peak (140.6 nM) transiently reaches **58.4%** (`13.1%` trough).
- **Known off-target context (`CHEMBL3318007`):** `GSK3β` (`CHEMBL262`) `Ki` = **1,600 nM** (`Cmax,u / Ki` = 0.025×–0.093×); human adenosine `A1` (`CHEMBL226`) 96% and `A2A` (`CHEMBL251`) 62% inhibition at 10 µM (`PMID:25019388`; `Cmax,u` ≤0.015× of 10 µM); `JAK2` / `FLT3` `Ki > 4,000 nM` (`PMID:25827523`); `hERG/KCNH2` (`CHEMBL240`) `>30 µM`. Cell `CC50`: `PBMC` / `Vero` `>100 µM`, `Huh-7` 95.8 µM, `CCRF-CEM` 48.9 µM, `A549` 20.0 µM (`PMID:31493987`), `MDCK` 12 µM to `>100 µM`.

---

## 4. ClinicalTrials.gov Audit & Aging / Safety Findings

All **19** registered trials (`pimodivir OR JNJ-63623872 OR VX-787`) target **Influenza A or healthy-volunteer PK/DDI/safety** — **0 trials** target aging, longevity, inflammaging, neurodegenerative disease, or NLRP3-driven disorders. Five trials enrolled older adults (`OLDER_ADULT`, up to 79–85 y):

| NCT ID | Phase / n | Population & Status | Key PK / Safety / Aging-Relevant Output |
| :--- | :--- | :--- | :--- |
| `NCT02860806` | Ph1 / 66 | Healthy 18–60 y; COMPLETED | IV infusion + 600 mg PO absolute bioavailability (results unposted). |
| `NCT02448004` | Ph1 / 6 | Healthy male; COMPLETED | `14C` ADME mass balance, 600 mg PO (results unposted). |
| `NCT02658825` | Ph1 / 66 | Healthy 18–50 y; COMPLETED | Thorough QT/QTc at 2,400 mg & 3,000 mg vs. moxifloxacin; no cardiac signal reported (`PMID:29162476`). |
| `NCT03816631` | Ph1 / 42 | Hepatic impairment 18–79 y; COMPLETED | Single 600 mg PO (results unposted); relevant given ~95% fecal/hepatic clearance. |
| `NCT03947814` | Ph1 / 29 | Renal impairment 18–79 y; TERMINATED | Stopped for strategic business decision ending program. |
| `NCT02342249` | Ph2b / 292 | Uncomplicated flu (TOPAZ); COMPLETED | Viral load AUC improved vs. placebo; mild/moderate diarrhea main AE (`PMID:30428049`, `PMID:37226302`). |
| `NCT02532283` | Ph2b / 102 | Hospitalized 18–85 y (OPAL); COMPLETED* | No PK difference in 65–85 y vs. 18–64 y. Diarrhea 20.3% vs. 11.4% (elderly 24% vs. 7.1%); 1 grade 3 hypersensitivity SAE; 1 cardiac arrest death (doubtfully related) (`PMID:32604406`). |
| `NCT03376321` | Ph3 / 334 | Hospitalized 13–85 y (FLZ3001); TERMINATED* | Stopped 28 Aug 2020 for **interim futility** (Day 6 HRS OR 0.943, P=0.397). Diarrhea 9.8% vs. 9.2%; **hypertension 6.7% (11/163) vs. 1.8% (3/163)**; **4 deaths (2.5%) vs. 0** — all adjudicated unrelated/doubtfully related (cardiac failure D5, cardiac arrest D2, septic shock D3, dyspnea 24 d post-dose) (`PMID:39172627`). |
| `NCT03381196` | Ph3 / 553 | High-risk outpt 13–85 y (FLZ3002); TERMINATED* | Stopped after FLZ3001 futility ("no safety concern"). TTR 92.6 vs. 105.1 h (P=0.0216). Diarrhea **19.8% (54/273) vs. 6.6% (18/271)**; deaths 0/273 vs. 1/271 (pneumococcal pneumonia) (`PMID:39172627`). |

*\*Results posted on ClinicalTrials.gov v2. Other completed Ph1/2 studies: `NCT01561807` (`PMID:29244026`), `NCT02262715` (`PMID:30098042`), `NCT02418559`, `NCT02595268`, `NCT02652650`, `NCT02659735`, `NCT02888327`, `NCT03023852`, `NCT03768609`; expanded access `NCT03834376`.*

**Safety summary for chronic use:** No black-box warning, hERG liability (`>30 µM`), or discontinuation-driving toxicity was identified; `PMID:41685158` additionally notes diarrhea and neutropenia in Phase 2 literature (no lab imbalance in OPAL/FLZ3001–3002). However, **chronic exposure >10 days is untested in humans**, and GI intolerance (10%–27% diarrhea) plus the modest FLZ3001 hypertension imbalance warrant monitoring if ever re-entered.

---

## 5. Verdict Rationale: `PK_LOW_EXPOSURE`

- **Why not `PK_REACHABLE_CHRONIC`:** Requires sustained `Cmin,u / IC50 ≥ 1`. Even at an aggressive `100 nM` target potency, `Cmin,u` is only **8.6–15.1 nM** (`0.086×–0.15×`), and at realistic `1–10 µM` repurposing potencies, `Cmax,u / IC50` is **0.004×–0.15×**.
- **Why not `PK_PULSE_ONLY`:** Only OPAL hospitalized+oseltamivir peak (`140.6–148.6 nM`, skewed by high CV and +31% oseltamivir boost) transiently exceeds `100 nM` (`1.41–1.49×`); healthy/outpatient reference `Cmax,u` (`30.9–39.8 nM`) and FLZ3001 Day 5 (`76.3 nM`) remain **`<1×` even at 100 nM**, and any tighter actual PPB (`99.5%–99.9%`) pushes `Cmax,u` to `4–70 nM`.
- **Why not `PK_SAFETY_BLOCK`:** Phase 3 was halted for **efficacy futility**, not toxicity; no severe acute organ-toxicity or cardiotoxicity block is established.
- **Translational recommendation:** Do **not** advance pimodivir as-is for chronic/CNS NLRP3 repurposing without (1) biochemical confirmation of sub-50 nM human NLRP3 `IC50` (`CHEMBL1741208`), (2) experimental measurement of exact human `fu` and brain `Kp,uu`, and (3) medicinal chemistry optimization (e.g., replacing the 7-azaindole to eliminate AOX liability per `PMID:31647875`/`PMID:41531980` and modifying the carboxylic acid/efflux motif to raise `Cmax,u` and CNS penetration).