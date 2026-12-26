<!-- task_key=pk_cmax_audit:ephx2_CHEMBL5314488 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK / Cmax Audit: Tamuzimod (`CHEMBL5314488`) for sEH / EPHX2

**Candidate ID:** `ephx2_CHEMBL5314488` | **Intended Target:** S1PR1 (`UniProt: P21453`) | **Candidate Target:** Soluble epoxide hydrolase, sEH / EPHX2 (`UniProt: P34913`, `CHEMBL2409`) | **Docking:** `-11.758 kcal/mol` (`STABLE_BINDER`) | **Verdict:** **`PK_SAFETY_BLOCK`** *(concurrent sub-100 nM unbound exposure and CNS exclusion)*

---

## 1. Executive Summary & Regulatory Status

Tamuzimod (aliases: `VTX002`, `VTX-002`, `OPL-002`; `CAS: 2097854-81-2` [secondary catalog corroboration; PubChem REST returned HTTP 429]; `InChIKey: HNRWGYDMTRPLCQ-SNVBAGLBSA-N`; `C21H13Cl3F3N5O3`, **MW 546.72 g/mol**) is an **investigational, unapproved** (OpenFDA Drugs@FDA: 0 labels / HTTP 404) oral selective sphingosine 1-phosphate receptor 1 (S1PR1) modulator developed by Oppilan Pharma Ltd / Ventyx Biosciences for moderately-to-severely active ulcerative colitis (UC). Its Phase 2 UC trial (`NCT05156125`) met Week 13 clinical remission endpoints (`PMID: 39793589`), after which the sponsor closed the open-label extension (OLE) for non-safety reasons and sought external partnering (`SEC 10-K`, `0000950170-25-029245`, 2025-02-27; definitive Eli Lilly acquisition agreement announced Jan 2026).

**Core Finding — Dual Translational Block:**
1. **Inverted Therapeutic Window & Severe On-Target Immunosuppression (`PK_SAFETY_BLOCK`):** Tamuzimod's intended target potency (`S1P1R EC50 = 13 nM`, `S1P5R EC50 = 100 nM`; Ventyx `Form S-1`, Fig. 11) drives dose-dependent **~65% steady-state absolute lymphocyte count (ALC) depletion** at 45 mg QD in healthy volunteers (Fig. 13) and **28.9% clinical lymphopenia TEAEs (55/190)** plus cardiovascular/thromboembolic SAEs (MI, unstable angina, ischaemic stroke) in the 60 mg QD UC OLE (`NCT05156125`). Chronic dosing in healthy aging populations—or dose escalation to hit an unvalidated EPHX2 off-target (`0` ChEMBL bioactivities)—is strictly contraindicated.
2. **Sub-100 nM Unbound Exposure & CNS Exclusion:** Digitizing the primary human Phase 1 MAD steady-state curve (`45 mg QD`, `Form S-1`, Fig. 12) yields `Cmax,total = 1,413 ng/mL` (**2,585 nM**). Anchored by FDA-labeled lipophilic S1P1R comparators (`fu = 0.002–0.021`), `Cmax,u` spans **5.2–54.3 nM** (60 mg QD linear projection: **5.8–60.6 nM**), failing to reach even **100 nM** (`0.05–0.61×`) and remaining 16–1,700× below `1–10 µM`. Preclinical mouse data (`WO2017083756A1`, Ex. 19) confirm peripheral restriction (`Kp,brain < 0.095`).

---

## 2. Physicochemical & Target Selectivity Context

