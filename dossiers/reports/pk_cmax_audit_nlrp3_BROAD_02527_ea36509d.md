<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02527 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Free-Exposure Audit: Linsitinib (`OSI-906` / `BROAD_02527`) vs. NLRP3

**Candidate ID:** `nlrp3_BROAD_02527` | **Target:** NLRP3 (`UniProt:Q96P20`) | **Consensus Docking:** `-9.47 kcal/mol` (`STABLE_BINDER`)
**Drug:** Linsitinib (`OSI-906`, `ASP7487`) | **PubChem CID:** `11640390` | **ChEMBL:** `CHEMBL1091644` | **CAS:** `867160-71-2` (also `1356958-77-4`, `867160-72-3`)
**SMILES:** `C[C@]1(O)C[C@@H](c2nc(-c3ccc4ccc(-c5ccccc5)nc4c3)c3c(N)nccn32)C1`
**Highest Clinical Phase:** Phase 3 (not FDA/EMA approved; **0** DailyMed SPLs; **0** approved openFDA labels for linsitinib)
**Verdict:** **`PK_SAFETY_BLOCK`** *(exposure sub-profile: `PK_PULSE_ONLY` at 100 nM [`1.40x` peak, `0.11-0.50x` trough]; `PK_LOW_EXPOSURE` at >=1 uM [`0.14x` at 1 uM, `0.014x` at 10 uM])*

---

## 1. Executive Summary

Linsitinib is an investigational, oral, ATP-competitive dual insulin-like growth factor-1 receptor (`IGF-1R`, `CHEMBL1957`) / insulin receptor (`INSR`, `CHEMBL1981`) tyrosine kinase inhibitor developed in oncology up to Phase 3 (`NCT00924989`, `PMID:25795408`) and currently advancing in Phase 2b/3 trials for **Thyroid Eye Disease (TED)** (`NCT05276063`, `NCT06112340`, `NCT07753603`). **No regulatory label exists** (FDA/DailyMed/EMA absent).

At the established human maximum tolerated dose (MTD) and recommended Phase 2/3 dose (**150 mg PO BID continuous**), single-dose mass-balance PK (`NCT01529684`, `PMID:26972330`) yields median `Cmax,total = 1,789 ng/mL` (**4,244 nM / 4.24 uM**), `Tmax = 3.0 h`, `t1/2 = 2.4 h` (range `2-6 h` across Phase 1 studies, `PMID:25212606`, `PMID:25208878`), and `CL/F = 12.45 L/h`. Correcting for human plasma protein binding (**96.7% bound**, `fu = 0.033`, `PMID:21425998` / `CHEMBL5664482` — see curation note below) yields **`Cmax,u = 140.1 nM (0.140 uM)`** (`Cavg,ss,u = 78.6 nM`; conservative `fu = 0.010` yields **`42.4 nM`**).

Despite adequate oral absorption and high preclinical bioavailability (`%F = 64-100%` in mouse, rat, and dog; human absolute `%F` **unmeasured**), **chronic NLRP3 repurposing for aging/longevity is blocked (`PK_SAFETY_BLOCK`)**:
1. **Unverified NLRP3 activity & potent confounder:** **0** direct NLRP3 bioactivities exist in ChEMBL (`CHEMBL1091644`), PubChem (2,264 assays scanned), or EuropePMC abstracts. Conversely, endogenous kinobeads profiling (`PMID:29191878` / `CHEMBL3991601`) reveals **MAPK11 (p38beta) `Kd = 10.0 nM`** — 14x tighter than IGF-1R (`138 nM`) and 20x tighter than INSR (`202 nM`).
2. **No headroom above 150 mg BID:** `Cmax,u` reaches `1.40x` at an assumed `100 nM` IC50 (dropping to `0.11-0.50x` at trough), only **`0.140x` at `1 uM`**, and **`0.014x` at `10 uM`**. Achieving `Cmax,u = 1 uM` would require `~1,070 mg BID` (~`7.1x` MTD).
3. **Mechanism-based & clinical toxicity:** At `150 mg BID`, free drug already exceeds cellular `INSR` (`IC50 = 16 nM`, `8.8x`) and `IGF-1R` (`IC50 = 18-35 nM`, `4.0-7.8x`), producing dose-limiting **hyperglycemia**, **QTc prolongation**, and **AST/ALT elevation** in clinical trials, plus predicted **CYP2C9/3A/1A2 DDIs** (`PMID:39218046`).

