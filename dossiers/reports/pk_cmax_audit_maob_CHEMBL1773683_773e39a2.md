<!-- task_key=pk_cmax_audit:maob_CHEMBL1773683 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK & Unbound-Exposure Audit: Ezutromid (`CHEMBL1773683`) vs. MAO-B (`CHEMBL2039`)

## Executive Summary & Verdict

- **Verdict:** **`PK_LOW_EXPOSURE`** (High confidence)
- **Compound:** Ezutromid (`SMT C1100`, `BMN-195`); CAS `945531-77-1`; PubChem `CID:25109292`; InChIKey `KSGCNXAZROJSNW-UHFFFAOYSA-N`; `5-ethylsulfonyl-2-naphthalen-2-yl-1,3-benzoxazole`; SMILES `CCS(=O)(=O)c1ccc2oc(-c3ccc4ccccc4c3)nc2c1` (`MW=337.40 Da`, `XLogP=4.3`, `ALogP=4.44`, `TPSA=68.6 Å²` PubChem / `60.17 Å²` ChEMBL, `HBD=0`, `HBA=4`, `RTB=3`).
- **Target:** Human Monoamine Oxidase B (`MAO-B`, `CHEMBL2039`, UniProt `P27338`). Docking consensus `-11.519 kcal/mol` (`STABLE_BINDER`); **no direct MAO-B IC50/Ki exists for parent ezutromid** in ChEMBL or EuropePMC.
- **Core finding:** Ezutromid is a discontinued BCS Class II investigational drug (no FDA/EMA label; OpenFDA 404; Phase 2 `NCT02858362` halted for lack of efficacy at 48 wk). Dissolution-limited absorption, rapid CYP1A1/1A2 first-pass oxidation, a 4.2–4.8× food effect, and CYP1A auto-induction keep **parent unbound peak plasma concentration at `Cmax,u = 0.60–15.74 nM`** (Phase 2: `4.00–12.30 nM`; `Ctrough,u = 0.50–2.37 nM`, `fu = 0.010`). That is **8–81× below `100 nM`**, **81–250× below `1 µM`**, and **>600× below `10 µM`**, precluding sustained target engagement.
- **Key translational discovery (`DHD1` metabolite):** Major circulating metabolite **`DHD1`** (`CHEMBL4550375`, `MW=371.41 Da`, `PPB=63.7%`, `fu=0.363`) **inhibits MAO-B with `IC50 = 4.0 µM`** in a CEREP follow-up (`PMID:31599580`, `CHEMBL4376826`). Although Phase 2 `DHD1` reaches `Cmax,u = 1.85–2.76 µM` (`0.46–0.69× IC50`), `Cav,u` (`0.73–1.08 µM`) and `Ctrough,u` (`0.15–0.36 µM`) remain sub-IC50, and CNS entry of this polar diol (`PSA=100.63 Å²`, `HBD=2`) is unmeasured.

## 1. Regulatory Status & Clinical Dosing Regimens

No FDA/EMA prescribing label or DailyMed monograph exists (OpenFDA `drug/label.json` & `drugsfda.json` return HTTP 404). All 3 ClinicalTrials.gov entries target **Duchenne muscular dystrophy (DMD)**—**0 aging, longevity, inflammation, or neurodegeneration trials**.

| Study / NCT | Cohort & Design | Oral Regimen & Formulation | Key PK / Efficacy Finding | Status |
| :--- | :--- | :--- | :--- | :--- |
| Ph1 HV (`PMID:25651188`, `PMC5024067`) | Healthy men 18–55 yr, n=48 (47 done) | Microfluidized susp.; SD `50–400 mg/kg` fed + `200 mg/kg` fasted; MD `100`/`200 mg/kg BID` ×10 d (high-fat meal: 895 kcal, 61 g fat) | 8× dose → 2.7× AUC, 2.4× Cmax; **4.2× AUC / 4.8× Cmax food effect**; D10 AUC ↓23–40% | Completed |
| `NCT02056808` (`PMID:27055247`, `PMC4824384`)* | DMD boys 5–11 yr, n=12 | Microfluidized susp., non-standardized diet; `50 mg/kg BID`, `100 mg/kg BID`, `100 mg/kg TID` ×11 d | Exposure ~fasted adults; CV% 78–248%; D11 AUC ↓56–65% | Completed |
| `NCT02383511` (`PMID:30650257`) | DMD boys 6.6–13 yr, n=12 | `F3` microfluidized susp., balanced diet (30% fat) + **100 mL full-fat milk**; `1.25` & `2.5 g BID` ×14 d | 1.2–1.5× exposure for 2× dose; CV% ≥100%; secondary peaks; D14 `DHD1`/`DHD3` AUC ratio ~18×/~40× parent | Completed |
| `NCT02858362` PhaseOut DMD (`PMC6027950`) | Ambulatory DMD boys ≥5 yr on steroids, n=43 (open-label, 3 arms) | Coh1/3 (`F1`/`F3`): **`2.5 g BID`**; Coh2 (`F2`/`F6` powder susp.): **`1.0 g BID`**, ≥48 wk | W24 signal lost at W48 (VL FF +7.14%, soleus +2.58%; utrophin Δ +0.0232→+0.0114 AU). CT.gov results posted | **Terminated** (no efficacy) |

