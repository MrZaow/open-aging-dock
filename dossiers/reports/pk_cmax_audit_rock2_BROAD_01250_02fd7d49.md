<!-- task_key=pk_cmax_audit:rock2_BROAD_01250 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 PK & Safety Audit: Crenolanib (`BROAD_01250` / `CHEMBL2105728`) vs ROCK2

**Candidate:** `rock2_BROAD_01250` | **Target:** ROCK2 (`UniProt:O75116`, `CHEMBL2973`) | **Salt:** Besylate (`CP-868,596-26`, `CHEMBL2146086`)  
**SMILES:** `CC1(COc2ccc3c(c2)ncn3-c2ccc3cccc(N4CCC(N)CC4)c3n2)COC1` (exact `CHEMBL2105728` match; InChIKey `DYNHJHQFHQTFTP-UHFFFAOYSA-N`)  
**Prior:** Docking `-9.834 kcal/mol` (`STABLE_BINDER`) | **Status:** Phase 3 (unapproved) | **Verdict:** **`PK_SAFETY_BLOCK`** *(+ `PK_LOW_EXPOSURE` vs ROCK2)*

## 1. Executive Summary
Crenolanib (`CP-868,596`, `ARO-002`) is an **unapproved investigational type I FLT3/PDGFR TKI** (OpenFDA `drugsfda`/`label` = 404; no EMA/DailyMed label; ChEMBL `max_phase=3`, `warnings=[]`). Two Phase 3 AML trials (`NCT03258931`, `NCT03250338`) completed primary endpoints in April 2026 with no posted results.

**Verdict `PK_SAFETY_BLOCK`:**
1. **ROCK2 docking false positive / >730× exposure deficit:** At adult `100 mg PO BID` + food (Day 15 mean `Cmax,total ~1,000 nM` / `443.6 ng/mL`; `fu=0.041`), **`Cmax,u = 41.0 nM` (`0.041 µM`)**, giving `Cmax,u/IC50` = `0.41` (`100 nM`), `0.041` (`1 µM`), `0.0041` (`10 µM`). Native-lysate **Kinobeads (`CHEMBL3991601`; `PMID:29191878`) measure ROCK2 `Kd > 30,000 nM`** and ROCK1 `Kd > 30,000 nM` → **`Cmax,u/Kd < 0.0014` (`<0.14%` occupancy)**.
2. **Chronic-disqualifying toxicities:** Gr 3/4 hepatotoxicity (ALT/GGT/AST), severe GI AEs (nausea `57–88%`, vomiting `46–88%`, diarrhea `38–66%`), myelosuppression/lymphopenia, peripheral edema (`17–41%`), and arrhythmia/pancreatitis signals preclude chronic geroprotective dosing or escalation.
3. **Saturating off-target polypharmacology at `41 nM` unbound:** **SIK3 (`Kd 2 nM`, `20.5×`)**, **TRKA (`8 nM`, `5.1×`)**, **PDGFRA (`IC50 10 nM`, `4.1×`)**, **SIK2 (`16 nM`, `2.6×`)**, **FLT3 (`18 nM`, `2.3×`)**, **MARK4 (`25 nM`, `1.6×`)**, **NQO2 (`40 nM`, `1.0×`)**, plus PDGFR-independent mitotic disruption (`PMID:31235865`).

## 2. Physicochemical Identity & PK Parameter Table
Freebase `C26H29N5O2`, **MW `443.55 Da`** (besylate `601.73 Da`), `ALogP 3.92`, `TPSA 78.43 Å²`, `HBD 1`, `HBA 7`, `RotB 5`, `Ro5=0`, `QED 0.50` (`CHEMBL2105728`). CAS omitted (PubChem 429; CAS API 401).

