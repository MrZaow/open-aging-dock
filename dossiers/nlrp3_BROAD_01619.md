# Primary Audit: ENMD-2076 (`BROAD_01619`) vs NLRP3 (`CHEMBL1741208`)

## Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for `CHRONIC_DAILY_CANDIDATE` and even `INTERMITTENT_PULSE_ONLY` given `t1/2 = 45–53 h`, active metabolite `ENMD-2060` `t1/2 = 90–139 h`, and Grade 4 hypertension at `60 mg/m²`, ~1/3 MTD).
- **Summary:** ENMD-2076 has **direct-target literature novelty** for NLRP3 (`0` PubMed hits; max Tanimoto `0.1786`) and docks into the canonical CRID3/MCC950 NACHT/WHD/HD2 pocket (`-9.417 kcal/mol`, MD `RMSD 1.278 Å`). However, it is an **unapproved Phase 2 oncology multikinase inhibitor** (`FLT3 IC50 = 1.9–3.0 nM`, `VEGFR2 10–36 nM`, `Aurora A 14–18 nM`, `Src/PDGFRA/CSF1R/RET 10–56 nM`) with **zero selectivity window** at human `Cmax,u` and **severe dose-limiting toxicity** across 8 completed trials (`N = 312`). Moreover, **Aurora A directly phosphorylates ASC** to drive NLRP3/AIM2 inflammasome activation (`PMID:42706431`), confounding cell-based IL-1β assays.

## 1. Identity, CAS & Commercial Access
| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Free Base** | `(E)-N-(5-methyl-1H-pyrazol-3-yl)-6-(4-methylpiperazin-1-yl)-2-styrylpyrimidin-4-amine`; `C21H25N7`, MW `375.48` (`375.5`) | `CID 16041424`, `CHEMBL482968` |
| **IDs / InChIKey** | `CHEMBL482968`, `DB16891`, `UNII-J6U9WP10T7`, `BLQYVHBZHAISJM-CMDGGOBGSA-N` | ChEMBL / PubChem |
| **CAS Numbers** | Free base (*E*): **`934353-76-1`**; L-(+)-tartrate 1:1: **`1291074-87-7`** (`CID 24776050`, `C25H31N7O6`, MW `525.6`, `UNII-KXQ762CQTH`, alt. `1453868-32-0`); (*Z*)-isomer: **`934353-77-2`** (`CID 16223205`) | PubChem |
| **Physchem** | `XLogP 3.7` (ChEMBL `ALogP 3.17`), `TPSA 73.0 Å²`, `HBD 2`, `HBA 6`, `RotB 5`, `Ro5 = 0`, `QED = 0.71` | ChEMBL / PubChem |
| **Regulatory / OTC** | **Unapproved (investigational only)** — 0 hits in OpenFDA `drug/label` & `drugsfda`. **Not OTC, not generic.** Clinical sponsor: EntreMed/CASI Pharmaceuticals. | OpenFDA / CT.gov |
| **Lab Vendors / IP** | Available as research tool (`HY-10987R`, `CS-0836`, `AKOS030527014`; PubChem vendors=`true`). `1,865` PubChem PatentID xrefs (e.g., `AU-2006297120-B2`, `AU-2012224584-A1`). | PubChem `CID 16041424` |

*Curation alert:* `CHEMBL52885` is mislabeled `"ENMD-981693"`/`"Enmd-2076 free base"` in ChEMBL, but its structure is `MKC-1/Ro-317453` (`C22H16N4O4`, MW `400.39`). All data below derive strictly from `CHEMBL482968`.

