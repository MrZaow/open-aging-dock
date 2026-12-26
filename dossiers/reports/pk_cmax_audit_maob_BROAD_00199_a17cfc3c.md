<!-- task_key=pk_cmax_audit:maob_BROAD_00199 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-pro) -->

# Clinical PK & Free-Concentration Audit: Acumapimod (`BCT197`, `maob_BROAD_00199`)

**Verdict: `PK_PULSE_ONLY`** | **Compound:** Acumapimod (`BCT197` / `BCT-197`, `CID:11338127`, `CHEMBL5314397`, `DB15448`, CAS `836683-15-9`, UNII `2F16KW647L`) | **Target:** Human MAO-B (`CHEMBL2039`, `P27338`) | **Known Primary Target:** p38α MAPK (`MAPK14`, `CHEMBL260`, `Q16539`)

## 1. Executive Summary

Acumapimod is an investigational oral 5-aminopyrazole **p38α MAPK inhibitor** (Novartis `CBCT197` → Mereo `MBCT197`) developed for short-term intermittent treatment of acute COPD exacerbations (AECOPD). Although the task header lists `Phase 1`, ChEMBL (`max_phase = 2.0`) and ClinicalTrials.gov confirm **Phase 2** completion (`NCT01332097`, `NCT02700919`) and one terminated Phase 2 cardiac-surgery AKI trial (`NCT01336959`). **No FDA/EMA label exists** (OpenFDA: 404/0 labels; DailyMed: 0 SPLs).

For MAO-B repurposing (`consensus_kcal = -11.589 kcal/mol`, `STABLE_BINDER`), **chronic dosing is blocked**: continuous `10 mg q.d.` caused **dose-limiting acneiform skin rashes** in healthy volunteers (`PMID:26904383`), and `75 mg` acute dosing sits *"at the maximum limit of safety exposure margins"* (`PMID:33107218`). By contrast, **intermittent 5-day pulse dosing (`75 mg` D1 → `40 mg` D3/D5, `NCT02700919`)** was acutely tolerated and achieved observed geometric mean peak **`Cmax,total = 504.53 ng/mL` (`1,309.0 nM`)**, giving **`Cmax,u = 196.4 nM`** (`fup = 0.15`) — **`1.96×`** at `100 nM`, **`0.196×`** at `1 µM`, and **`0.020×`** at `10 µM`. Critically, **no human CSF/brain PK data exist**, and **`TPSA = 114 Å²` plus active P-gp efflux** predict restricted CNS penetration (`Kp,uu,brain << 1`).

## 2. Identity, Properties & Target Data

- **Structure / MW:** `C22H19N5O2`, `MW = 385.43 g/mol` (PubChem `385.4`), InChIKey `VGUSQKZDZHAAEE-UHFFFAOYSA-N`.
- **Physicochemistry:** `XLogP3 = 3.4` (`ALogP = 2.76`), `TPSA = 114 Å²` (ChEMBL `113.80 Å²`), `HBD = 2`, `HBA = 5` (ChEMBL `6`), `RotB = 5`, `QED = 0.66`, pH-independent aqueous solubility `~0.2 mg/mL` (`PMID:26904383`).
- **MAO-B experimental activity:** **None** (`0` records in ChEMBL, BindingDB, EuropePMC).
- **On-target p38α potency (`PMID:26904383`):** `IC50 = 12 nM` (ELISA), `37 nM` (radiometric); ex vivo LPS-TNFα free `IC50 = 17 nM` (total `44.3 ng/mL`, `115 nM`); human whole-blood LPS-TNFα free `IC50 = 24 nM` (total `51 nM`).

## 3. Clinical PK Parameter Table