*\*Ricotti et al. (`PMID:27055247`) abstract misprints `NCT02383511`; Methods correctly cites `NCT02056808`.*

## 2. ADME, Oral Bioavailability (`%F`), Food Effect & Metabolism

- **Solubility / Permeability:** Kinetic solubility `1.0–2.0 µM` (turbidimetric `3.0 µM`, `CHEMBL1772981`); `PAMPA` pH 7.4 `9.5×10⁻⁶ cm/s`.
- **Oral Bioavailability (`%F`):** **Not directly measured** (no IV arm). From HV `CL/F` (`517–1,582` SD fed; `1,134–4,014` MD D10; `6,768` mL/min/kg fasted; `PMID:25651188`) and `Q_H≈20.7 mL/min/kg` (`F≤Q_H/(CL/F)`), inferred **`%F` upper bounds are ≤4.0% (50 mg/kg fed), ≤1.8% (100 mg/kg BID D10), ≤0.5% (200 mg/kg BID D10), and ≤0.3% (fasted)**. Unabsorbed drug explains pale feces (60–100%; placebo in `NCT02383511` also held 5% TiO2).
- **Food Effect:** High-fat meal boosted `AUC0-∞` **4.2×** (95% CI 2.0–8.6) and `Cmax` **4.8×** (3.3–7.0) at 200 mg/kg (`PMID:25651188`). Zero-order (dissolution-limited) absorption plateaus near 100 mg/kg; `tmax` 2–3.5 h (HV), 1–2 h (DMD), 2–4 h w/ secondary peaks (balanced diet).
- **CYP/UGT & Auto-Induction:** 2-naphthyl oxidation (via putative 1,2-epoxide) forms `1,2-trans-diols` **`DHD1`** (`CHEMBL4550375`, 6-benzoxazol-2-yl) and **`DHD3`** (`CHEMBL4442951`, 7-benzoxazol-2-yl): **>90% plasma exposure D1, ~70% D11** (`PMID:27055247`), plus urinary O-glucuronides. **`CYP1A1` `t1/2=2.16 min`**, **`CYP1A2` `t1/2=2.62 min`** vs `≥180 min` for `2B6/2C8/2C9/2C19/2D6/3A4` (`PMID:31599580`, `CHEMBL4376826`). HLM `CLint=50.67 µL/min/mg` dropped **90%** to `5.06` w/ α-naphthoflavone (vs `35.1` quinidine, `21.37` ticlopidine). Parent `CYP1A2 IC50=5.4 µM`; UGT turnover of DHD1/3 negligible (`t1/2>240 min`); DHD1 inhibits UGT1A9 (12% residual @ 10 µM) & UGT1A3 (62%). **Auto-induction:** 28-d rat (2 g/kg/d) EROD ↑17–22×; 39-wk female minipig EROD ↑2.1×. Clinically, AUC fell **23–40% (HV D10)** and **56–65% (DMD D11)**.
- **PPB (`fu`) & Transporters:** Human **`PPB=99.0%` (`fu=0.010`)** (`CHEMBL4376826`, `CHEMBL4619775`; `>98%` `PMID:30650257`); mouse `99.5%`. **`DHD1` `fu=0.363`** (`63.7%` bound); **`DHD3` `fu=0.128`** (`87.2%` bound). Parent, DHD1, and DHD3 are **not substrates** of BCRP, MDR1 (P-gp), MDR4, OATP1B1/1B3, though DHD1/3 inhibit BCRP (low µM), OATP1B1/1B3 (mid µM), and DHD1 inhibits MATE1 (`IC50=10 µM`).

## 3. Human PK Parameter Table (Total & Unbound)