## 2. Novelty, Pocket Verification & Pathway Confounders
- **Novelty:** `0` PubMed hits for `ENMD-2076` + `NLRP3/inflammasome/pyroptosis/IL-1beta/caspase-1/MCC950/NEK7`; `0` bioassays under `CHEMBL1741208`. EuropePMC full-text (`14` hits) contains only broad reviews/gene signatures (e.g., `PMID:41907711`, `PMID:35414025`, `PMID:29367740`), no direct NLRP3 claim. Max Tanimoto `0.1786` vs MCC950/CRID3 (`CHEMBL5399888` `IC50 = 8.1 nM`, `CHEMBL5380838`; `CHEMBL6151225` `Kd = 22.9 nM`, `CHEMBL6134828`).
- **Critical Indirect Confounder:**
  - `PMID:42706431` (2026 *EMBO Rep*, `PMC13694275`, `DOI:10.1038/s44319-026-00918-x`): **Aurora A directly phosphorylates ASC** on serine residues, driving ASC speck assembly, caspase-1 cleavage, and IL-1β release via **both NLRP3 and AIM2 inflammasomes**; Aurora A blockade suppresses inflammasome activation *in vivo*.
  - `PMID:34710506` (`DOI:10.1016/j.imlet.2021.10.004`): AURKA blocks autophagy-mediated AIM2 suppression via AKT/mTOR.
  - `PMID:34843717` (`DOI:10.1016/j.bcp.2021.114861`): Multikinase FLT3/Aurora/BTK inhibitor **luxeptinib** disables NLRP3 IL-1β release (`≥0.1 µM`).
  - `PMID:39334121` (`PMC11430030`, `DOI:10.1186/s12967-024-05657-y`): NLRP3/IL-1β also feeds back via BRD4/LIN9 to induce `AURKA`.
- **Structural Pose (`UniProt Q96P20`, `PDB 7PZC`, `PMID:35114687`):** All 10 contacted residues verified in human NLRP3 and map to the canonical CRID3/MCC950 pocket: Walker A/P-loop (`226–234`: `ALA227, ALA228`), HD1 (`ILE411, THR439, TYR443`), WHD (`PHE575, ARG578`), and HD2 (`LEU628, GLU629, ASP662`). **Caveat:** ENMD-2076 lacks the anionic sulfonylurea/carboxylate needed for the canonical `Arg578` bidentate salt bridge and carries a cationic `N`-methylpiperazine; non-ATP pseudokinase (`ZmDRIK1`, `PMID:32293271`) and `GD3s` (`PMID:42062883`) binding highlight scaffold promiscuity.

## 3. ChEMBL Pharmacology & Off-Target Panel (`CHEMBL482968`)
| Target (`ChEMBL ID`) | Metric | Potency (nM) | Doc / Ref |
| :--- | :--- | :--- | :--- |
| **FLT3** (`CHEMBL1974`) | `IC50` / `Kd` | **1.86–3.0** / **8.0** | `CHEMBL4308900`, `CHEMBL1154007`, `CHEMBL3991601` |
| **SRPRA** (`CHEMBL4105934`) | `Kd` (Kinobeads) | **8.0** | `CHEMBL3991601` (`PMID:29191878`; indirect?) |
| **VEGFR2/KDR** (`CHEMBL279`) | `IC50` | **10.0–36.0** | `CHEMBL4311995`, `CHEMBL1154007` |
| **CSF1R** (`CHEMBL1844`) | `IC50` (biochem/cell) | **10.0** / `600` | `CHEMBL4311995`, `CHEMBL4219057` |
| **PDGFRA** (`CHEMBL2007`) / **Src** (`CHEMBL267`) | `IC50` | **10–56** / **10–20** | `CHEMBL4311995`, `CHEMBL1154007` |
| **RET** (`CHEMBL2041`) | `IC50` / `Kd` | **10.0** / `487` | `CHEMBL4311995`, `CHEMBL3991601` |
| **Aurora A** (`CHEMBL4722`) | `IC50` / `Kd` | **14–18** / **80** | `CHEMBL1154007`, `CHEMBL5370554`, `CHEMBL3991601` |
| **FAK** (`CHEMBL2695`) / **ABL1 T315I** (`CHEMBL1862`) | `IC50` | **55** / **81** (WT `295`) | `CHEMBL1154007` |
| **FGFR1** (`CHEMBL3650`) / **c-KIT** (`CHEMBL1936`) | `IC50` | **93** (`Kd 409`) / **120** | `CHEMBL1154007`, `CHEMBL3991601` |
| **PLK4** (`CHEMBL3788`) / **TRKA** (`CHEMBL2815`) | `Kd` (Kinobeads) | **129** / **206** | `CHEMBL3991601` |
| **Aurora B** (`CHEMBL2185`) / **FGFR3** (`CHEMBL2742`) | `IC50` / `GI50` | **290–350** (`Kd 245`) / `343` | `CHEMBL1154007`, `CHEMBL4673390` |
| **NEK1/2/3**; **NEK9** | `Kd` (Kinobeads) | `>30,000`; `2,977` | `CHEMBL3991601` (NEK7 NR) |
| **Tumor Cytotoxicity** | `IC50` | **25–700 nM** | `PMID:21177375`; MDA-MB-231 `480 nM` (`AID:1736652`) |

