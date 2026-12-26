<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL408 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical Pharmacokinetics & Safety Audit (`pk_cmax_audit`)
**Candidate:** `15pgdh_CHEMBL408` — **Troglitazone** (`CHEMBL408`, Rezulin / Romozin / Noscal / Prelay)
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / *HPGD*, `CHEMBL1293255`, UniProt `P15428`)
**Docking Consensus:** `-10.067 kcal/mol` (`md_verdict`: `null`)
**Verdict:** **`PK_SAFETY_BLOCK`** *(Hard regulatory/safety withdrawal + sub-therapeutic unbound exposure)*

---

## 1. Executive Summary & Decision Rationale

Troglitazone (`CHEMBL408`; CAS `97322-87-7`; PubChem CID `5591`; ATC `A10BG01`; formula `C24H27NO5S`; MW `441.55 g/mol`; `aLogP 4.37`; `TPSA 84.86 Å²`; `HBA 6`; `HBD 2`; `RTB 5`; `Ro5 violations = 0`; `QED 0.72`; SMILES `Cc1c(C)c2c(c(C)c1O)CCC(C)(COc1ccc(CC3SC(=O)NC3=O)cc1)O2`) was the first-in-class thiazolidinedione (TZD) oral antidiabetic approved by the FDA in January 1997 (`NDA 20-720`). Although it scores strongly in docking against 15-PGDH (`-10.067 kcal/mol`), it receives an unambiguous **`PK_SAFETY_BLOCK`** for two independent, compounding reasons:

1. **Disqualifying Clinical Hepatotoxicity & Global Withdrawal (`withdrawn_flag = true`):** Withdrawn in the UK (December 1997) and US (March 2000; ChEMBL `drug_warnings` also lists Peru) after **94 spontaneous U.S. reports of acute liver failure (ALF)** (`PMID:12526954`). In a U.S. claims inception cohort (`n = 7,568`; `4,020` person-years), troglitazone carried hospitalized acute idiopathic liver injury incidence of **1,244 per million person-years** (95% CI: `404–2,900`; ~56× background of `22/M PY`) and ALF incidence of **240 per million person-years** (95% CI: `6.3–1,385`; >240× background `<1/M PY`). Mechanistically, hepatotoxicity converges on **reactive metabolite bioactivation** of the vitamin E-like chroman ring (quinones, phenoxy radicals, epoxides; `PMID:20020270`, `PMID:40457686`), **potent BSEP (`ABCB11`, `CHEMBL6020`) inhibition** especially by its accumulating sulfate conjugate **M1 (`CHEMBL2074778`, `Ki = 0.23 µM`)** (`PMID:11179459`, `PMID:11557132`), and **inhibition of bile acid amidation** (`IC50 = 3–5 µM`, `PMID:28486596`).
2. **Insufficient Free Plasma Exposure (`Cmax,u`):** Even setting aside withdrawal, extreme plasma protein binding (`>99%` FDA label; `fu,p ≈ 0.000921–0.001` in PK literature, upper bound `<0.002`) suppresses steady-state unbound `Cmax,u` to **`5.88–6.39 nM`** at the maximum clinical dose (`600 mg/day` PO), yielding **`Cmax,u / IC50 = 0.059–0.064`** at `100 nM`, **`0.0059–0.0064`** at `1 µM`, and **`0.00059–0.00064`** at `10 µM`. ChEMBL records **zero** bioactivity measurements for `CHEMBL408` against human 15-PGDH (`CHEMBL1293255`), and PubMed returns **0** papers pairing troglitazone with `15-PGDH`/`HPGD`, consistent with unmodified TZDs exhibiting weak micromolar inhibition relative to nanomolar 15-PGDH probes such as **SW033291** (`CHEMBL4061483`; `Ki = 0.1 nM`, `IC50 = 2.2 nM`).

---

## 2. Human Clinical Pharmacokinetics Table (FDA `NDA 20-720` / Rezulin Label & PubMed)