| Property / Metric | Tamuzimod (`CHEMBL5314488`) | Ozanimod (`CHEMBL3707247`, Zeposia) | Etrasimod (`CHEMBL3358920`, Velsipity) | GSK2256294 (`CHEMBL3818875`, sEH Ref.) |
| :--- | :---: | :---: | :---: | :---: |
| **Regulatory Status** | Phase 2 (Unapproved) | Approved (Phase 4, UC/MS) | Approved (Phase 4, UC) | Phase 2 (COPD/SAH/DM) |
| **MW (g/mol)** | **546.72** | 404.47 | 457.49 | 447.47 |
| **ALogP / PSA (Å²)** | **5.69 / 94.55** | 3.63 / 104.20 | 6.93 / 62.32 | 3.40 / 115.62 |
| **HBD / HBA / RotB** | 1 / 7 / 4 | 2 / 7 / — | 2 / 2 / — | 3 / 7 / — |
| **Ro5 Violations / QED** | **2** (MW>500, ALogP>5) / **0.35** | — | — | — |
| **Human PPB / `fu`** | **ND** *(analog est. 97.9–99.8%; `fu` 0.002–0.021)* | **98.2%** (`fu=0.018`); CC112273 **99.8%** (`0.002`); CC1084037 **99.3%** (`0.007`) | **97.9%** (`fu=0.021`) | — |
| **CL/F & Vz/F** | **~1.7–2.6 L/h; ~50–74 L** *(derived)* | 192 L/h; 5,590 L | 1 L/h; 66 L | — |
| **Primary Potency** | S1P1R `EC50 = 13 nM`; S1P5R `100 nM`; S1P2/3/4 `>10,000 nM` | S1P1R `EC50 = 0.16 nM`; S1P5R `55.2 nM` | S1P1/4/5 modulator | sEH `IC50 = 0.027 nM` (biochem), `0.66 nM` (HEK293), `6.83 nM` (whole blood) |
| **EPHX2 Bioactivity** | **None (0 ChEMBL records)** | None expected | None expected | Validated picomolar inhibitor |

*Sources: ChEMBL API (`CHEMBL5314488`, `CHEMBL3707247`, `CHEMBL3358920`, `CHEMBL3818875`, docs `CHEMBL4043306`, `CHEMBL4425089`, `CHEMBL4610064`), OpenFDA drug labels (ozanimod, etrasimod), and Ventyx Biosciences Form S-1 (`0001564590-21-049504`, 2021-09-29, Fig. 11).*

*Structural Red Flag for EPHX2:* Clinical sEH inhibitors (GSK2256294, EC5026) rely on a central urea/amide pharmacophore to form bidentate H-bonds with catalytic `Tyr383`/`Tyr466` and `Asp335` in the narrow L-shaped hydrolase tunnel of `EPHX2`. Tamuzimod's bulky lipophilic `8-chloro-6-(trifluoromethyl)imidazo[1,2-a]pyridine`–`1,2,4-oxadiazole`–`2,5-dichlorophenoxy`–`(R)-piperidin-2-one` scaffold lacks a classical urea mimic (`HBD = 1`, `ALogP = 5.69`), elevating false-positive hydrophobic docking risk despite the `-11.758 kcal/mol` score. Moreover, S1P5R is **not** completely spared (`EC50 = 100 nM`, ~7.7× selectivity vs S1P1R), contradicting secondary reviews claiming pure S1P1 exclusivity.

---

## 3. Human Pharmacokinetic Parameter Table

