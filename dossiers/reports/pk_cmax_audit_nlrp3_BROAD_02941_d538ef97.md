<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02941 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 PK & Free-Cmax Audit — Nafamostat vs. NLRP3 (`nlrp3_BROAD_02941`)

## 1. Executive Summary & Verdict
| Field | Value |
| :--- | :--- |
| Candidate / Target | `nlrp3_BROAD_02941` — **nafamostat** (`FUT-175`) vs. **NLRP3** (`UniProt:Q96P20`, `CHEMBL1741208`) |
| Verified IDs | Freebase: `CHEMBL273264`, CAS `81525-10-2`, PubChem `4413`, DrugBank `DB12598`, UNII `Y25LQ0H97D`, KEGG `D01670`, InChIKey `MQQNFDZXWVTQEH-UHFFFAOYSA-N`. Mesylate salt: `CHEMBL3989553`, CAS `82956-11-4`, PubChem `5311180`, UNII `1D2T74921W` |
| Structure / Props | `N=C(N)Nc1ccc(C(=O)Oc2ccc3cc(C(=N)N)ccc3c2)cc1`; freebase MW `347.38` (dimethanesulfonate `539.59`, factor `0.6438`), ALogP `2.65`, HBA `4`, HBD `5`, TPSA `138.07 Å²`, QED `0.21` (`CHEMBL273264`), pred. pKa `11.32` (dicationic at pH 7.4) |
| Docking / ChEMBL | Consensus `-9.605 kcal/mol` (in silico); **0** direct NLRP3 bioactivities in ChEMBL |
| Regulatory | **Not FDA/EMA-approved** (OpenFDA: 404). Launched JP/KR (*Futhan*) **IV-only** |
| **Verdict** | **`PK_LOW_EXPOSURE`** *(secondary chronic safety block risk: hyperkalemia, DAO-driven anaphylaxis, bleeding if exposure is forced)* |

Nafamostat is unviable for chronic oral NLRP3 repurposing: sub-1% human oral bioavailability (`~0.07–0.34%` at 100–200 mg QID), ultra-short IV `t1/2` (`5–23 min`), high polarity/charge excluding intact BBB entry, and steady-state oral unbound peak exposure (**`0.81–1.42 nM`** at 100–200 mg QID, `fu=0.46`) **70–12,300× below** `100 nM–10 µM`.

## 2. Dosing, Oral Bioavailability (`%F`) & Food Effect
* **Approved IV regimens (JP/KR; `PMID:36040613`, `PMCID:PMC9425784`):** Acute pancreatitis `10 mg` IV over 2 h QD–BID; DIC `0.06–0.20 mg/kg/h` cont. IV (~100–336 mg/d at 70 kg); CRRT/HD `20–50 mg/h` cont. IV. Doses are mesylate salt; molar conversions below use freebase `MW 347.38` (salt-unadjusted nominal dose for conservative `F_app`).
* **Human oral `%F`:**
  * `PF614-MPAR-101` (`NCT05090280`, `PMID:41774070`): oral `1–8 mg` (Part 3; ≤10 mg Part 2) yielded **100% BLQ (`<0.100 ng/mL` = `<0.29 nM`)**.
  * `KCT0005647` (`PMID:42416313`, `PMCID:PMC13338761`, fasted HV, n=8/group): single `200 mg` PO (unacidified, LLOQ `2 µg/L`) detectable at 1 timepoint in 2/8 subjects. With `0.5 M` citric acid stabilization (LLOQ `50 ng/L`), comparing oral `AUCτ` vs. human IV `40 mg` (`AUC0–∞/Dose = 2.875 ng·h/mL/mg`, `CL = 347.8 L/h`, `PMID:18392693`/`36632076`) gives **`F_app = 0.29%`** (100 mg D1), **`0.11%`** (100 mg D7 ss), **`0.26%`** (200 mg D1), **`0.18%`** (200 mg D7 ss), **`0.34%`** (400 mg D1). Via `CLss/F` (`426,876–533,441 L/h`), `F_app = 0.065–0.081%`. Day 7 `400 mg QID` (`1,600 mg/d`) showed nonlinear spike (`AUCτ,ss = 28.33 ± 31.36 µg·h/L`, `CV 111%`, `AR = 23.86 ± 42.05`, `F_app = 2.46%`; `0.44%` via `CLss/F = 79,071 L/h`), likely LLOQ bias or esterase saturation.