| PK Parameter | Value / Range | Source / Conditions |
| :--- | :--- | :--- |
| **Approved Clinical Dose (historical)** | **200, 400, 600 mg/day PO** (once daily with meals; max `600 mg/day`) | FDA Rezulin label (`NDA 20-720`); `PMID:10496299` |
| **Oral Bioavailability (`%F`)** | **40–50%** (absolute); linear PK over `200–600 mg/day` | `PMID:10496299` (Loi et al., 1999) |
| **Food Effect** | **+30% to +85%** absorption (FDA label); +30–80% (`PMID:10496299`); label mandated dosing with a meal | FDA Rezulin label; `PMID:10496299` |
| **`Tmax`** | **2–3 h** (steady-state mean **2.7–2.9 h**; delayed by food) | `PMID:10471982` (`n = 21`, day 7) |
| **Steady-State Attainment** | **3–5 days** (sampled/confirmed by day 7) | FDA Rezulin label; `PMID:10471982` |
| **Elimination Half-Life (`t1/2`)** | **16–34 h** (FDA label mean); **7.6–24 h** (`PMID:10496299` review) | FDA Rezulin label; `PMID:10496299` |
| **Apparent Oral Clearance (`CL/F`)** | **496–601 mL/min** (`29.8–36.1 L/h`; linear across `200–600 mg/d`) | FDA Rezulin Table 1 (`NDA 20-720`) |
| **Apparent Volume of Distribution (`V/F`)** | **10.5–26.5 L/kg** (multiple-dose; ~5% RBC partitioning) | FDA Rezulin review (`NDA 20-720`) |
| **Plasma Protein Binding & `fu,p`** | **>99%** (FDA label; primarily HSA, diazepam/dansylsarcosine site, `PMID:9113346`); literature **`>99.8%`**, PBPK **`fu,p = 0.000921`** (`~99.91%` bound) | FDA Rezulin label; `PMID:9113346`; Izumi et al. (`PMID:8667232` lineage) |
| **Mass Balance / Excretion** | **`[14C]` recovery ~88%**: **85% feces**, **3% urine**; **0% unchanged drug in urine** | FDA Rezulin label (`NDA 20-720`) |
| **Major Metabolites & Pathways** | **M1** sulfate (`CHEMBL2074778`, major, ~5× parent plasma, SULT); **M3** quinone (major, **CYP3A4** oxidative ring-opening, `PMID:11389877`); **M2** glucuronide (`CHEMBL2074779`, minor) | `PMID:10496299`; `PMID:11389877`; FDA `NDA 20-720` |
| **CYP/Transporter DDIs** | **Induces CYP3A** (urinary 6β-hydroxycortisol/cortisol ratio rose `7.4 ± 2.7 → 16.1 ± 6.2` at `400 mg/d`, `PMID:9753209`), lowering terfenadine, cyclosporine, atorvastatin, fexofenadine, ethinylestradiol, norethindrone, levonorgestrel. Cholestyramine cuts absorption by **70%**. | `PMID:10496299`; `PMID:9753209` |
| **Special Populations** | Age, sex, T2D, mild–moderate renal impairment, smoking, race: **no clinically meaningful PK shift** (`PMID:9505997`, `n = 255`). **Hepatic impairment:** parent **+30%**, **M1 4-fold**, **M3 2-fold**. | `PMID:9505997`; `PMID:10496299` |
| **BBB / CNS Penetration (`Kp,uu,brain`)** | **No human CSF or `Kp,uu,brain` data located.** Extreme albumin binding (`fu ≈ 0.001`) restricts free CNS entry; zebrafish mass-spectrometry imaging shows crossing in zebrafish (`PMID:40135498`). **M1** (`CHEMBL2074778`) is a substrate of rat BBB **Oatp14 (`Slc21a14`, `Km = 0.76 µM`)** (`PMID:12923172`). | `PMID:40135498`; `PMID:12923172` |

### Steady-State Plasma Exposure & Unbound Concentration Math (`MW = 441.55 g/mol`)

Exact unit conversion: `C_total (µM) = [C_total (µg/mL) × 1,000] / 441.55`; `Cmax,u (nM) = C_total (nM) × fu`. Primary calculation uses **`fu = 0.001`** (`99.9%` bound), bracketed by the PBPK value **`fu = 0.000921`** and the FDA label mathematical upper bound **`fu = 0.01`** (`>99%` bound):