Math: **`Cmax,u = (Cmax [ng/mL] / MW × 1000) × fu`** (`MW=337.40` parent; `371.41` `DHD1`/`DHD3`).

| Regimen / Source | Analyte | `Cmax` ng/mL (CV%) | `Cmax` nM (µM) | `fu` | **`Cmax,u` nM (µM)** | `AUC` ng·h/mL | `tmax` h | `t1/2` h | `CL/F` | `Vz/F` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| HV SD 50 mg/kg fed (`PMID:25651188`) | Parent | 226 (41.5) | 669.8 (0.67) | 0.010 | **6.70 (0.0067)** | 1,612 (`0-∞`) | 2.0 | 20.6 | 517 | 922 |
| HV SD 100 mg/kg fed (`PMID:25651188`) | Parent | 383 (88.2) | 1,135 (1.14) | 0.010 | **11.35 (0.0114)** | 2,932 (`0-∞`) | 2.5 | 22.6 | 569 | 1,112 |
| HV SD 400 mg/kg fed (`PMID:25651188`) | Parent | **531** (103) | 1,574 (1.57) | 0.010 | **15.74 (0.0157)** | 4,215 (`0-∞`) | 3.5 | 19.8 | 1,582 | 2,711 |
| HV SD 200 mg/kg fast (`PMID:25651188`) | Parent | 73.0 (103) | 216.4 (0.22) | 0.010 | **2.16 (0.0022)** | 492 (`0-∞`) | 2.0 | 12.8 | 6,768 | 7,494 |
| HV MD 100 mg/kg BID D10 | Parent | 218 (66.8) | 646.1 (0.65) | 0.010 | **6.46 (0.0065)** | 1,469 (`0-τ`) | 3.0 | 35.7 | 1,134 | 3,510 |
| HV MD 200 mg/kg BID D10 | Parent | 122 (52.8) | 361.6 (0.36) | 0.010 | **3.62 (0.0036)** | 830 (`0-τ`) | 3.53 | 29.0 | 4,014 | 10,089 |
| DMD Ph1b 100 mg/kg BID D11 | Parent | 31.1 (198) | 92.2 (0.09) | 0.010 | **0.92 (0.0009)** | 187 (`0-τ`) | 2.01 | 6.81 | 8,930 | 4,750 |
| Ph2 Coh1 `F1` 2.5 g BID (`NCT02858362`)* | Parent | 135 (sim) | 400.1 (0.40) | 0.010 | **4.00 (0.0040)** | `Cav` 54/`Ct` 17 | — | — | — | — |
| Ph2 Coh2 `F2` 1.0 g BID (`NCT02858362`)* | Parent | **415** (sim) | 1,230 (1.23) | 0.010 | **12.30 (0.0123)** | `Cav` 163/`Ct` 80 | — | — | — | — |
| Ph2 Coh1 `F1` 2.5 g BID (`NCT02858362`)* | **DHD1** | 1,897 (sim) | 5,108 (5.11) | **0.363** | **1,854 (1.854)** | `Cav` 742/`Ct` 155 | 1.5–2.5 | 5–8 | — | — |
| Ph2 Coh2 `F2` 1.0 g BID (`NCT02858362`)* | **DHD1** | **2,829** (sim) | 7,617 (7.62) | **0.363** | **2,765 (2.765)** | `Cav` 1,109/`Ct` 365 | 1.5–2.5 | 5–8 | — | — |
| Ph2 Coh2 `F2` 1.0 g BID (`NCT02858362`)* | DHD3 | 4,652 (sim) | 12,525 (12.5) | 0.128 | **1,603 (1.603)** | `Cav` 2,211/`Ct` 1,206 | 2–5 | 4–5 | — | — |

*`CL/F` in mL/min/kg; `Vz/F` in L/kg. \*Geometric-mean simulated `Cmax`/`Cav` & observed `Ctrough` (`Ct`, ng/mL; CV%: Parent 140/83%, DHD1 61/55%, DHD3 67/68%). Sensitivity `fu=0.020`: parent `Cmax,u=24.6 nM` (Ph2 F2), `31.5 nM` (HV 400 mg/kg).*

## 4. BBB Penetration, Target Engagement & Known Pharmacology