* **Preclinical `%F`:** Rat (`20 mg/kg PO` vs `2 mg/kg IV`, `PMID:35335247`): **`0.95 ± 0.25%`** (10% DMSO), **`1.59 ± 0.60%`** (+10% Tween 80); `CL = 74.9 mL/min/kg`, `Vss = 0.99 L/kg`, `t1/2 = 1.34 h`. Monkey (`200 mg PO` vs `10 mg IV`, `PMID:35745792`): **`2.06%`** (solution), **`2.61%`** (IR tablet; authors note `<5%`).
* **Food effect / pH:** No fed/fasted study exists (`KCT0005647` fasted). Solubility collapses at **pH 6.8 (`0.010 mg/mL`, no tablet dissolution)** vs `≥8.56 mg/mL` acidic (`PMID:35745792`).

## 3. ADME, Protein Binding (`fu`) & BBB
* **Esterase hydrolysis (non-CYP/UGT):** Cleaved to **4-guanidinobenzoic acid (GBA, MW `179.18`)** and **6-amidino-2-naphthol (AN, MW `186.21`)** by blood arylesterases (`PON1`; RBC `Vmax 278 nmol/min/mL`, `Km 628 µM`; plasma `Vmax 160`, `Km 8,890 µM`), hepatic **CES2 > CES1** (HLM `Vmax 26.9 nmol/min/mg`, `Km 1,790 µM`; aspirin `r=0.815, p<0.01`), and cytosolic long-chain acyl-CoA hydrolase (`Km 157–197 µM`, `Vmax/Km` ≥3× HLM) (`PMID:16702735`, `PMID:17624024`). Mass balance: **~20% blood / ~80% tissue** hydrolysis (`PMID:18981560`). IV `CL` (`336–362 L/h`) >> hepatic blood flow (`~90 L/h`).
* **Oral metabolite accumulation (`PMID:42416313`):** **AN**: `t1/2,ss 21.2–31.4 h`, AR `7.43–13.73×`, MR `294–3,800×`, `Cmax,ss = 22.1 / 41.8 / 106.1 ng/mL` (`119 / 224 / 570 nM`). **GBA**: `t1/2,ss 8.28–14.7 h`, AR `1.84–2.11×`, MR `1,026–11,796×`, `Cmax,ss = 132.6 / 194.6 / 687.9 ng/mL` (`0.74 / 1.09 / 3.84 µM`).
* **Protein binding (`fu`):** No experimental human equilibrium-dialysis `fu` found; PBPK models report *in silico*/fitted **`fu = 0.46`** (SimCYP, `PMID:36632076`, primary), **`0.50`** (fitted, `PMID:35419314`), and **`0.73`** (DrugBank, upper bound).
* **BBB / CNS:** No human CSF or brain `Kp,uu` data. TPSA `138.07 Å²`, 5 HBD, dicationic charge (pKa `11.32`), and rapid esterase cleavage predict **negligible intact-BBB penetration**. Rodent stroke/SCI protection (`PMID:26861077`, `PMID:35842640`) acts on disrupted BBB/BSCB endothelium via thrombin inhibition.