| Parameter | Human Value / Range | Source |
| :--- | :--- | :--- |
| Oral Dose (Adult) | `100 mg BID` w/ food (Ph1 RP2D); **`100 mg TID`** (`300 mg/d`, Ph2/3 AML/GIST; reductions to `80`/`60 mg TID`); `140 mg BID` (`NCT01243346`) | `PMID:19738123`, `PMID:38324741`, `NCT02847429` |
| Oral Dose (Pediatric) | **`170 mg/m² QD`** w/ food (MTD; `100–220 mg/m²`). Crushed = whole tab (`AUC P=0.93`, `Cmax P=0.66`) | `PMID:34993482` (`NCT01393912`) |
| Bioavailability (`%F`) | **NR** (no human IV data; apparent `CL/F`, `V/F` only) | `PMID:35212779` |
| Food Effect | Uncoated w/ food improves GI tolerability (MTD `200 mg QD` fasted vs NR at `100 mg BID` fed), increases PK variability | `PMID:19738123` |
| Acid-Reducer DDI | H2RA/PPI co-use: **`CL/F` ↓2×** (`58.8→26.1 L/h`, `p<0.0001`), `V1/F` ↓1.7× (`p=0.018`) → **~2× `AUC`, ~1.8× `Cmax`** | `PMID:35212779`* |
| Absorption (`Tmax`/`Tlag`/`ka`) | `Tmax = 4 h` (`1–8 h`); PopPK `Tlag = 0.525 h`, `ka = 0.191 /h` (↓ w/ age, `p<0.0001`) | `PMID:34993482`, `PMID:35212779` |
| Metabolism / Excretion | **CYP3A** primary (*in vitro*, cited); HLM `CLint = 26.79 mL/min/kg`, `t1/2 = 30.27 min`; piperidin-4-amine lability (99%). UGT/CYP2D6/2C & mass-balance **NR** | `PMID:35212779`, `PMID:41246990` |
| `CL/F` & `V/F` | Adult AML `CL/F ~60 L/h` (`10.7–592`); Ped PopPK (`1 m²`): `CL/F=41 L/h` (`β_BSA=1.03`), `V1/F=54.3 L`, `Q/F=3.84 L/h`, `V2/F=412 L` | `PMID:35212779` |
| Protein Binding (`fu`) | **`fu = 0.041` (`4.1%` unbound; `95.9%` bound)** — *conservative quantitative value* | `PMID:34993482`† |
| Terminal `t1/2` | Adult Ph1: **`12.3–18.5 h`** (`14 ± 4.2 h`); Adult AML: **`6.8 h`** (`6–9 h`); Ped median: **`7.1 h`** (`2.2–18.8 h`) | `PMID:35212779`, `PMID:38324741`, `PMID:34993482` |
| Steady-State `AUC` | Adult `280 mg QD` `AUC0–72h = 25,928 h·nM` (CV `92%`); Ped `170 mg/m² QD` D28 `AUC0–24h = 24,522 h·nM` (mean `20,725`, `9,476–68,508`) | `PMID:35212779`, `PMID:34993482` |
| Adult `Cmax` (`100 mg BID` fed) | D1: `225 ng/mL` (**`507.3 nM`**, `Cmax,u=20.8 nM`); **D15: `~1,000 nM`** (`443.6 ng/mL`, **`Cmax,u=41.0 nM`**) | `PMID:25597754` |
| Ped MTD `Cmax` (D28) | `170 mg/m² QD`: median **`2,010 nM`** (`891.5 ng/mL`, `1,300–4,210 nM`) → **`Cmax,u = 82.4 nM`** (`53.3–172.6`) | `PMID:34993482` |
| BBB / CSF | **ABCB1 (P-gp) substrate** (`3.6–6.9×` resistance, reversed by PSC-833); not ABCG2/ABCC1. Human CSF (~19 h, n=2): `9.15` & `13.6 nM`; paired serum `546 nM` → **`CSF:serum=0.025`**, **`CSF:unbound=0.61`** (murine HGG tumor ECF `~63%` unbound) | `PMID:25597754`, `PMID:34993482`, `PMID:23644495` |

*\*`PMID:35212779` cites `pKa ~9.8` calling crenolanib a "weak acid," inconsistent with the basic piperidin-4-amine (`pKa ~9.8` is its conjugate acid); weak CYP3A4 inhibition by ranitidine/omeprazole/pantoprazole or formulation effects may contribute.*  
*†Discrepancy: `PMID:25597754` and `PMID:41228209` qualitatively state "little/minimal PPB" without data, contradicting quantitative `fu=0.041` (`PMID:34993482`). `fu=0.041` aligns with `ALogP 3.92`, `V2/F=412 L`, and `CSF:serum 0.025` (`0.025/0.041 = 0.61 ≈` murine `0.63`). Adult `100 mg TID` AML `Cmax` lies in the inaccessible `PMID:38324741` supplement.*

