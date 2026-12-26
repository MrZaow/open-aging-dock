<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02885 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax Audit: Motesanib (`nlrp3_BROAD_02885`)

**Verdict: `PK_SAFETY_BLOCK`** *(severe mechanism-locked VEGFR/PDGFR/KIT/RET toxicity at the 125 mg QD MTD plus sub-therapeutic predicted unbound exposure vs NLRP3)*

## 1. Identity & Regulatory Status

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| Candidate / Target | Motesanib (`BROAD_02885`) vs NLRP3 (`Q96P20`, `NLRP3_HUMAN`, 1,036 aa; `CHEMBL1741208`) | Task; UniProt; ChEMBL |
| Identifiers | `CHEMBL572881` (base) / `CHEMBL2107357` (diphosphate); `CID 11667893` / `CID 16097729`; CAS `453562-69-1`; `RAHBGWKEPAQNFF-UHFFFAOYSA-N` | ChEMBL; PubChem |
| Formula / Physchem | `C22H23N5O`, MW **373.46 g/mol** (ExactMass 373.1903 Da); diphosphate MW 569.45; `XLogP 3.9`, `TPSA 78.9 Å²`, HBD 3, HBA 5, RotB 5 | PubChem; ChEMBL |
| Canonical SMILES | `CC1(C)CNc2cc(NC(=O)c3cccnc3NCc3ccncc3)ccc21` (matches task JSON) | `CHEMBL572881` |
| Status | **Unapproved** (openFDA `label` & `drugsfda` HTTP 404; no FDA/EMA label). Max Phase 3, **discontinued** (`NCT00460317`, `NCT02629848`). | openFDA; CT.gov |
| NLRP3 Prior | Docking **-9.429 kcal/mol**; MD **`MARGINAL_BINDER`**. **0 ChEMBL assays** on `CHEMBL1741208` (benchmark `CHEMBL3183703`: IC50 **5–8 nM** in MDMs). | Task; ChEMBL |

## 2. Dosing, ADME & Metabolism (No FDA/EMA Label)

All PK data derive from primary Phase 1–3 publications and ClinicalTrials.gov (no DailyMed/EMA SmPC exists).

- **Regimen & MTD:** **125 mg PO QD continuously** (motesanib diphosphate; FIH MTD `PMID:17557949`). Escalation to 175 mg QD produced DLTs (encephalopathy, fatigue, hyperbilirubinemia; `PMC3712785`). Continuous 75 mg BID was stopped across trials due to cholecystitis and/or Grade 5 AEs (`PMID:20028752`, `20406832`, `21321086`, `21559248`, `21791058`). Note: if 125 mg represents diphosphate salt mass, free-base equivalent = 82.0 mg (`125×373.46/569.45`); plasma values are reported in ng/mL free base.
- **Bioavailability (`%F`):** **Not disclosed** in open-access human/preclinical records. Rapid absorption (`Tmax 0.5–2.0 h`) and broadly dose-proportional exposure across 50–125 mg QD (`PMID:17557949`, `PMID:20107802`, `PMID:21559248`) indicate oral absorption; high `CL/F` (**41–124 L/h**) implies moderate `%F` and/or high clearance.
- **Food effect:** PopPK (`N=451`, 8 trials; `PMID:27137719`) retained a **food effect on absorption parameters** (2-compartment model); exact fed/fasted `%` ratios are undisclosed.
- **Metabolism & DDIs:** In vitro `[14C]`-motesanib studies (`PMID:19372226`) identify **indoline N-glucuronidation via UGT1A4 (major) and UGT1A1 (minor)** as dominant Phase II metabolism, plus minor N-carbamoyl glucuronide/N-glucose conjugates and **CYP3A4 (major)** oxidation (minor CYP2D6/CYP1A). Active metabolite **M4** exhibits faster `CL/F` in Asian vs non-Asian patients (`PMID:27137719`).
  - *Victim:* **Ketoconazole** 400 mg raised `AUC0-24` **+86%** (90% CI 1.50–2.29, P<0.001) and `Cmax` **+35%** (1.12–1.64, P=0.02) (`PMID:18574557`).
  - *Perpetrator:* Inhibits CYP3A4, **induces CYP1A2** (erlotinib `Cmax` −20–35%, `AUC0-24` −10–50%; `PMID:21791058`), raises paclitaxel `Cmax` (+23–45%) / `AUC` (+18–28%) (`PMID:22872523`), and inhibits **CYP2J2** (`Ki = 15.4 nM`; `PMID:36251932`).