## 4. Quantitative PK Parameter Table (`Cmax,u = Cmax,total × fu`; `1 ng/mL = 2.8787 nM`)
| Regimen (`Citation`) | Route | `Tmax` | `Cmax,tot` ng/mL (nM) | `Cmax,u` `fu=0.46` | `Cmax,u` `fu=0.73` | `AUC` ng·h/mL | `t1/2` | `F_app` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1–8 mg (`PMID:41774070`) | PO | — | `<0.10` (`<0.29`) | `<0.13 nM` | `<0.21 nM` | BLQ | — | — |
| 100 mg QID D1 (`PMID:42416313`) | PO | 1.0 h | `0.39` (`1.12`) | `0.52 nM` | `0.82 nM` | `0.83` (τ) | — | `0.29%`* |
| 100 mg QID D7 ss (`PMID:42416313`) | PO | 0.5 h | `0.61` (`1.76`) | `0.81 nM` | `1.28 nM` | `0.33` (τ) | `0.61 h` | `0.11%`* |
| 200 mg QID D1 (`PMID:42416313`) | PO | 0.5 h | `1.06` (`3.05`) | `1.40 nM` | `2.23 nM` | `1.50` (τ) | — | `0.26%`* |
| 200 mg QID D7 ss (`PMID:42416313`) | PO | 0.63 h | `1.07` (`3.08`) | `1.42 nM` | `2.25 nM` | `1.03` (τ) | `2.32 h` | `0.18%`* |
| 400 mg QID D1 (`PMID:42416313`) | PO | 1.0 h | `7.14` (`20.55`) | `9.45 nM` | `15.0 nM` | `3.86` (τ) | — | `0.34%`* |
| 400 mg QID D7 peak (`PMID:42416313`) | PO | 0.88 h | `52.34±64.8` (`150.7`) | `69.3 nM` | `110.0 nM` | `28.3` (τ) | `3.84 h` | `2.46%`* |
| 400 mg QID D7 mean/trough | PO | — | `4.72` / `0.14` (`13.6`/`0.40`) | `6.25` / `0.19 nM` | `9.92` / `0.29 nM` | — | `3.84 h` | — |
| 10 mg/2h (`PMID:18392693`) | IV | 2.0 h | `14.5±3.9` (`41.7`) | `19.2 nM` | `30.5 nM` | `27.6` (∞) | `5–23 min`† | `100%` |
| 20 mg/2h (`PMID:18392693`) | IV | 2.0 h | `40.4±12.5` (`116.3`) | `53.5 nM` | `84.9 nM` | `59.5` (∞) | `5–23 min`† | `100%` |
| 40 mg/2h (`PMID:18392693`) | IV | 2.0 h | `60.4±15.8` (`173.9`) | `80.0 nM` | `126.9 nM` | `115.0` (∞) | `5–23 min`† | `100%` |
| 0.1–0.2 mg/kg/h DIC (`PMID:36040613`) | IV | Css | `14–130` (`40.3–374`) | `18.5–172 nM` | `29.4–273 nM` | — | `5–23 min`† | `100%` |
| 0.2 mg/kg/h DEFINE (`PMID:35152152`) | IV | 50m–36h | ND (19/21 pts) | ND | ND | ↑4-GBA | rapid | `100%` |

*\*vs. IV 40 mg `AUC0–∞/Dose = 2.875 ng·h/mL/mg`. †IV `t1/2` (`PMID:36040613`); oral `t1/2,ss` reflects flip-flop/LLOQ artifacts. PBPK `Vss = 11.66 L/kg` (`PMID:36632076`).*

## 5. Target Engagement (`Cmax,u / IC50`) & Polypharmacology
ChEMBL lists **0 NLRP3 activities** (`CHEMBL1741208`). Published NLRP3 suppression is **indirect**: HDAC6–NF-κB priming in pancreatitis (`PMID:37725105`) and NF-κB/NEK7/CTSB in SCI (`PMID:38703569`, `5 mg/kg/d`). Canonical `CHEMBL273264` targets are **sub-nM to nM serine proteases**: matriptase (`CHEMBL3018`, `Ki 0.02 nM`, `PMID:25408834`), TMPRSS2 (`CHEMBL1795140`, `IC50 0.5–1.0 nM`, `PMID:37981443`/`38967785`, covalent Ser441 `PMID:35676539`), hepsin (`CHEMBL2079849`, `Ki 0.53 nM`), trypsin (`CHEMBL209`, `Ki 16 nM`, `IC50 17–20 nM`), HGFA (`CHEMBL3351190`, `Ki 25 nM`), C1s (`CHEMBL3913`, `IC50 29 nM`), FXIIa (`CHEMBL2821`, `Ki 105 nM`), plasmin (`CHEMBL1801`, `IC50 240 nM`), thrombin (`CHEMBL204`, `IC50 290 nM`), kallikrein-1 (`CHEMBL2319`, `IC50 650 nM`), C1r (`CHEMBL4611`, `IC50 0.8–12 µM`). Also HDAC6 (`98.3%`/`29.9%` inhibition, `CHEMBL3989553`) and human **DAO** (`Ki 27 nM` putrescine / `138 nM` histamine, `PMID:35688477`).