---

## 2. Clinical PK, ADME & Physicochemical Parameter Table

| Parameter | Value | Species / Regimen / Condition | Source / Notes |
| :--- | :--- | :--- | :--- |
| **Molecular Weight / Formula** | `421.50 g/mol` / `C26H23N5O` | Free base (`CID:11640390`) | PubChem / `CHEMBL1091644` |
| **Physicochemical Profile** | `XLogP 4.2`, `ALogP 4.82`, `TPSA 89.3 Å²`, `HBD 2`, `HBA 5` (PubChem) / `6` (ChEMBL), `RotB 3`, `Charge 0`, `Ro5 viol: 0`, `QED 0.44` | Neutral/weakly basic lipophilic imidazopyrazine (`pH 7.4` aq. solubility `1.3 uM`) | PubChem `CID:11640390`; `CHEMBL1091644`; AZ DMPK `CHEMBL3301361` |
| **Standard Oral Dosing** | **150 mg PO BID** continuous (MTD/RP2D); also **75 mg PO BID** (TED low dose); **400 mg QD** continuous MTD; **600 mg QD** intermittent (d1-3 q7d/q14d or d1-7 q14d) | Adult solid tumors (`NCT00514007`, `NCT00514306`, `NCT00924989`); TED 24-wk (`NCT05276063`, `NCT07753603`) | `PMID:25212606`, `PMID:25208878`, `PMID:25795408`, CT.gov |
| **Oral Bioavailability (`%F`)** | **Human: NR** (no IV arm; ≥76-82% mass recovery in feces/urine implies high absorption, confounding biliary secretion). **Mouse:** `98%` (5 mg/kg), `100%` (25 mg/kg), `84%` (75 mg/kg), `>100%` (250 mg/kg). **Rat:** `74%` (12.5 mg/kg), `92%` (100 mg/kg). **Beagle dog:** `64%` (5 mg/kg) | IV vs. PO HPLC-MS/MS; note nonlinear high-dose saturation (`>100%` at 250 mg/kg mouse) | `PMID:26972330` (human); `PMID:21425998` / `CHEMBL5661980` (preclinical) |
| **Food Effect** | **Moderate** high-fat meal effect (quantitative Fed/Fasted AUC/Cmax ratios not disclosed in abstract) | Fed-fasting expansion cohort (`NCT00514306`) | `PMID:25208878` |
| **Plasma `Tmax`** | **3.0 h** (median) | Single 150 mg PO `14C-linsitinib` (n=5) | `PMID:26972330` (`NCT01529684`) |
| **Plasma `Cmax,total`** | **1,789 ng/mL** (**4,244.4 nM** / **4.244 uM**) | Single 150 mg PO `14C-linsitinib` (n=5); dose-linear across intermittent escalation | `PMID:26972330`; `PMID:25208878` |
| **Plasma Protein Binding (PPB) & `fu`** | **Human:** `96.7%` bound -> **`fu = 0.033`** *(primary)*; **Mouse:** `98.4%` bound -> `fu = 0.016`; **Rat:** `>99.0%` bound -> `fu < 0.010` (RED) | *Curation audit flag:* `CHEMBL5664482`/`5664481` label `96.7%`/`98.4%` as `Fu` (obvious PPB `% bound` inversion given `XLogP 4.2` & rat `>99%`). Sensitivity tested at `fu = 0.010` & `0.005`. | `PMID:21425998` (`CHEMBL5664482`, `5664481`); `PMID:26951753` (`CHEMBL3785066`) |
| **Unbound `Cmax,u` (150 mg PO)** | **`140.1 nM` (`0.140 uM`)** at `fu = 0.033`; **`42.4 nM` (`0.042 uM`)** at `fu = 0.010` | Exact: `4,244.4 nM x 0.033 = 140.1 nM` (SS `Rac 1.03-1.23` -> `144-172 nM`) | Calculated from `PMID:26972330` + `PMID:21425998` |
| **Apparent Clearance (`CL/F`) & `AUC`** | **`CL/F = 12.45 L/h`** (median); implied single-dose `AUC0-inf = 12,048 ng·h/mL` (`28.58 uM·h`); implied `Cavg,ss (150 mg BID) = 1,004 ng/mL` (`2,382 nM` total; **`78.6 nM` unbound**) | `AUC = Dose / (CL/F) = 150,000 ug / 12.45 L/h`; preclinical IV CL: mouse `12`, rat `4.0`, dog `39 mL/min/kg` | `PMID:26972330`; `PMID:21425998` (`CHEMBL5661980`) |
| **Terminal `t1/2` & Implied `Vd/F`** | **2.4 h** (median, mass balance) to **5 h** (Phase 1 continuous; range `2-6 h`); implied `Vd/F = 43.1-89.8 L` (`0.62-1.28 L/kg`) | SS reported by Day 8 in continuous Phase 1 (`PMID:25212606`, likely sampling visit or minor slow phase); preclinical `Vdss`: mouse `2.05`, rat `0.79`, dog `4.3 L/kg` | `PMID:26972330`, `PMID:25212606`, `PMID:25208878`, `PMID:21425998` |
| **Mass Balance & Elimination** | **76.4%** feces (biliary excretion dominant), **5.44%** urine (minor renal); **81.84%** total recovery over 10 days; **18 metabolites (M1-M18)** | Single 150 mg PO `14C-linsitinib`; main pathways: **oxidation + sulfate conjugation** (3° alcohol shields direct oxidation/glucuronidation, `PMID:40231785`) | `PMID:26972330` (`NCT01529684`) |
| **Metabolic Stability & CYP/DDI** | HLM `CLint = 17.38 uL/min/mg`; rat hep `CLint = 16.98 uL/min/10⁶ cells`; HLM `ERH = 0.55`; RLM `ERH = 0.41-0.85`. Direct CYP1A2/2D6/3A4 `IC50 > 10 uM` (`CHEMBL5661980`). **Re-evaluated DDIs (`PMID:39218046`):** competitive **CYP2C9 `Ki = 1.4 uM`**; **CYP3A TDI** (`KI = 26.5 uM`, `kinact = 0.060 min⁻¹`); **CYP1A2 TDI** (`KI = 13.9 uM`, `kinact = 0.018 min⁻¹`) | PBPK simulation predicts **`3.10-fold` `(R)`-warfarin AUC increase** and **`1.22-1.53x` AUCR** for apixaban/rivaroxaban | `CHEMBL3301361`, `CHEMBL5661980`, `CHEMBL3785066`, `PMID:39218046` |
| **Permeability & Transporters** | Passive hexadecane perm **`99%`**; Caco-2 `Papp A->B = 15.1`, `B->A = 13.2 × 10⁻⁶ cm/s` (**ER = `0.87`**, no net efflux). Inhibits **ABCG2 (BCRP)** and **ABCC10 (MRP7)** efflux; moderate reversal of **ABCB1 (P-gp)**; inactive on ABCC1 | Does not alter ABCG2/ABCC10 expression; stimulates ABCG2 ATPase | `PMID:26951753` (`CHEMBL3785066`); `PMID:24726739` (`PMC7670583`) |
| **BBB / CNS Penetration** | **Human CSF / brain `Kp,uu`: NR (unmeasured)**; preclinical quantitative brain-to-plasma ratio NR in queried datasets. `TPSA 89.3 Å²` (borderline `<90`), `HBD 2`, `XLogP 4.2`, Caco-2 ER `0.87` permit passive diffusion, *but* `fu <= 0.033` and high lipophilicity suggest restricted free CNS exposure unless active transport absent. Shows **in vivo orthotopic DIPG/DMG synergy** with GD2-CAR T-cells (potentially facilitated by compromised tumor BBB). | CNS target engagement for neuroinflammation / microglial NLRP3 remains **unproven** | `PMID:34964902` (`PMC9248389`); `PMID:31234291` (`PMC6627083`); `CHEMBL3785066` |