| Parameter | Verified Value / Range | Population / Notes | Source |
| :--- | :--- | :--- | :--- |
| Oral Regimens | **Intermittent:** `75/40/40 mg` or `40/20/20 mg` D1/3/5 (`NCT02700919`); `20`/`75 mg` SD or D1+D6 (`NCT01332097`); `10`/`50 mg` SD pre-CPB (`NCT01336959`); `14 mg` SD DDI. **Chronic:** `10 mg q.d.` (DLT: acneiform rash) | Solution `0.1–3 mg`; tablets/capsules `5–75 mg` | `PMID:26904383`, `PMID:33107218`, NCT records |
| Bioavailability (`%F`) | **Unknown (no human IV data).** Mass balance (`CBCT197A2205`): `33.9%` fecal recovery → modeled `fa` bounded `~66.1–100%` (Model 2 unabsorbed vs Model 1 biliary/EHC). Low `CL/F` & minimal itraconazole DDI imply low hepatic first-pass | Human ADME + Simcyp v16.1 PBPK | `PMID:33107218` (`PMC7825188`) |
| Food Effect | **Not reported** (no dedicated fed/fasted study). Ph1 (`10 h` pre / `4 h` post) & PBPK were **fasted**; `NCT02700919` dosed "with fluids" | Healthy volunteers / AECOPD | `PMID:26904383`, `PMID:33107218` |
| Absorption / `Tmax` | Mixed-order (tablet): `~65.6%` 1st-order (`Kt = 1.12 h⁻¹`, `Tlag = 0.232 h`) + `34.4%` 0-order (`Rate = 2,300 µg/h`). Observed peak **`4–8 h`** (plateau `>12 h`); secondary peak `18–24 h` / `24–48 h` (putative EHC/distal P-gp re-uptake) | Fasted Ph1 & hospitalized AECOPD | `PMID:26904383`, `PMID:33107218`, `NCT02700919` |
| Protein Binding (`fup`) | **`fup = 0.15` (`85%` bound)** *(caveat: whole-blood TNFα assay cited free `24 nM`/total `51 nM`, ratio `0.47`; primary math uses `fup = 0.15`)* | Human plasma | `PMID:26904383` (`PMC4759708`) |
| `CL/F` | **`1.76 L/h`** (PopPK, RSE `10%`, BSV `25.5%` CV; linear `0.1–75 mg`); NCA `2.24–2.35 L/h` (`14 mg` SD); PBPK `1.98–2.17 L/h` (`75 mg` SD) | Healthy volunteers / men | `PMID:26904383`, `PMID:33107218` |
| `Vss/F` | **`97.4 L`** high dose (`V1/F = 71.9 L`, `V2/F = 25.5 L`) to **`132 L`** at dose → 0; capacity-limited binding (`Bmax = 500 µg`, `Kd = 367 µg`) | PopPK; pigmented rat skin/eye melanin retention | `PMID:26904383` |
| Effective `t1/2` | **Not tabulated in main text.** Implied PopPK `t1/2 = 38.4–52.0 h` (`ln2 × Vss/CL`); empirical `NCT02700919` decay `~37.5–59.0 h` (D1 `>12 h`→D3 pre; D3 `>12 h`→D5 pre) | Derived (supp Tables S1–S12 unavailable via OA API) | Derived from `PMID:26904383`, `NCT02700919` |
| `AUC0–∞` | `5,954 ng·h/mL` (`15.4 µM·h`, CV `16.5%`, `MBCT102`); `6,254 ng·h/mL` (`16.2 µM·h`, CV `12.9%`, `MBCT103`) at `14 mg` SD. PBPK `75 mg` SD: `34,639–37,821 ng·h/mL` (`89.9–98.1 µM·h`) | Healthy men, fasted (n=14/study) | `PMID:33107218` |
| Metabolism | **CYP3A4** (`97.8%` of CYP turnover; `fmCYP3A4 = 26%` [Model 1] to `50%` [Model 2]), **CES1 hydrolysis**, renal & biliary/EHC clearance. **UGT:** not reported | In vitro phenotyping + `CBCT197A2205` | `PMID:33107218` |
| Transporters & DDIs | **P-gp substrate** (Caco-2 efflux unsaturable to `0.1 mg/mL`). Azithromycin (`MBCT102`): `Cmax` GMR `1.06` (`0.99–1.15`), `AUC0–∞` `1.04` (`0.99–1.10`). Itraconazole (`MBCT103`): `Cmax` `0.99` (`0.91–1.08`), `AUC0–∞` `1.10` (`1.01–1.20`). Verapamil (PBPK): `AUC` `1.13–1.27` | Healthy men (`NCT02926326`, `NCT03498170`, n=14 each) | `PMID:33107218`, `PMID:26904383` |
| BBB / Distribution | **No human CSF/`Kp,uu,brain` data.** Unfavorable CNS profile (`TPSA = 114 Å²`, `HBD = 2`, **P-gp substrate** → active efflux). Rat: prolonged skin/eye (melanin) retention; review notes rapid lung uptake | Preclinical / physicochemical / review | `PMID:33107218`, `PMID:26904383`, `PMC13547922` |