## 4. Human Oral PK, Free-Concentration Math & Delivery
Data from Phase I (`NCT00658671`, `N=67`, `PMID:21131552`/`PMC3867298`, *Clin Cancer Res* 17(4):842–854, Table 4; fasted capsules, free-base LC-MS/MS `LLOQ 1 ng/mL`) and TNBC Phase II (`NCT01639248`, `PMID:30071865`/`PMC6090978`).

| Cohort / Day | `Tmax` (h) | `Cmax` (ng/mL / nM) | `t1/2` (h) | `AUC0-inf` (µg·h/mL) | `CL/F` (L/h) | `Vd/F` (L) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `60 mg/m²` (~104 mg/d), D1 (`n=6`) | 7.8±7.8 | 64±23 / `170` | 36.4±19.3 | 3.16±1.34 | 37.9±19.3 | 1707±520 |
| `60 mg/m²`, D28 (`n=6`) | 4.7±3.0 | 218±95 / `581` | 53.1±20.4 | 15.26±8.91 | 10.4±7.9 | 699±449 |
| `160 mg/m²` MTD (~277 mg/d), D1 (`n=8`) | 3.5±1.4 | 157±52 / `418` | 28.6±8.4 | 5.94±2.41 | 52.9±18.4 | 2021±388 |
| `160 mg/m²` MTD, D28 (`n=5`) | 4.4±2.1 | **558±222 / `1,486`** | **46.1±9.5** | **34.60±16.49** | 9.1±2.9 | 600±229 |
| `200 mg/m²` (>MTD), D28 (`n=4`) | 4.5±2.5 | 557±191 / `1,483` | 47.6±12.7 | 34.50±18.31 | 14.0±4.7 | 907±242 |
| **Metab. `ENMD-2060`**, 160 D28 | 4.8±3.3 | 95.0±34.1 / NR | **92.5±22.6** | 12.55±3.33 (`36%` parent) | N/A | N/A |
| **TNBC Ph II (`250 mg QD`)**, C2D1 | — | 441±394 / **`1,175`** | — | `ENMD-2060`: 43.3 ng/mL | — | — |

- **ADME / Delivery Gaps:** Human **absolute `%F`**, **mass-balance/UGT/SULT/CYP phenotyping**, **food effect**, and **plasma protein binding (`fu`)** are **not publicly disclosed**. PubChem luciferase assays show `CYP3A4` inactive (`AID:1645841`), `CYP2C9` inactive (`AID:1645842`), `CYP2D6` inconclusive (`21.3 µM`, `AID:1645840`), `CYP3A7` inconclusive (`20.0 µM`, `AID:1963596`). Notably, `CL/F` dropped **5.8×** (D1 `52.9` → D28 `9.1 L/h`) with **`3.55×` `Cmax` accumulation** (`3.4±1.1×` all cohorts) and longer `t1/2` (`28.6→46.1 h`), reflecting either NCA `AUC0-inf` vs `AUC0-tau` bias or time-dependent clearance saturation. **No human CSF/brain Kp,uu** exists (`PMID:31706255` used only *in silico* BBB prediction and rat GBM xenografts at `50–200 mg/kg/d`, confounded by BTB breakdown).
- **Free-Concentration Math (`Cmax,u` vs Potency):** Illustrative conversion (`ΔG = RT ln Kd`, `RT = 0.59248 kcal/mol`, uncalibrated ±2–3 kcal/mol): `-9.417 kcal/mol` → **`Kd,pred = 125 nM`** (`84–186 nM` across conformers). Bracketing `fu` at **MTD steady-state `Cmax = 1,486 nM`** (`558 ng/mL ÷ 375.48`):
  - `fu = 0.01` (`99%` bound): `Cmax,u = 14.9 nM` → `0.12× Kd,pred` vs **`FLT3` 5–8×, `VEGFR2` 0.4–1.5×, `Aurora A` 0.8–1.1×**.
  - `fu = 0.02` (`98%` bound): `Cmax,u = 29.7 nM` → `0.24× Kd,pred` vs **`FLT3` 10–16×, `VEGFR2` 0.8–3×, `Aurora A` 1.7–2.1×**.
  - `fu = 0.05` (`95%` bound): `Cmax,u = 74.3 nM` → `0.59× Kd,pred` vs **`FLT3` 25–40×, `VEGFR2` 2–7×, `Aurora A` 4–5×**.
  - `fu = 0.10` (`90%` bound): `Cmax,u = 148.6 nM` → `1.19× Kd,pred` vs **`FLT3` 50–80×, `VEGFR2` 4–15×, `Aurora A` 8–11×**.
  - Robust clinical `sVEGFR2` suppression at all doses (`60–200 mg/m²`) alongside weak skin `pHH3` response (`PMC3867298`) favors `fu ≈ 0.01–0.05`. **Zero selectivity margin exists:** engaging NLRP3 even at `125 nM` requires full toxic MTD exposure with **4–67× stronger kinase off-target blockade**.