---

## 3. Free-Concentration Target Engagement & Off-Target Math

Exact arithmetic from single-dose `150 mg PO` `Cmax,total = 1,789 ng/mL / 421.50 g/mol × 1,000 = 4,244.4 nM` (`4.244 uM`). Linear scaling estimates are provided for TED low-dose (`75 mg BID`), continuous MTD (`400 mg QD`), and intermittent MTD (`600 mg QD`, `PMID:25208878`).

| Regimen (Human PO) | Est. `Cmax,total` | `fu` Scenario | `Cmax,u` (nM / uM) | `Cmax,u / 100 nM` | `Cmax,u / 1 uM` | `Cmax,u / 10 uM` | Implied `Cmin,ss,u` (`t1/2 2.4-5.0 h`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **150 mg BID** *(measured SD, `PMID:26972330`)* | **4,244 nM** (1,789 ng/mL) | `0.033` *(human PPB 96.7%)* | **140.1 nM** (`0.140 uM`) | **1.40x** | **0.140x** | **0.0140x** | **10.7 - 49.6 nM** |
| **150 mg BID** *(conservative rat PPB)* | 4,244 nM (1,789 ng/mL) | `0.010` *(PPB 99.0%)* | **42.4 nM** (`0.042 uM`) | **0.42x** | **0.042x** | **0.0042x** | **3.3 - 15.0 nM** |
| **150 mg BID** *(ultra-conservative)* | 4,244 nM (1,789 ng/mL) | `0.005` *(PPB 99.5%)* | **21.2 nM** (`0.021 uM`) | **0.21x** | **0.021x** | **0.0021x** | — |
| **75 mg BID** *(TED low dose, `NCT05276063`, 0.5x linear)* | 2,122 nM (894 ng/mL) | `0.033` / `0.010` | **70.0 / 21.2 nM** | 0.70x / 0.21x | 0.070x / 0.021x | 0.007x / 0.002x | — |
| **400 mg QD** *(cont. MTD, 2.67x linear)* | 11,318 nM (4,771 ng/mL) | `0.033` / `0.010` | **373.5 / 113.2 nM** | 3.74x / 1.13x | 0.374x / 0.113x | 0.037x / 0.011x | — |
| **600 mg QD** *(intermittent MTD, 4.0x linear)* | 16,977 nM (7,156 ng/mL) | `0.033` / `0.010` | **560.3 / 169.8 nM** | 5.60x / 1.70x | 0.560x / 0.170x | 0.056x / 0.017x | *pulsatile only* |

*Note on steady-state accumulation (150 mg BID, `tau = 12 h`):* `Rac = 1.03` (`t1/2 = 2.4 h`) to `1.23` (`t1/2 = 5.0 h`), giving `Cmax,ss,u ~ 144-172 nM` (`fu = 0.033`). Because `Cmax,u` drops rapidly (`9 h` decay post-`Tmax` leaves `7.4%-28.7%` of peak), even a hypothetical `100 nM` NLRP3 inhibitor only achieves **brief, pulsatile coverage** (`<5 h`), while **`>=1 uM` potency is never reached even at 600 mg QD MTD**.

### On-Target & Endogenous Off-Target Potency Context (`Cmax,u = 140.1 nM`, `fu = 0.033`)

| Target (ChEMBL / UniProt) | Potency | Assay / Source | `Cmax,u / Potency` | Translational Impact |
| :--- | :--- | :--- | :--- | :--- |
| **MAPK11 (p38beta)** (`CHEMBL3961`) | **`Kd = 10.0 nM`** | Endogenous kinobeads (`PMID:29191878`, `CHEMBL3991601`) | **14.0x** | Major anti-inflammatory/cytokine **confounder** |
| **INSR** (`CHEMBL1981`) | **`IC50 = 16.0 nM`** *(kinobeads `Kd = 202 nM`)* | Full-length autophosphorylation (`CHEMBL3785066`, `PMID:26951753`) | **8.8x** | Guarantees insulin blockade -> **hyperglycemia** |
| **IGF-1R** (`CHEMBL1957`) | **`IC50 = 18-35 nM`** *(biochem `2-24 nM`; kinobeads `Kd = 138 nM`)* | Human A431 / 3T3 cellular ELISA (`CHEMBL5661980`, `PMID:21425998`) | **4.0-7.8x** | Primary pharmacology (IGF-1 ↑; TED efficacy) |
| **MAP4K2 (GCK)** (`CHEMBL5330`) | `Kd = 67.0 nM` | Kinobeads (`PMID:29191878`) | **2.1x** | Immune/stress kinase off-target |
| **LATS1** (`CHEMBL6167`) / **ADCK5** | `Kd = 195 / 202 nM` | Kinobeads (`PMID:29191878`) | **0.7x** | Hippo/mitochondrial off-targets near peak |
| **NLRP3** (`Q96P20`) | **No experimental data** | Docking only (`-9.47 kcal/mol`) | **N/A** (`0.014-1.40x` across `0.1-10 uM`) | Unvalidated; predicted docking cannot overcome toxicity |

---

## 4. ClinicalTrials.gov Landscape (27 Total Trials) & Safety Audit

**Zero** of 27 registered trials evaluate NLRP3, inflammasome modulation, inflammaging, or lifespan/longevity endpoints. Recent Phase 2b/3 clinical momentum has pivoted from oncology (largely negative/halted, e.g., `NCT00924989`, `NCT01186861`, `NCT00889382`, `NCT01533181`) to **autoimmune orbital inflammation (Thyroid Eye Disease, TED)**.

| NCT ID | Phase / Status (n) | Indication & Regimen | Key Efficacy / Safety Evidence |
| :--- | :--- | :--- | :--- |
| **`NCT05276063`** | Ph 2b/3, Completed (n=90, *results*) | **TED** (24 wk): Placebo (31), 75 mg BID (30), 150 mg BID (29) | **Efficacy:** Wk 24 proptosis response `18.8%` / `38.9%` / **`51.7%`**; CAS 0/1 (inflammation) `35.1%` / `47.7%` / **`56.8%`**. **Safety:** ALT ↑ `0%` / `10.0%` / **`13.8%`**, AST ↑ `0%` / `6.7%` / **`10.3%`**; SAEs at 150 mg BID: **ECG T-wave abnormal (`1/29`), Guillain-Barré syndrome (`1/29`)**; fatigue `17-20%`, diarrhea/nausea/headache `20.7%` (150 mg). |
| **`NCT07753603`** | Ph 3, Recruiting (n=130) | **TED**: 150 mg BID × 24 wk (+24 wk OLE) | Ongoing confirmatory Phase 3 (2026-2028) — **finite 24-48 wk course**, not indefinite aging prophylaxis. |
| **`NCT06112340`** | Ph 2/3, Recruiting (n=75) | **TED** extension (2 doses) | Longer-term orbital safety/durability data pending. |
| **`NCT00924989`** | Ph 3, Completed (n=139) | **Adrenocortical carcinoma** (GALACCTIC): 150 mg BID vs placebo | Negative OS (`323` vs `356 d`, HR `0.94`, `p=0.77`). Gr ≥3 TRAEs: fatigue `3%`, nausea `2%`, hyperglycemia `2%` (`PMID:25795408`). |
| **`NCT01529684`** | Ph 1, Completed (n=5) | `14C-OSI-906` mass balance (150 mg PO) | Source of human `Cmax`, `Tmax`, `t1/2`, `CL/F`, excretion (`PMID:26972330`). |
| **`NCT00514007` / `NCT00514306`** | Ph 1, Completed (n=95 / n=79) | Continuous / intermittent solid tumors | MTDs: 150 mg BID / 400 mg QD / 600 mg QD intermittent. DLTs: **QTc prolongation, Gr 3-4 hyperglycemia, AST/ALT ↑**, GI/fatigue (`PMID:25212606`, `PMID:25208878`). |
| **`NCT01533246`** | Ph 2, Completed (n=17, *results*) | mCRPC (150 mg BID, `PMID:29476383`) | **AST ↑ `11/17 (64.7%)`**, **hyperglycemia `11/17 (64.7%)`**, **ALT ↑ `7/17 (41.2%)`**, **QTc prolonged `5/17 (29.4%)`**, Cr ↑ `8/17 (47.1%)`. |
| **`NCT02546544`** | Ph 2, Completed (n=16, *results*) | Ewing sarcoma (600 mg QD d1-3/8-10/15-17 q21d) | **ECG QT prolonged `6/16 (37.5%)`**, hyperglycemia `2/16 (12.5%)`, fatigue `4/16`. |
| **`NCT01560260`** | Ph 2, Completed (n=20, *results*) | WT GIST (150 mg BID, `PMID:31792037`) | Serious Gr 3 **definitely-related hyperglycemia `1/20 (5%)`**; fatigue `15/20`, nausea `13/20`. |
| **`NCT01533181`** | Ph 2, Completed (n=44, *results*) | SCLC vs topotecan (`PMID:27694157`) | Hyperglycemia `8/28 (28.6%)`, hyponatremia `11/28 (39.3%)`, AST ↑ `8/28 (28.6%)`. |

*(Additional completed oncology combination trials: `NCT01186861` n=205 [`PMID:28772281`], `NCT00889382` n=152 [`PMID:29454514`], `NCT00739453` n=95 [`PMID:26831715`], `NCT01221077` n=88 [`PMID:27686971`], `NCT01672736` n=19 [`PMID:33509009`], `NCT01154335` n=18 [`PMID:25335932`].)*

**Geroscience / Aging Nuance:** Preclinically, reduced IGF-1/DAF-2 signaling is classically linked to longevity and renal ischemia-reperfusion protection (`PMID:39759002`, linsitinib protective in mice), and attenuation of orbital fibrosis/inflammation in TED (`PMID:37435490`, `NCT05276063`) is compelling. However, **pharmacologic dual INSR+IGF-1R blockade** differs sharply from selective partial IGF-1R dampening: chronic human INSR inhibition drives insulin resistance/hyperglycemia (`PMID:27473045`), and in older adults carries unacceptable risks of **metabolic decompensation, sarcopenia/anabolic blunting, hepatotoxicity, QTc arrhythmia, and polypharmacy CYP2C9/3A/1A2 DDIs**.

---

## 5. Final Verdict & Translational Recommendations

**Verdict: `PK_SAFETY_BLOCK`**

1. **Do NOT advance linsitinib for chronic NLRP3/inflammaging repurposing.** Dose escalation past 150 mg BID is barred by MTD/DLTs (QTc, hyperglycemia, AST/ALT), capping `Cmax,u` at **`140 nM`** (`42 nM` if `fu = 0.010`) — insufficient for sustained engagement at `>=1 uM` and only pulsatile at `100 nM`.
2. **Prioritize experimental validation before any repurposing claim:** Measure direct human NLRP3 ATPase / ASC-speck / IL-1beta release `IC50` (with **p38beta/MAPK11** and **IGF-1R** controls to deconvolve off-target signaling), human plasma protein binding via RED (to resolve the `CHEMBL5664482` `Fu`/PPB curation inversion), and mouse brain `Kp,uu` if CNS indications are ever considered.
3. **If IGF-1R/inflammation biology is desired in aging**, selective non-INSR-blocking modalities or dedicated, CNS-penetrant NLRP3-selective scaffolds (avoiding dual INSR/IGF-1R + QTc + CYP2C9/TDI liabilities) offer a vastly superior therapeutic index.

---
*Key Verified Sources:* `PMID:26972330`, `PMID:25212606`, `PMID:25208878`, `PMID:25795408`, `PMID:21425998` (`CHEMBL5661980`), `PMID:26951753` (`CHEMBL3785066`), `PMID:29191878` (`CHEMBL3991601`), `PMID:39218046`, `PMID:24726739`, `PMID:34964902`, `PMID:27473045`, `PMID:37435490`, `PMID:39759002`, `PMID:40231785`; `NCT05276063`, `NCT07753603`, `NCT06112340`, `NCT00924989`, `NCT01529684`, `NCT00514007`, `NCT00514306`, `NCT01533246`, `NCT02546544`, `NCT01560260`, `NCT01533181`; `CID:11640390`, `CHEMBL1091644`, `UniProt:Q96P20`.