## 4. Free-Concentration Math & Target-Engagement Ratios

Formula: `C[nM] = (C[ng/mL] / 385.43) × 1000`; **`Cmax,u = Cmax,total × 0.15`** (`fup = 0.15`).

| Regimen & Source | `Cmax,total` (`ng/mL`) | `Cmax,total` (`nM` / `µM`) | `Cmax,u` (`nM` / `µM`) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `10 mg` SD pre-CPB (`NCT01336959` A, mean, n=8) | `64.5` | `167.3 nM` (`0.167 µM`) | `25.10 nM` (`0.0251 µM`) | `0.251×` | `0.025×` | `0.0025×` |
| `14 mg` SD fasted (`MBCT103`, GM, n=14) | `111.0` | `288.0 nM` (`0.288 µM`) | `43.20 nM` (`0.0432 µM`) | `0.432×` | `0.043×` | `0.0043×` |
| `14 mg` SD fasted (`MBCT102`, GM, n=14) | `116.0` | `301.0 nM` (`0.301 µM`) | `45.14 nM` (`0.0451 µM`) | `0.451×` | `0.045×` | `0.0045×` |
| `14 mg` SD + itraconazole (`MBCT103`, GM, n=14) | `110.0` | `285.4 nM` (`0.285 µM`) | `42.81 nM` (`0.0428 µM`) | `0.428×` | `0.043×` | `0.0043×` |
| `50 mg` SD pre-CPB (`NCT01336959` B, mean, n=42) | `206.0` | `534.5 nM` (`0.534 µM`) | `80.17 nM` (`0.0802 µM`) | `0.802×` | `0.080×` | `0.0080×` |
| `40/20/20 mg` D1/3/5 (`NCT02700919`, D3 `4–8 h`) | `299.79` | `777.8 nM` (`0.778 µM`) | `116.67 nM` (`0.1167 µM`) | `1.167×` | `0.117×` | `0.0117×` |
| `75/40/40 mg` D1/3/5 (`NCT02700919`, D5 pre-dose) | `272.43` | `706.8 nM` (`0.707 µM`) | `106.02 nM` (`0.1060 µM`) | `1.060×` | `0.106×` | `0.0106×` |
| **`75/40/40 mg` D1/3/5 (`NCT02700919`, D5 `4–8 h` PEAK)** | **`504.53`** | **`1,309.0 nM` (`1.309 µM`)** | **`196.35 nM` (`0.1964 µM`)** | **`1.964×`** | **`0.196×`** | **`0.0196×`** |
| `75 mg` SD PBPK Model 2 (`PMID:33107218`, sim GM) | `539.2` | `1,399.0 nM` (`1.399 µM`) | `209.84 nM` (`0.2098 µM`) | `2.098×` | `0.210×` | `0.0210×` |
| `75 mg` SD PBPK Model 1 (`PMID:33107218`, sim GM) | `810.9` | `2,103.9 nM` (`2.104 µM`) | `315.58 nM` (`0.3156 µM`) | `3.156×` | `0.316×` | `0.0316×` |
| *`5.36 mg q.d.` continuous (`Cavg,ss`, `CL/F=1.76`)* | *`126.9`* | *`329.2 nM` (`0.329 µM`)* | *`49.38 nM` (`0.0494 µM`)* | *`0.494×`* | *`0.049×`* | *`0.0049×`* |
| *`10 mg q.d.` continuous (DLT rash, `Cavg,ss`)* | *`236.7`* | *`614.2 nM` (`0.614 µM`)* | *`92.13 nM` (`0.0921 µM`)* | *`0.921×`* | *`0.092×`* | *`0.0092×`* |

- **On-target p38α liability:** Peak `Cmax,u = 196.4 nM` exceeds p38α `IC50` (`12–37 nM`) by **`5.3–16.4×`** and LPS-TNFα free `IC50` (`17–24 nM`) by **`8.2–11.5×`**. Continuous dosing drives chronic p38α blockade plus feedback tolerance (`t1/2,ktol = 10.5 d`, `PMID:26904383`).
- **Protein-binding & CNS sensitivity:** If the whole-blood free ratio (`0.47`) applied, peak `Cmax,u` would be `615 nM` (still `<1 µM`). For CNS MAO-B, `TPSA = 114 Å²` and P-gp efflux suggest `Kp,uu,brain << 1` (likely `<20–60 nM` free brain concentration at the `75/40/40 mg` peak).