| PK Parameter | Value / Finding | Source & Evidence Quality |
| :--- | :--- | :--- |
| **Clinical Oral Dose** | Phase 1 MAD: **2, 10, 20, 35, 45 mg QD** (up to 28 d, n=88 healthy). Phase 2 UC: **30 mg or 60 mg oral tablet QD** (7-d titration, 13-wk induction + LTE/OLE). | Ventyx S-1 (`0001564590-21-049504`); `NCT05156125`; `PMID: 39793589` |
| **Oral Bioavailability (`%F`)** | **Absolute `%F` NOT publicly disclosed** (no IV arm/mass-balance study). Relative BA (`NCT04451811`, n=12): 5 mg & 20 mg **tablets** showed lower `Cmax`/`AUCinf` vs 20 mg **SDD suspension** (exact ratio undisclosed). | `NCT04451811`; PMC/congress summaries |
| **Food Effect** | **No clinically significant effect** on `Cmax` or `AUC` (GMR difference `<2.4%` fed vs fasted; non-significant ~2 h delay in `Tmax`). | Clinical PK summary (`PMC`/`CT.gov` search); `PMID: 39252206` review context |
| **`Tmax`** | **1.8–3.67 h** (literature review) / **2.0–4.0 h** (digitized MAD curves, Fig. 12). | PMC review; S-1 Fig. 12 |
| **Terminal `t1/2` & Accumulation** | **~20 h** (reported range **16–23 h**); steady state in **4–7 d** at target dose (S-1; early summaries up to 11–14 d); predicted `Rac,QD = 1.55–1.94×` (`>2×` in early summary). **No long-acting active metabolites**; ALC recovery begins within 72 h. | Ventyx S-1 (2021-09-29); PMC review |
| **`Cmax,ss` & `AUC0–24,ss` (45 mg QD, SDD, observed*)** | **`Cmax,total` = 1,413 ng/mL (2,584.5 nM / 2.58 µM)**; `C24h` = 915 ng/mL (1,673.6 nM); `AUC0–24,ss` = **26,181 ng·h/mL** (`Cavg` = 1,995.3 nM; `Cmax/C24` = 1.54). | Digitized raster (`381×246 px`, ±5% uncertainty), Ventyx S-1 Fig. 12 |
| **Linear Proj. to 30 mg / 60 mg QD (SDD-eq)** | **30 mg:** `Cmax` ≈ **789 ng/mL (1,442.6 nM)**, `AUC` ≈ **13,777 ng·h/mL**. **60 mg:** `Cmax` ≈ **1,577 ng/mL (2,885.2 nM)**, `AUC` ≈ **27,555 ng·h/mL**. *(Upper bound for tablet formulation since tablet < SDD.)* | Linear extrapolation from 10–45 mg mean `Cmax/Dose = 26.29 (ng/mL)/mg`, `AUC/Dose = 459.2 (ng·h/mL)/mg` |
| **Derived `CL/F` & `Vz/F`** | `CL/F` = **1.72–2.57 L/h** (mean 2.23 L/h, 10–45 mg); `Vz/F` = `CL/F·t1/2/ln2` = **50–74 L** (63.5 L at 2.2 L/h, 20 h). Closely mirrors **etrasimod** (`1 L/h`, `66 L`, PPB 97.9%). | Derived from digitized S-1 Fig. 12 + reported `t1/2 = 20 h` |
| **Plasma Protein Binding (`fu`)** | **NOT publicly disclosed.** High binding inferred from `ALogP = 5.69`, `MW = 546.72`, low `Vz/F` (~63 L), and S1P1R FDA analogs: sensitivity **`fu = 0.001–0.021`** (PPB 97.9–99.9%). | OpenFDA ozanimod/etrasimod anchors + physicochemical inference |
| **Metabolism (CYP / UGT) & Excretion** | **Human CYP/UGT phenotyping percentages NOT disclosed.** Negligible renal clearance; hepatic elimination without long-lived active metabolites (contrast: ozanimod `CC112273` `t1/2 ~11 d`; etrasimod `CYP2C8/2C9/3A4` + `UGTs`). | Ventyx S-1/10-K; OpenFDA labels; PMC reviews |
| **BBB / CNS & Ocular Distribution** | **Peripherally restricted.** Mouse 10 mg/kg PO (`WO2017083756A1`, Ex. 19; incl. Compound 18 = `(R)`-tamuzimod): 4 h plasma **>2,100 ng/mL (>3,841 nM)** vs brain **<200 ng/g (<366 nM)** → total **`Kp,brain < 0.095`** (`1 h plasma >2,600 ng/mL`; lymphocytes `<45%` of control). Low ocular distribution (qualitative). | `WO2017083756A1` Ex. 19; Ventyx S-1/10-K |