## 3. Free-Concentration Arithmetic & ROCK2 Target Engagement
Formula: `nM = ng/mL × 1000 / 443.55`; **`Cmax,u = Cmax,total × 0.041`**.

| Regimen | `Cmax,tot` (ng/mL / nM) | `Cmax,u` (nM / µM) | `/100 nM` | `/1 µM` | `/10 µM` | `/ROCK2 Kd (>30 µM)` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Adult `100 mg BID` fed, D1 | `225.0` / `507.3` | `20.80` / `0.0208` | `0.208` | `0.0208` | `0.00208` | `<0.00069` |
| **Adult `100 mg BID` fed, D15** | `443.6` / `1,000.0` | **`41.00`** / `0.0410` | **`0.410`** | **`0.0410`** | **`0.00410`** | **`<0.00137`** |
| Ped `100 mg/m² QD` whole, D28 | `332.7` / `750.0` | `30.75` / `0.0308` | `0.307` | `0.0307` | `0.00308` | `<0.00103` |
| Ped `130 mg/m² QD`, D28 | `492.3` / `1,110.0` | `45.51` / `0.0455` | `0.455` | `0.0455` | `0.00455` | `<0.00152` |
| **Ped MTD `170 mg/m² QD`, D28** | `891.5` / `2,010.0` | **`82.41`** / `0.0824` | **`0.824`** | **`0.0824`** | **`0.00824`** | **`<0.00275`** |
| Ped `170 mg/m²` upper range | `1,867.3` / `4,210.0` | `172.61` / `0.1726` | `1.726` | `0.1726` | `0.01726` | `<0.00575` |
| Ped `220 mg/m²` (>MTD), D28 | `1,006.9` / `2,270.0` | `93.07` / `0.0931` | `0.931` | `0.0931` | `0.00931` | `<0.00310` |
| *Sensitivity: Adult D15, `fu=1.0`* | `443.6` / `1,000.0` | `1,000.0` / `1.000` | `10.0` | `1.00` | `0.100` | `<0.0333` |

**CNS caveat:** At `Kp,uu,CSF = 0.61` (tumor-disrupted DIPG BBB), estimated unbound CSF peaks are `~25.0 nM` (adult D15) and `~50.3 nM` (ped MTD). Active **ABCB1/P-gp efflux** (`PMID:25597754`) likely lowers healthy intact-BBB exposure further.

**Kinobeads Off-Target Selectivity at Adult D15 `Cmax,u = 41.0 nM` (`CHEMBL3991601`; `PMID:29191878`):**

| Target (`ChEMBL ID`) | Potency | `Cmax,u / Potency` | Implication |
| :--- | :--- | :--- | :--- |
| **ROCK2 (`CHEMBL2973`)** / ROCK1 (`CHEMBL3231`) | **`Kd > 30,000 nM`** | **`<0.0014`** | Inactive; docking false positive |
| SIK3 (`CHEMBL6149`) | `Kd = 2.0 nM` | `20.5×` | Major metabolic/bone/immune off-target |
| TRKA / NTRK1 (`CHEMBL2815`) | `Kd = 8.0 nM` | `5.1×` | Neurotrophin/CNS liability |
| PDGFRA (`CHEMBL2007`, `CHEMBL5365465`) | `IC50 = 10.0 nM` | `4.1×` | Primary; GI PDGFRα+ loss (`PMID:41474471`) |
| SIK2 (`CHEMBL5699`) / FLT3 (`CHEMBL1974`) | `Kd = 16` / `18 nM` | `2.6×` / `2.3×` | Cytokine / hematopoietic impact |
| MARK4 (`CHEMBL5754`) / NQO2 (`CHEMBL3959`) | `Kd = 25` / `40 nM` | `1.6×` / `1.0×` | Microtubule / oxidoreductase binding |
| MEK5 (`CHEMBL4948`) / PDGFRB (`CHEMBL1913`) / CDK2 (`CHEMBL301`) | `Kd = 41` / `106` / `128 nM` | `1.0×` / `0.39×` / `0.32×` | Proliferative / vascular off-targets |