| Daily Dose (PO) | `Cmax,total` (µg/mL, mean ± SD) | `Cmax,total` (µM / nM) | `AUC(0-24)` (µg·h/mL / µM·h) | `CL/F` (mL/min / L/h) | `Cmax,u` at `fu=0.000921` | `Cmax,u` at `fu=0.001` | `Cmax,u` at `fu=0.002` | `Cmax,u` at `fu=0.01` (label ceil.) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **200 mg** | `0.90 ± 0.36` | `2.04 µM` (`2,038 nM`) | `7.4 ± 2.4` / `16.76` | `500 ± 187` / `30.0` | `1.88 nM` | `2.04 nM` | `4.08 nM` | `20.38 nM` |
| **400 mg** | `1.61 ± 0.69` | `3.65 µM` (`3,646 nM`) | `13.4 ± 5.5` / `30.35` | `601 ± 324` / `36.1` | `3.36 nM` | `3.65 nM` | `7.29 nM` | `36.46 nM` |
| **600 mg** | `2.82 ± 1.03` | `6.39 µM` (`6,387 nM`) | `22.1 ± 6.8` / `50.05` | `496 ± 166` / `29.8` | **`5.88 nM`** | **`6.39 nM`** | `12.77 nM` | `63.87 nM` |

*Time-averaged steady-state exposure (`600 mg/d`):* `Cavg,total = 50.05 µM·h / 24 h = 2.09 µM` → `Cavg,u = 2.09 nM` (`fu = 0.001`). Even applying the maximal **+30% to +85% food-effect multiplier** linearly onto `600 mg/d` `Cmax` gives `8.30–11.82 µM` total → **`8.30–11.82 nM` unbound** (`fu = 0.001`; upper bound, since food also delays `Tmax`). Note that therapeutic **PPARγ** engagement (`CHEMBL235`, `Ki = 302 nM`; `EC50 = 537–550 nM`) likewise shows plasma `Cmax,u / Ki = 0.021` (`fu = 0.001`), reflecting high lipophilic tissue partitioning (`V/F = 10.5–26.5 L/kg`) and sustained transcriptional nuclear receptor activation — a mechanism unavailable to acute enzymatic `15-PGDH` blockade unless intra-tissue unbound exposure substantially exceeds plasma `C_u`.

---

## 3. Target-Engagement Ratios (`Cmax,u / Assumed IC50`) at `600 mg/day`

| Assumed 15-PGDH `IC50` | `fu = 0.000921` (`5.88 nM`) | `fu = 0.001` (`6.39 nM`, primary) | `fu = 0.01` (`63.87 nM`, label ceil.) | Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| **`100 nM`** *(optimistic)* | `0.0588` (5.9%) | **`0.0639` (6.4%)** | `0.639` | Below `1× IC50` across all scenarios |
| **`1 µM` (`1,000 nM`)** | `0.00588` | **`0.00639`** | `0.0639` | >150-fold shortfall |
| **`10 µM` (`10,000 nM`)** | `0.000588` | **`0.000639`** | `0.00639` | >1,500-fold shortfall |

*Unbound coverage vs. validated on-target pharmacology:*
- **ChEMBL 15-PGDH (`CHEMBL1293255`, UniProt `P15428`)**: **0 records** for `CHEMBL408` (vs. **SW033291**, `CHEMBL4061483`: `Ki = 0.1 nM`, `IC50 = 2.2 nM`; optimized benzylidene-TZD analogues in `PMID:21650226`: `IC50 = 8–25 nM`).
- **Off-target polypharmacology (pre-fetched ChEMBL & PubMed):** PPARγ `CHEMBL235` `Ki = 302.0 nM` (`pChEMBL 6.52`), `EC50 = 537.0–550.0 nM`; PPARγ `CHEMBL2459` `EC50 = 780.0 nM`; 3T3-L1 `CHEMBL614510` `EC50 = 130.0 nM`; PC-12 `CHEMBL612556` `IC50 = 15,000 nM`; **Gαq nucleotide exchange `IC50 ≈ 31.7 µM`** (`PMID:40706404`, *Mol Pharmacol* 2025).
- **Translational note:** Any genuine anti-aging effect of 15-PGDH inhibition (sarcopenia `PMID:33303683`; aged heart failure `PMID:39952309`; AD/TBI BBB protection `PMID:40397680`; rotator cuff atrophy `PMID:40479501`; OA cartilage regeneration `PMID:41308124`) requires chronic/intermittent elevation of PGE2 via selective, non-toxic target engagement — not achievable safely with troglitazone.