- **Mass balance (`[14C]` hAME):** `NCT01386866` (125 mg / 100 µCi `[14C]`-AMG 706, N=4, completed Dec 2010; cited `PMID:42212929`) has **no posted results**; urine/feces recovery unpublished.
- **Protein binding (`fu`) & `Vd`:** Exact human **`fu` and `Vd/F` are undisclosed** in retrieved open-access records (referenced generically in `PMID:22290114`, `PMID:29161763`). Albumin significantly affected `CL/F` (<25% effect; `PMID:27137719`). Given `XLogP 3.9` and TKI class norms, sensitivity spans `fu = 0.005–0.05` (upper bound `0.10`).
- **Accumulation:** None on QD dosing (theoretical `Rac = 1.01–1.08` for `t1/2 3.8–6.3 h`). Observed SS:Day 1 ratios were **0.62–0.89** (`Cmax`) and **0.71–0.84** (`AUC0-24`), with `CL/F` rising 41.1→69.3 L/h on Day 29 (`PMID:19690858`, `PMID:20838998`), consistent with modest autoinduction.

## 3. Human PK Parameters (125 mg PO QD)

| Study (`PMID` / `PMCID`) | Regimen / Timepoint (n) | `Tmax` (h) | `Cmax` (ng/mL / nM) | `AUC0-24` (µg·h/mL) | `Cavg` (nM) | `C24` (ng/mL / nM) | `t1/2` (h) | `CL/F` (L/h) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Sawaki 2010 (`19690858`/`PMC2824121`) | All GIST, D1 (8–10) | 0.75 (0.25–2.0) | 800±439 / **2,142** | 3.87±2.28 | 432 | 27.6 / 73.9 | 5.42±1.51 | 41.1±22.3 |
| Sawaki 2010 (`19690858`/`PMC2824121`) | **All GIST, D29 SS** (8–10) | 0.79 (0.50–4.0) | **488±363 / 1,307** | **2.51±2.10** | **280** | 12.9 / 34.5 | 4.27±1.26 | 69.3±31.8 |
| Sawaki 2010 (`19690858`/`PMC2824121`) | No gastrect., D1 (4–6) | 1.0 (0.25–2.0) | 692±312 / 1,853 | 3.91±2.43 | 436 | 33.5 / 89.7 | 5.20±1.79 | 40.7±24.5 |
| Sawaki 2010 (`19690858`/`PMC2824121`) | **No gastrect., D29 SS** (4–6) | 1.0 (0.50–4.0) | **354±193 / 948** | **1.93±0.67** | **215** | 16.6 / 44.4 | 4.32±1.89 | 71.5±26.0 |
| Rosen 2013 (`23679351`/`PMC3688238`) | Arm A median (25) | NR | 630 / 1,687 | 1.9–3.0* | ~279* | 14.0 / 37.5 | NR | NR |
| Burris 2011 (`21559248`/`PMC3087488`) | +pmab/gem/cis, D1 (9–11) | 1.0 (1.0–3.0) | 458±208 / 1,226 | 2.82±1.02 | 315 | 31.0 / 83.0 | 6.28 | 50.5±27.5 |
| Price 2008 (`18971935`/`PMC2579691`) | +gem, Wk1D2 (5–6) | 1.5 (0.33–4.0) | 421±194 / 1,127 | 1.90±0.45 | 212 | 6.90 / 18.5 | 3.80±1.40 | 102±88.1 |
| Price 2008 (`18971935`/`PMC2579691`) | +gem, Wk2D1 (4–5) | 2.0 (0–2.0) | 184±96.1 / 493 | 1.24±0.54 | 138 | 5.71 / 15.3 | 4.60±0.59 | 124±74.4 |