*\*Digitized steady-state MAD profile (`Form S-1`, Fig. 12, `OPL-002`): **2 mg:** `Cmax` 51 ng/mL (94 nM), `AUC` 827 ng·h/mL, `CL/F` 2.42 L/h | **10 mg:** 235 ng/mL (431 nM), 3,886 ng·h/mL, 2.57 L/h | **20 mg:** 467 ng/mL (854 nM), 8,229 ng·h/mL, 2.43 L/h | **35 mg:** 940 ng/mL (1,719 nM), 15,928 ng·h/mL, 2.20 L/h | **45 mg:** 1,413 ng/mL (2,585 nM), 26,181 ng·h/mL, 1.72 L/h. Corresponding Fig. 13 ALC reductions: ~`-17%` (2 mg), `-45%` (10 mg), `-58%` (20 mg), `-62%` (35 mg), `-65%` (45 mg).*

---

## 4. Free-Concentration Math (`Cmax,u = Cmax,total × fu`) & Target Engagement

Using **MW = 546.72 g/mol**: `Cmax,total (nM) = Cmax (ng/mL) / 546.72 × 1,000`.
- **45 mg QD MAD (observed SDD):** `1,413 / 546.72 × 1,000 = 2,584.5 nM` (`2.58 µM`)
- **60 mg QD Phase 2 (linear SDD-equiv upper bound):** `1,577.4 / 546.72 × 1,000 = 2,885.2 nM` (`2.89 µM`)

Because `fu` is undisclosed, ratios are evaluated across the FDA-anchored S1P1R sensitivity range (`0.001–0.021`). Notably, PK/PD triangulation supports `fu ≈ 0.005–0.021`: half-maximal ALC drop (~33%) occurs near ~5 mg QD (`Cavg,total ≈ 183 nM`), yielding `Cavg,u ≈ 0.9–3.8 nM` vs `S1P1R EC50 = 13 nM`.