## 4. ClinicalTrials.gov Aging Audit & Safety Liabilities
**Trials (23 returned for `crenolanib OR CP-868,596`):** **0 aging, longevity, frailty, neurodegeneration, IPF, SSc, or PAH trials.** Excluding non-crenolanib cross-hits (`NCT04477291` CG-806; `NCT02829840` ponatinib), all are oncology:
- **Ph3:** `NCT03258931` (ND AML vs midostaurin, `n=214`, completed `2026-04-06`, no results), `NCT03250338` (R/R AML, `n=106`, completed `2026-04-03`, no results), `NCT02847429` (D842V GIST, `n=120`, `UNKNOWN`), `NCT02298166` (terminated).
- **Ph2/1:** `NCT02400255` (post-HSCT maintenance, `n=30`), `NCT01657682` (R/R AML, `n=56`), `NCT02283177` (ND AML + 7+3, `n=44`, `PMID:38324741`), `NCT01243346` (GIST), `NCT02626364` (rGBM), `NCT01229644` (glioma, terminated), `NCT00949624` (solid tumors, `PMID:19738123`/`20959830`), `NCT01393912` (DIPG, `PMID:34993482`), `NCT02270788`, `NCT03193918`, `NCT03620318`. Preclinical SSc skin/heart antifibrotic efficacy (`15 mg/kg i.p.`, `PMID:28433542`) acts via **PDGFRα**, not ROCK2; mesothelioma `15 mg/kg i.p.` was negative (`PMID:41126112`).

**Posted/Published Toxicity Signals Blocking Chronic Use:**
- **`NCT02400255` (adult maintenance monotherapy, `n=30`):** SAEs **`14/30 (47%)`** (anemia 3, pyrexia 3, AFib 1, ALT↑ 1, diarrhea/vomiting 1 ea, biliary dyskinesia 1); other AEs: **nausea `18/30 (60%)`**, **vomiting `14/30 (47%)`**, **diarrhea `14/30 (47%)`**, **ALT↑ `6/30 (20%)`**, **AST↑ `3/30 (10%)`**, edema (5 peripheral, 3 periorbital, 3 localised, 2 face), rash (3 rash, 6 maculopapular), sinus bradycardia (`2/30`).
- **`NCT01657682` (R/R monotherapy, `n=56`):** SAEs **`52/56 (93%)`**; nausea **`44/56 (79%)`**, diarrhea **`32/56 (57%)`**, vomiting **`28/56 (50%)`**, GI hemorrhage (5 SAE/6 other), edema peripheral **`22/56 (39%)`**, AFib (`4`), cardiac arrest (`1`), QTc prolonged (`1/56`; `PMID:43090963`), pancreatitis (`1`), hepatobiliary transaminase/bilirubin elevations.
- **`PMID:34993482` (pediatric DIPG, Table 1) & `PMID:19738123` (adult Ph1):** DLTs = Gr 3/4 **ALT/GGT/AST**, amylase, **neutropenia**, hematuria, insomnia, nausea/vomiting; Gr 3/4 liver enzymes in **`28%`** (stratum A) / **`17%`** (B); Gr 3/4 lymphopenia **`67–100%`**. Non-kinase/mitotic toxicity: mitochondrial hits (SHMT2, SLC25A11, HIGD1A; `PMID:30942519`) and PDGFR-independent mitotic/nuclear aberrations (`PMID:31235865`).

## 5. Final Verdict: **`PK_SAFETY_BLOCK`** *(+ `PK_LOW_EXPOSURE`)*
Hard-reject crenolanib for ROCK2 geroprotection. Orthogonal Kinobeads data (`CHEMBL3991601`, `PMID:29191878`) refutes ROCK2 engagement (**`Kd > 30 µM`**, `Cmax,u/Kd < 0.0014` at adult `Cmax,u = 41.0 nM`; assumed-potency ratios `0.41`/`0.041`/`0.0041` at `0.1/1/10 µM`). Closing a >730× gap is impossible: oncology doses already elicit hepatotoxic/myelosuppressive/GI DLTs, mitotic toxicity, and saturating off-target inhibition of SIK3 (`2 nM`), TRKA (`8 nM`), PDGFRA (`10 nM`), SIK2 (`16 nM`), and FLT3 (`18 nM`), with zero regulatory approvals and zero aging trials.