*MW=373.46 g/mol (`nM = ng/mL÷373.46×1000`; `Cavg = AUC0-24/24 h`). *Arms A–C median AUC range; `Cavg` uses 2.5 µg·h/mL midpoint. Lu 2010 PopPK (`PMID:20872145`, N=184): `CL/F` 44 L/h (DTC) vs 73.7 L/h (MTC); stasis 1.9 ng/mL (5.1 nM). Rat ref (`CHEMBL572881`): 30 mg/kg PO QD ×7 d `Cmax=5,623 nM`, `AUC=5,000 ng·h/mL`.*

## 4. Unbound `Cmax,u` & Target-Engagement Ratios

`Cmax,u = Cmax,total × fu` at **D29 SS all-GIST (`488 ng/mL = 1,306.7 nM`)**, with intact-stomach D29 (`947.9 nM`) / Rosen 2013 median (`1,686.9 nM`) bounds:

| `fu` (PPB %) | `Cmax,u` D29 All (`1,306.7 nM×fu`) | No-Gastrect. / Median | `/ 100 nM` | `/ 1 µM` | `/ 10 µM` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0.005` (99.5%) | **6.53 nM** (0.0065 µM) | 4.74 / 8.43 nM | 0.065× | 0.0065× | 0.00065× |
| `0.010` (99.0%) | **13.07 nM** (0.0131 µM) | 9.48 / 16.87 nM | 0.131× | 0.0131× | 0.00131× |
| `0.020` (98.0%) | **26.13 nM** (0.0261 µM) | 18.96 / 33.74 nM | 0.261× | 0.0261× | 0.00261× |
| `0.050` (95.0%) | **65.33 nM** (0.0653 µM) | 47.39 / 84.35 nM | 0.653× | 0.0653× | 0.00653× |
| `0.100` (90.0%)* | **130.67 nM** (0.1307 µM) | 94.79 / 168.69 nM | 1.307× | 0.1307× | 0.01307× |

*\*Permissive upper bound. Even at D1 peak (`2,142 nM`) × `fu=0.10`, `Cmax,u=214 nM` (>100 nM for ~6.0 h; 0.21× of 1 µM).*

- **Off-target kinase saturation:** Potencies (`PMID:29853660`, `CHEMBL1150977`/`CHEMBL1908390`): **KIT** `Kd=1.3–3.7 nM` (IC50 8 nM), **VEGFR1** `IC50=2 nM` (Kd 12 nM), **VEGFR2** `IC50=3 nM` (Kd 26 nM), **CSF1R** `Kd=5.6 nM`, **VEGFR3** `IC50=6 nM` (Kd 9.7 nM), **PDGFRβ/α** `Kd=9.1–10 nM` (IC50 84 nM), **RET** `IC50=59 nM`; HUVEC `IC50=4 ng/mL (10.7 nM)`, `IC90=28 ng/mL (75.0 nM)` (`PMID:18971935`).
- **HTN threshold breached:** VEGFR2-TKI BP rise starts above `Cavg,u > 0.1×IC50` (`PMID:29161763`). At D29 SS (`Cavg,tot=280 nM`), `fu=0.01` yields `Cavg,u=2.8 nM` (**0.93× VEGFR2 IC50**), matching **42–47% all-grade / 20–23% Gr3 HTN**. Achieving 1 µM unbound NLRP3 engagement would require ~10–100× MTD (fatal).

## 5. BBB Penetration & CNS Liability

Experimental human/rodent **`Kp,uu,brain`/CSF are unreported**. SwissADME BOILED-Egg predicts passive BBB crossing followed by **P-gp efflux** (`PMID:36335233`, `PMC9637137`), consistent with direct **ABCB1 ATPase stimulation & efflux inhibition at ~3 µM** (`PMID:24937702`). Mouse glioma survival (`PMID:25659577`) and rat HACE leak reduction (`PMID:28323589`) reflect **anti-VEGFR vascular effects**, not intact-BBB parenchymal exposure. Crucially, **4/22 patients (18.2%) developed PRES** (Gr3–4 confusion/seizures within 10 d) forcing GOG closure (`NCT00574951`, `PMID:23321064`, `PMC3712785`); 1 Gr4 PRES with blindness occurred in GIST (`PMID:20838998`).

## 6. ClinicalTrials.gov Audit (21 Real Oncology Trials; 0 Aging/NLRP3)

*Artifact note:* Pre-fetched `NCT01242930`, `NCT00718601`, and `NCT01731951` test **imetelstat (GRN163L)**, not motesanib (excluded).

| NCT ID | Ph | Status (N) | Indication / Sponsor | Key Outcome / Safety Signal |
| :--- | :-: | :---: | :--- | :--- |
| `NCT00460317` | 3 | TERMINATED (1,450) | NSCLC (MONET1) — Amgen | Nonsquamous: OS 13.0 vs 11.0 mo (P=.14), Gr≥3 **73% vs 59%**, Gr5 **14% vs 9%** (`PMID:22753922`). **Squamous: 60-d fatal 13% vs 6%, 6 fatal bleeds vs 0** (`PMID:25157768`). |
| `NCT02629848` | 3 | TERMINATED (401) | East Asian NSCLC — Takeda | PFS 6.1 vs 5.6 mo (P=.0825); **Gr≥3 86.7% vs 67.6%**, AE disc. **32.7% vs 14.2%** (`PMID:28902534`). |
| `NCT00574951` | 2 | TERMINATED (23) | Ovarian/Peritoneal — GOG | **Stopped: 4/22 (18.2%) PRES** (`PMID:23321064`). |
| `NCT00448786` | 1 | COMPLETED (49) | Gallbladder — Amgen | Vol **+22.2 cc**, EF **−19.2%**, sludge **27–39%**, gallstones, Gr3 cholecystitis/cholecystectomy (`PMID:23679351`). |
| `NCT01386866` | 1 | COMPLETED (4) | `[14C]` hAME — Amgen | Completed Dec 2010; **no posted results**. |
| `NCT00121628` | 2 | COMPLETED (184) | DTC / MTC — Amgen | ORR 14% / 2% (`PMID:18596272`, `19564535`); hypothyroidism 29%, HTN 27%, diarrhea 41%. |
| `NCT00089960` | 2 | COMPLETED (138) | GIST — Amgen | Gr3 HTN 23%, fatigue 9%, diarrhea 5%, 1 Gr4 PRES (`PMID:20838998`). |
| `NCT00356681`, `NCT00360867`, `NCT00369070`, `NCT00101907` | 1–2 | TERMINATED | Breast/NSCLC/Solid | Discontinued / sponsor or DRT decisions. |
| `NCT00093873`, `NCT00094835`, `NCT00101894`, `NCT00254267`, `NCT00322400`, `NCT00427349`, `NCT00861419`, `NCT01235416` | 1–2 | COMPLETED | Solid/CRC/GIST/NET | Plus `NCT00324597` (UNKNOWN), `NCT01349088` (WITHDRAWN). |

## 7. Verdict

**`PK_SAFETY_BLOCK`** — Unsuitable for chronic NLRP3/inflammaging repurposing: unapproved and discontinued after two failed Phase 3 trials; fatal bleeding, excess Grade 5 AEs, 18% PRES/encephalopathy, acute cholecystitis, Grade 3 HTN (20–23%), hypothyroidism (29%), and VTE/ATE (24%/7%, `PMID:21559248`) at the 125 mg QD MTD; **0 experimental NLRP3 data** (`MARGINAL_BINDER` MD); and sub-100 nM predicted unbound peaks (`Cmax,u ~9.5–65 nM` for `fu=0.01–0.05`) that already saturate VEGFR1–3/KIT/PDGFR/CSF1R/RET. **Deprioritize immediately.**