| Regimen & `Cmax,total` | `fu` (PPB %) | **`Cmax,u = Cmax,total × fu`** | Ratio vs **100 nM** | Ratio vs **1 µM** | Ratio vs **10 µM** | S1P1R (`13 nM`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **45 mg QD obs.** (`2,584.5 nM`) | `0.001` (99.9%) | `2,584.5 × 0.001` = **2.58 nM** | 0.026× | 0.0026× | 0.00026× | 0.20× |
| **45 mg QD obs.** (`2,584.5 nM`) | `0.002` (99.8%)* | `2,584.5 × 0.002` = **5.17 nM** | 0.052× | 0.0052× | 0.00052× | 0.40× |
| **45 mg QD obs.** (`2,584.5 nM`) | `0.005` (99.5%) | `2,584.5 × 0.005` = **12.92 nM** | 0.129× | 0.0129× | 0.00129× | 0.99× |
| **45 mg QD obs.** (`2,584.5 nM`) | `0.010` (99.0%) | `2,584.5 × 0.010` = **25.84 nM** | 0.258× | 0.0258× | 0.00258× | 1.99× |
| **45 mg QD obs.** (`2,584.5 nM`) | `0.018` (98.2%)† | `2,584.5 × 0.018` = **46.51 nM** | 0.465× | 0.0465× | 0.00465× | 3.58× |
| **45 mg QD obs.** (`2,584.5 nM`) | `0.021` (97.9%)‡ | `2,584.5 × 0.021` = **54.27 nM** | 0.543× | 0.0543× | 0.00543× | 4.17× |
| **60 mg QD proj.** (`2,885.2 nM`) | `0.002` (99.8%)* | `2,885.2 × 0.002` = **5.77 nM** | 0.058× | 0.0058× | 0.00058× | 0.44× |
| **60 mg QD proj.** (`2,885.2 nM`) | `0.005` (99.5%) | `2,885.2 × 0.005` = **14.42 nM** | 0.144× | 0.0144× | 0.00144× | 1.11× |
| **60 mg QD proj.** (`2,885.2 nM`) | `0.010` (99.0%) | `2,885.2 × 0.010` = **28.85 nM** | 0.288× | 0.0288× | 0.00288× | 2.22× |
| **60 mg QD proj.** (`2,885.2 nM`) | `0.018` (98.2%)† | `2,885.2 × 0.018` = **51.93 nM** | 0.519× | 0.0519× | 0.00519× | 3.99× |
| **60 mg QD proj.** (`2,885.2 nM`) | `0.021` (97.9%)‡ | `2,885.2 × 0.021` = **60.58 nM** | 0.606× | 0.0606× | 0.00606× | 4.66× |

*FDA analog anchors: \*CC112273 (`99.8%`), †ozanimod (`98.2%`), ‡etrasimod (`97.9%`). If the Phase 2 tablet has `Frel = 0.5×` vs SDD, `60 mg QD` `Cmax,u` drops to `14.4 nM` at `fu = 0.01`.*

**Interpretation:** Even at peak (`Cmax,u`) and the least-bound analog (`fu = 0.021`), tamuzimod **does not reach 100 nM** (`0.54–0.61×`) and misses `1 µM` by >16× and `10 µM` by >160×. Achieving `100 nM` unbound at 45 mg QD would require `fu ≥ 0.039` (≤96.1% PPB), unlikely for `ALogP = 5.69`. Simultaneously, `Cmax,u` covers **S1P1R (`13 nM`) by 1–4.7×** (`S1P5R 100 nM` by `0.13–0.61×`), producing profound immunomodulation long before putative EPHX2 engagement. Note: CNS-focused EPHX2 indications (e.g., Alzheimer's/Parkinson's) face an additional ~10× penalty from `Kp,brain < 0.095`.

---

## 5. ClinicalTrials.gov Audit & Aging / Inflammation Landscape

| NCT ID | Status / Phase | Sponsor / Asset | Indication (Age) | Relevance & Key Findings |
| :--- | :---: | :--- | :--- | :--- |
| **`NCT05156125`** (`EudraCT 2021-003050-23`) | `TERMINATED` (Phase 2, hasResults) | Oppilan Pharma / Tamuzimod (`VTX002`) | Moderate–severe UC (`n=213`, 18–80 y) | **Met Week 13 primary endpoint** (`60 mg`: 28% vs `30 mg`: 24% vs placebo: 11%; `PMID: 39793589`). OLE closed non-safety after Induction/LTE analysis. |
| **`NCT04451811`** | `COMPLETED` (Phase 1) | Oppilan Pharma / `OPL-002` | Healthy volunteers (`n=12`, 18–55 y) | 3-way crossover dose proportionality & relative BA (20 mg SDD vs 5/20 mg tablets). No results posted. |
| **`NCT07287397`** *(disambig.)* | `RECRUITING` (Phase 1/2) | Vector Y Therapeutics / **`VTx-002`** | ALS | **UNRELATED asset** (code-name collision; NOT tamuzimod / `CHEMBL5314488`). |

- **Aging / Longevity / Inflammaging Trials:** **0 trials** exist for tamuzimod in aging, frailty, neurodegeneration, CKD, metabolic disease, or cardiovascular aging.
- **Clinical EPHX2 Benchmark Contrast:** Purpose-built sEH inhibitors actively target age-related pathology without immunosuppression: **EC5026** (`NCT04228302`, `NCT04908995`, `NCT06089837`, `NCT06438471`, `NCT07142044` [Parkinson's], `NCT07694544` [CKD]; `t1/2 = 41.8–59.1 h`, `PMID: 39300734`) and **GSK2256294** (`NCT01762774`, `NCT02006537`, `NCT02262689`, `NCT03318783`, `NCT03486223` [DM/obesity]; 99.8% sEH inhibition at 20 mg, `t1/2 = 25–43 h`, no age effect, `PMID: 26620151`).

### Safety Findings (`NCT05156125` Results Module + `PMID: 39793589`)
- **Induction (13 wk):** TEAEs 47% (60 mg, n=70), 47% (30 mg, n=73), 34% (placebo, n=70). SAEs: 3/70 on 60 mg (anaemia, UC flare, **pulmonary oedema**), 2/73 on 30 mg (acute cholecystitis, rectal haemorrhage), 0/70 placebo. **0** bradycardia, AV block, macular oedema, or opportunistic infections during short-term induction.
- **LTE (≤39 wk) & OLE (60 mg QD, `n=190`):** **Lymphopenia TEAE: 55/190 (28.9%)** *(vs 2/70 [2.9%] induction 60 mg)*; URTI 12/190 (6.3%); Headache 10/190 (5.3%); ALT increased 6/190 (3.2% OLE; 2/33 [6.1%] LTE 60 mg; 2/37 [5.4%] LTE 30 mg); AST increased 5/190 (2.6% OLE; 2/33 [6.1%] LTE 60 mg); Hypertension 6/190 (3.2%). **SAEs: 8/190 (4.2%) participants** (10 events: UC flare [3], **myocardial infarction [1]**, **unstable angina [1]**, **ischaemic stroke [1]**, gastroduodenal haemorrhage [1], dyspnoea [1], erythema nodosum [1], back pain [1]). **Deaths: 0** across all periods.

---

## 6. Final Verdict & Translational Recommendation

**Verdict: `PK_SAFETY_BLOCK`** *(with concurrent `PK_LOW_EXPOSURE` vs ≥100 nM and peripheral restriction `Kp,brain < 0.095`)*

Tamuzimod should **NOT advance** for EPHX2-targeted chronic aging/geroprotection repurposing:
1. **Hard Safety Block:** Inducing ~65% ALC reduction (`28.9%` OLE lymphopenia, URTI elevation, LFT signals, CV/stroke SAEs in OLE) in older adults—who already face immunosenescence—to chase an unproven off-target interaction is clinically untenable and prohibits dose escalation.
2. **Insufficient Unbound Exposure & CNS Exclusion:** Realistic `Cmax,u` (`5.2–60.6 nM` across 45–60 mg QD, `fu = 0.002–0.021`) falls below `100 nM` and far below `1–10 µM`, while mouse `Kp,brain < 0.095` excludes CNS sEH targets.
3. **Recommended Alternative:** Deprioritize `ephx2_CHEMBL5314488` immediately. If pursuing `EPHX2` (`CHEMBL2409`), benchmark against validated non-immunosuppressive clinical sEH inhibitors (`EC5026`, `GSK2256294` / `CHEMBL3818875`).

---

## Key Verified References
- **Clinical:** `PMID: 39793589` (*Lancet Gastroenterol Hepatol* 2025;10(3):210–221; `DOI: 10.1016/s2468-1253(24)00386-8`); `PMID: 39793590` (`DOI: 10.1016/s2468-1253(24)00397-2`); `PMID: 41968221` (*Dig Dis Sci* 2026;71(9):4062–4076; `DOI: 10.1007/s10620-026-09887-6`); `NCT05156125`; `NCT04451811`.
- **PK Reviews & Benchmarks:** `PMID: 39252206` (*Expert Opin Drug Metab Toxicol* 2024;20(9):881–892; `DOI: 10.1080/17425255.2024.2402931`); `PMID: 26620151` (*Br J Clin Pharmacol* 2016; `DOI: 10.1111/bcp.12855`, GSK2256294); `PMID: 39300734` (*Clin Transl Sci* 2024; `DOI: 10.1111/cts.70033`, EC5026).
- **Primary Regulatory / Patent Filings:** Ventyx Biosciences `Form S-1` (`0001564590-21-049504`, 2021-09-29, Figs. 11–13) & `Form 10-K` (`0000950170-25-029245`, 2025-02-27); Oppilan Pharma patents `WO2017083756A1` (Ex. 19), `WO2018211323A1`, `WO2018211324A1`; OpenFDA labels (ozanimod, etrasimod).
- **Databases:** ChEMBL (`CHEMBL5314488`, `CHEMBL2409`, `CHEMBL3818875`, `CHEMBL3707247`, `CHEMBL3358920`); UniProt (`P21453`, `P34913`).