## 5. Clinical Safety & Toxicology Matrix (8 Trials, `N = 312`)
| Trial (`NCT`, Ref) | Dose (`N`) | Key Toxicities (All-Grade / Grade 3–4) |
| :--- | :--- | :--- |
| Solid Tumors Ph I (`NCT00658671`, `PMID:21131552`) | `60–200 mg/m²` (`67`) | **HTN `55%`/`21%` G3–4** (**G4 DLT at `60 mg/m²`**); neutropenia `13%`/`7%` (`57%` at `200 mg/m²`); **AST/ALT/ALP `10%`/`4%` (`3%` G4)**; proteinuria `16%`; **CHF (`n=1`)**; `33–37%` dose reductions at MTD. |
| AML/CMML Ph I (`NCT00904787`, `PMID:27406088`) | `225–375 mg` (`27`) | **DLTs: G3 QTc prolongation, G3 syncope, G3 typhlitis, G3 fatigue** (RP2D `225 mg`). No public hERG `IC50`, positive **clinical QTc signal**. |
| Ovarian Ph II (`NCT01104675`, `PMID:22921155`) | `250–275 mg` (`64`) | Top G3/4: **hypertension, fatigue**; diarrhea frequent. |
| TNBC Ph II (`NCT01639248`, `PMID:30071865`) | `250 mg` (`41`) | **HTN `66%`/`39%` G≥3** (1 G4); **proteinuria `15%`/`7%` G≥3**; fatigue `54%`/`10%`; diarrhea `54%`; `20%` dose reductions; `12.2%` tox discontinuations. |
| OCCC Ph II (`NCT01914510`, `PMID:30108107`) | `250–275 mg` (`40`) | **G3 HTN `28%`, proteinuria `10%`, diarrhea `10%`**; SAEs: HTN (`2`), confusion (`2`), PE (`1`); **hypothyroidism `20%` (`8/40`), ↑TSH `22.5%`**, PPE `25%`. Failed primary bar. |
| STS Ph II (`NCT01719744`, `PMID:31089155`) | `275 mg` (`25`) | **HTN `68%`/`60%` G3–4** + **G3 PRES**; **ALT `48%`/`8%`**, AST `36%`/`4%`; **proteinuria `48%`**; lymphopenia `44%`; **thrombocytopenia `40%`**; `44%` dose reductions. Failed primary bar. |
| FLC Ph II (`NCT02234986`, `PMID:32154962`) | `250 mg` (`35`) | ALT `74%`, AST `69%`, hyperglycemia `49%`, HTN `46%`; SAEs: **liver failure (`1/35`)**, sepsis (`1`), seizure (`1`); `3` deaths (`2` PD, `1` PE unrelated). |
| MM Ph I (`NCT00806065`) | Oral QD (`13`) | Completed 2011; no results posted. |
| 28-d Rat/Dog Tox (`PMC3867298`) | Oral daily | GI tox; rat **LFT rise, marrow suppression, adrenal cortical changes, dental defects, femoral growth-plate dysplasia** (severe anti-VEGFR DART risk). Carcinogenicity NR. |

**Conclusion & Path Forward:** **Do NOT repurpose ENMD-2076** for NLRP3/aging (`REJECTED_CLINICAL_SAFETY`; severe VEGFR2/Aurora/FLT3 toxicity, QTc/PRES/DILI/myelosuppression, unapproved, no safe pulse schedule). Only an **academic scaffold-hopping effort** is defensible: test ENMD-2076 in **cell-free NLRP3 ATPase + SPR/TSA** (avoiding Aurora A–ASC-confounded IL-1β assays, `PMID:42706431`), and pursue redesign only if kinase hinge-binding (`FLT3`/`VEGFR2`/`AURKA`; cf. `PMID:40852972`) is abolished.