| Scenario (`fu = 0.46`) | `Cmax,u` | `@100 nM` | `@1 µM` | `@10 µM` |
| :--- | :---: | :---: | :---: | :---: |
| Oral 100 mg QID D7 ss | `0.81 nM` | `0.0081×` | `0.0008×` | `0.00008×` |
| Oral 200 mg QID D7 ss | `1.42 nM` | `0.0142×` | `0.0014×` | `0.00014×` |
| Oral 400 mg QID D7 mean | `6.25 nM` | `0.0625×` | `0.0063×` | `0.00063×` |
| Oral 400 mg QID D7 peak (`CV 124%`) | `69.3 nM` | `0.693×` | `0.0693×` | `0.0069×` |
| IV 10 mg/2h (pancreatitis) | `19.2 nM` | `0.192×` | `0.0192×` | `0.0019×` |
| IV 40 mg/2h (HV peak) | `80.0 nM` | `0.800×` | `0.0800×` | `0.0080×` |
| Cont. IV 0.1–0.2 mg/kg/h (DIC) | `18.5–172 nM` | `0.19–1.72×` | `0.019–0.17×` | `0.002–0.017×` |

*At `fu=0.73`, ratios scale `1.59×` (e.g., 200 mg QID = `0.023×` at `100 nM`; 400 mg QID peak = `1.10×` at `100 nM`, `0.11×` at `1 µM`, trough `0.29 nM`).*

## 6. ClinicalTrials.gov & Safety Audit
* **26 CT.gov studies** (`query.intr=nafamostat`), **0 for aging/longevity/AD/PD/osteoarthritis/senescence**; 4 sepsis/inflammation ICU CRRT trials (`NCT06078839`, `NCT05382078`, `NCT06375616`, `NCT07518303`). Oral PK: `NCT04406415` (*NAF-101*, Ph1 10–200 mg TID×5d, no posted results), `NCT05090280` (*PF614-MPAR-101*, `PMID:41774070`), `NCT06500793` (*PF614-MPAR-102*, recruiting), `KCT0005647` (`PMID:42416313`). IV trials: `NCT04473053` (*DEFINE*, `PMID:35152152`), `NCT04483960` (*ASCOT*, `PMID:38320527`), `NCT04623021` (*CKD-314*), `NCT04352400` (*RACONA*, `PMID:37892756`), `NCT01001403` (Ph4 PRS).
* **Safety blocks if exposure escalated:**
  1. **Anaphylactic shock:** JADER 2004–2024 (`n=2,051` PS reports, `PMID:42470012`): anaphylactic shock **`n=746` (36.4%)**, shock `n=341`, immune SOC `n=997` (`58.6%` Day 1, Weibull `β=0.325`), linked to potent **DAO inhibition** (`Ki 27–138 nM`, `PMID:35688477`).
  2. **Hyperkalemia:** JADER `n=200`; **DEFINE** halted **6/21 (28.6%)** early (`AE OR 5.17`, Cr `+10.57 µmol/L`, O2-free days `RR 0.55`, `PMID:35152152`); **ASCOT** `9% (7/78)` vs `1% (1/67)` (`PMID:38320527`). Driven by accumulating **PGBA/AN** blocking renal collecting-duct ENaC (`PMID:8745149`).
  3. **Bleeding/coagulopathy:** ASCOT bleeding `8% (7/82)` vs `1% (1/73)`; JADER retroperitoneal hemorrhage/hematoma (`PMID:42470012`); ECMO `aPTT IC50 350–581 µg/L` (`PMID:40487408`). Short-term oral 7d MAD had only mild diarrhea (`18.8%`), pyrexia (`12.5%`), headache (`12.5%`), 0 SAEs (`PMID:42416313`).

## 7. Conclusion
**Verdict: `PK_LOW_EXPOSURE`.** Chronic oral NLRP3 engagement is unachievable (`F_app 0.07–0.34%`, `Cmax,u 0.81–1.42 nM` at 100–200 mg QID, pH 6.8 insolubility, IV `t1/2 5–23 min`, predicted BBB exclusion). Escalating exposure invokes severe anaphylaxis, hyperkalemia, and bleeding liabilities; do **not** advance as a chronic geroprotector.