## 5. ClinicalTrials.gov Safety & Aging Relevance

**Zero** trials assess longevity, aging, AD, or PD. All 5 trials target acute/age-associated inflammation or PK DDIs:

| NCT ID | Phase / Status (n) | Condition (Age) | Regimen | Key Efficacy & Safety Data |
| :--- | :--- | :--- | :--- | :--- |
| `NCT01332097` (`PMID:31682162`) | Ph2 Completed (`183`) | AECOPD (`62.0±7.9 y`) | `20`/`75 mg` D1 or D1+D6 vs pred/PBO | Day 10 FEV1 missed (`p=0.082`); `75 mg` repeat Day 8 `p=0.022`. Deaths `4/108` pooled BCT197 vs `0/45` PBO (`2/30` pred); SAEs `10/108` (`9.3%`) vs `4/45` (`8.9%`) |
| `NCT01336959` | Ph2 **Terminated** (`91`) | Cardiac surgery AKI (`34/91 ≥65 y`) | `10`/`50 mg` SD 2 h pre-CPB | 48 h renal change `77%` vs `85.8%` PBO. SAEs `13/42` (`31.0%`) vs `7/41` (`17.1%`) PBO; `whyStopped` unposted |
| `NCT02700919` (`MBCT206`) | Ph2 Completed (`282`; `279` safety) | Hosp. AECOPD (`63.8±8.1 y`) | `75/40/40` or `40/20/20 mg` D1/3/5 | Day 7 FEV1 `+0.084`/`+0.115` vs `+0.057 L` PBO. Deaths `2/92`, `3/96` vs `2/91`. **DILI SAE in PBO (`1/91`), `0/188` BCT197.** ALT↑ `3/92`, `3/96` vs `2/91`; AST↑ `1/92`, `4/96` vs `1/91`; tremor `3/92`, `2/96` vs `0/91`; acneiform dermatitis `1/92` |
| `NCT02926326` (`MBCT102`) | Ph1 Completed (`16`) | DDI, healthy men (`37.3 y`) | `14 mg` SD ± azithromycin | No DDI; `1` mild/mod acneiform rash (drug alone); `0` SAEs |
| `NCT03498170` (`MBCT103`) | Ph1 Completed (`16`) | DDI, healthy men (`40.6 y`) | `14 mg` SD ± itraconazole | No DDI (`AUC +10.2%`); `0` related TEAEs, SAEs, LFT, or CNS AEs |

A 10-RCT COPD meta-analysis (`n=1,751`, mean age `64.4 y`, `PMID:36249771`) showed no pooled p38 MAPKI efficacy/safety difference vs placebo. Preclinically, BCT197 improved survival in murine H1N1 influenza (`PMID:29458547`).

## 6. Final Verdict

**Verdict: `PK_PULSE_ONLY`.** Chronic dosing is precluded by dose-limiting acneiform rash at `10 mg q.d.` (`Cavg,u,ss ≈ 92 nM`), potent continuous p38α suppression (`IC50 = 12–37 nM`), and tolerance (`t1/2,ktol = 10.5 d`). However, short-term intermittent dosing (`75/40/40 mg` D1/3/5) was acutely tolerable across `465` randomized Phase 2 AECOPD patients (`296` drug-exposed; `0` drug-arm DILI in `NCT02700919`) and reaches **`Cmax,u = 196.4 nM` observed (`210–316 nM` PBPK `75 mg` SD)** — `2.0–3.2×` a `100 nM` target. **Downgrade triggers:** `PK_LOW_EXPOSURE` if experimental MAO-B `IC50 ≥ 1 µM` (`≤0.20×` observed) or for CNS MAO-B given `TPSA = 114 Å²` + P-gp efflux; experimental human MAO-B (`P27338`) `IC50` and brain `Kp,uu` are required next.

**References:** `PMID:33107218` (`PMC7825188`, `DOI:10.1002/psp4.12565`); `PMID:26904383` (`PMC4759708`, `DOI:10.1002/psp4.12037`); `PMID:31682162` (`DOI:10.1080/15412555.2019.1682535`); `PMID:36249771` (`PMC9554617`, `DOI:10.3389/fphar.2022.950035`); `PMID:25599809` (`DOI:10.1517/13543784.2015.1006358`); `PMID:29458547` (`DOI:10.1099/jmm.0.000684`).