---

## 4. Hepatotoxicity, Transporter Liabilities & Regulatory Blockers

| Liability Mechanism | Quantitative Evidence | Source |
| :--- | :--- | :--- |
| **Market Withdrawal (DILI/ALF)** | UK Dec 1997; US Mar 2000 (ChEMBL `withdrawn_flag = true`); **94 U.S. ALF cases**; **1,244/M PY** hospitalized acute liver injury; **240/M PY** ALF | ChEMBL `drug_warnings` (`PMID:21574210`); `PMID:12526954` |
| **BSEP (`ABCB11`, `CHEMBL6020`) — Parent** | Human vesicles `IC50 = 2.7–6.9 µM` (`2.7 µM` `CHEMBL3526080`; `3.0 µM` `CHEMBL4028801`; `5.9 µM` `CHEMBL4011581`/`CHEMBL4665680`; `6.9 µM` `CHEMBL4017441`; `AC50 = 5.01 µM` `CHEMBL5291721`; cell-based `66.4 µM` `CHEMBL2074066`); rat Bsep `Ki = 1.3 µM`, `IC50 = 3.9 µM` | `PMID:21965623`; `PMID:20829430`; `PMID:23956101`; `PMID:32511920`; `PMID:11179459`; `PMID:11557132` |
| **BSEP (`ABCB11`) — Sulfate M1 (`CHEMBL2074778`)** | Rat Bsep **`Ki = 0.23 µM`**, **`IC50 = 0.4–0.6 µM`** (~10× more potent than parent); high intrahepatic accumulation makes canalicular efflux rate-limiting | `PMID:11179459`; `PMID:11557132` |
| **Bile Acid Amidation Blockade** | Inhibits CDCA/DCA amidation (`IC50 = 5 µM` / `3 µM`); pioglitazone does not | `PMID:28486596` |
| **Reactive Metabolites (Chroman + TZD)** | CYP3A4 oxidation yields quinone **M3**, phenoxy radicals, epoxides (`PMID:11389877`, `PMID:20020270`); forms L-ergothioneine adducts (`+ET-2H`, `+O+ET-2H`) in HLM (`PMID:40457686`) | `PMID:11389877`; `PMID:20020270`; `PMID:40457686` |
| **Bile Acid Homeostasis / CYP7A1** | Repeated oral dosing upregulates `Cyp7A1` in WT and Bsep KO rats | `PMID:28645914` |

*(Total `600 mg/d` plasma exposure `6.39 µM` exceeds parent BSEP `IC50` [`2.7–5.9 µM`] and M1 intrahepatic levels heavily exceed `0.23 µM` `Ki`, explaining cholestatic/hepatocellular toxicity during chronic dosing.)*

---

## 5. ClinicalTrials.gov & Aging/Inflammation Landscape

- **No dedicated troglitazone aging, longevity, sarcopenia, or Alzheimer's clinical trials exist on ClinicalTrials.gov** (historical pre-withdrawal era).
- **`NCT00004992` (DPP — Diabetes Prevention Program, Phase 3, Completed):** Randomized `n = 585` to troglitazone (1996–1998); **arm permanently discontinued June 1998 due to hepatotoxicity** (mean `0.9 yr` exposure reduced diabetes incidence to `3.0` vs `12.0` cases/100 PY placebo, `P < 0.001`, then lost durability after withdrawal; `PMID:15793255`). Current CT.gov record lists only the surviving arms (lifestyle, metformin, placebo).
- **`NCT00003058` (Phase 2, Completed, `n = 85`, start `1997-06`):** Troglitazone in liposarcoma (PPARγ differentiation therapy).
- **`NCT00116545` (TART, Phase 2/3, Completed, `n = 288`, start `1997-01`):** Troglitazone Atherosclerosis Regression Trial.
- **`NCT01055223` (Completed):** *Fracture Risk With Thiazolidinediones* (TZD class bone-fragility liability in older adults).
- **Pre-fetched comparator/observational records (`NCT02475499`, `NCT02476760`, `NCT02456428`, `NCT01068860`, `NCT03492580`):** Background/class-level T2D studies (incretins, canakinumab, canagliflozin), **not** troglitazone longevity trials.
- **Preclinical inflammation/aging signals:** IL-17/mPGES-1/PPARγ modulation in mouse macrophages (`PMID:33595097`) and computational + C2C12 myoblast sarcopenia repurposing hit (`PMID:38876054`, *Biomed Pharmacother* 2024 — strictly preclinical; unsafe for translation).