- **BBB / CNS:** **No experimental brain/CSF or `Kp,uu` data exist** (all tissue PK focused on muscle/heart/diaphragm; `PMID:21573153`, `PMID:25935002`). Parent is neutral, lipophilic, `HBD=0`, `MDR1/BCRP` non-substrate (est. **CNS MPO ≈ 4.28–4.35/6.0**)—passive crossing is plausible, yet `fu=0.010` limits `Cbrain,u` to low single-digit nM even if `Kp,uu≈1`. Metabolite `DHD1` (`PSA=100.63 Å²`, `HBD=2`, `logD7.4=2.04`, `PAMPA=33.3×10⁻⁶ cm/s`) has higher polarity/HBD that typically restricts BBB `Kp,uu`.

| Regimen / Analyte | `Cmax,u` (nM) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` | Verified Target Ratio |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Parent: HV SD 400 mg/kg fed | 15.74 | **0.157** | **0.0157** | **0.00157** | `AhR` (`Kd=50 nM`): 0.315× |
| Parent: HV MD 100 mg/kg BID D10 | 6.46 | **0.065** | **0.0065** | **0.00065** | `AhR` (`Kd=50 nM`): 0.129× |
| Parent: DMD Ph1b 100 mg/kg BID D11 | 0.92 | **0.009** | **0.0009** | **0.00009** | `AhR` (`Kd=50 nM`): 0.018× |
| Parent: Ph2 Coh1 `F1` 2.5 g BID | 4.00 | **0.040** | **0.0040** | **0.00040** | `AhR`: 0.080× |
| Parent: Ph2 Coh2 `F2` 1.0 g BID | 12.30 | **0.123** | **0.0123** | **0.00123** | `AhR`: 0.246×; `HDAC6` (`527.9 nM`): 0.023× |
| `DHD1`: Ph2 `F2` `Cmax,u` (`fu=0.363`) | 2,764.9 | 27.65 | 2.765 | 0.276 | **`MAO-B` (`IC50=4,000 nM`): 0.691×** |
| `DHD1`: Ph2 `F2` `Cav,u` / `Ctrough,u` | 1,083.9 / 356.7 | 10.84 / 3.57 | 1.084 / 0.357 | 0.108 / 0.036 | **`MAO-B` (`4,000 nM`): 0.271× / 0.089×** |

**ChEMBL verified off-targets:** Parent `CHEMBL1773683` is an **AhR antagonist** (`Kd=50.1±22.1 nM`, `PMID:31755636`, `CHEMBL5247614`; H2K utrophin `EC50=110–187 nM`, iDMD HTRF `1.28 µM`), **`HDAC6` inhibitor** (`IC50=527.9 nM`, `CHEMBL4808148`), firefly luciferase inhibitor (`Kd=0.40±0.15 µM`, `PMID:31733898`), and `CYP1A2` inhibitor (`5.4 µM`). Note `DHD1` (`CHEMBL4550375`) inhibits **MAO-B (`IC50=4.0 µM`)** and the adenosine transporter (`3.9 µM`), whereas `DHD3` (`CHEMBL4442951`) is inactive at MAO-B (`10 µM`).

## 5. Safety & Translational Verdict

- **Clinical safety (`NCT02858362`, n=43, ≤96 wk):** 0 deaths, **0 Hy's law**, `TB ≥ULN: 0/43`, `ALP ≥1.5×ULN: 0/43`, `QTcF ≥450 ms: 0/40` (`ΔQTcF 30–59 ms: 8/40`). Muscle-derived `ALT/AST ≥ULN` in 43/43; **liver-specific `GLDH ≥ULN` in 27/43 (`≥2.5×ULN` in 2/43)**. Top TEAEs: pale feces (24/43), vomiting (23/43), diarrhea (18/43), abdominal pain, mild pediatric behavioral events; SAEs in 4/30 Cohort 1 (incl. 1 rhabdomyolysis).
- **Liabilities:** Reactive 1,2-naphthalene oxide formation (motivating phosphinate-ester and 2026 BCHep bioisosteres; `PMID:32551645`, `PMID:42092187`), strong CYP1A auto-induction/DDIs, and `DHD1` inhibition of BCRP, OATP1B1/1B3, MATE1 (`10 µM`), and UGT1A9.
- **Verdict rationale:** Safety did not stop development; rather, **parent ezutromid fails free-exposure coverage** (`Cmax,u ≤ 15.7 nM`, ratios `0.012–0.157` at `100 nM–1 µM`), supporting **`PK_LOW_EXPOSURE`**. Exploiting MAO-B inhibition from this series requires direct optimization of `DHD1`/non-naphthyl analogs (`PMID:32551645`, `PMID:42092187`) rather than repurposing ezutromid.