---

## 6. Actionable OpenAgingLab Recommendation

**DISQUALIFY `15pgdh_CHEMBL408` (troglitazone) from in vivo or translational progression (`PK_SAFETY_BLOCK`).** Do **not** pursue dosing optimization, pulsed regimens, or liposomal formulations of troglitazone for 15-PGDH inhibition — its chroman-ring bioactivation liability, M1-driven BSEP inhibition (`Ki = 0.23 µM`), bile acid amidation blockade, and CYP3A4 induction persist intrinsically, while extreme plasma binding (`fu ≈ 0.001`) prevents meaningful unbound `15-PGDH` coverage. If the `-10.067 kcal/mol` TZD docking mode on `P15428` is structurally informative, advance **chroman-free, non-hepatotoxic TZD/non-TZD chemotypes** benchmarked against **SW033291 (`CHEMBL4061483`)** and `PMID:21650226` analogues, with mandatory early gates for **human 15-PGDH biochemical `IC50`**, **PPARγ selectivity**, **human BSEP vesicle `IC50`**, **glutathione/ergothioneine reactive metabolite trapping**, and **`Kp,uu,brain`**.

---

## 7. Key Verified References

- **ChEMBL / UniProt / CT.gov:** `CHEMBL408` (troglitazone, `withdrawn_flag=true`), `CHEMBL2074778` (M1 sulfate), `CHEMBL2074779` (M2 glucuronide), `CHEMBL1293255` / UniProt `P15428` (15-PGDH), `CHEMBL6020` (human BSEP), `CHEMBL4061483` (SW033291), `CHEMBL235` (PPARγ); `NCT00004992`, `NCT00003058`, `NCT00116545`, `NCT01055223`.
- **PK & Label:** FDA Rezulin Label (`NDA 20-720`, Table 1 & Clinical Pharmacology); `PMID:10496299` (Loi et al., 1999, *Clin Pharmacokinet*); `PMID:10471982` (Loi et al., 1999, *J Clin Pharmacol*); `PMID:9505997` (Loi et al., 1997); `PMID:9113346` (Izumi et al., 1997); `PMID:8667232` (Izumi et al., 1996); `PMID:9753209` (Koup et al., 1998).
- **Safety / DILI / Metabolism:** `PMID:12526954` (Graham et al., 2003, *Am J Gastroenterol*); `PMID:21574210` (Qureshi et al., 2011); `PMID:15793255` (Knowler et al., 2005, *Diabetes*); `PMID:11179459` & `PMID:11557132` (Funk et al., 2001); `PMID:28486596` (Ogimura et al., 2017); `PMID:28645914` (Cheng et al., 2017); `PMID:11389877` (2001, CYP3A quinone); `PMID:20020270` (Yokoi, 2010); `PMID:40457686` (Wang et al., 2025, *Chem Res Toxicol*); `PMID:21965623`, `PMID:20829430`, `PMID:23956101`, `PMID:32511920`.
- **15-PGDH / BBB / Aging / Polypharmacology:** `PMID:21650226` (Wu et al., 2011, *J Med Chem*); `PMID:33303683` (Palla et al., 2021, *Science*); `PMID:40397680` (2025, *PNAS*); `PMID:39952309` (2025, *Exp Gerontol*); `PMID:40479501` (2025, *JBJS*); `PMID:41308124` (Singla et al., 2026, *Science*); `PMID:40135498` (Zhang et al., 2025, *ACS Chem Neurosci*); `PMID:12923172` (Sugiyama et al., 2003); `PMID:40706404` (Issa et al., 2025, *Mol Pharmacol*); `PMID:33595097` (Raucci et al., 2022); `PMID:38876054` (Ceyhan et al., 2024).