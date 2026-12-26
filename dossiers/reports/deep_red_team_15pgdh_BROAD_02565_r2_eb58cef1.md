<!-- task_key=deep_red_team:15pgdh_BROAD_02565:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier (Tier 6, Round 2): Losmapimod (`BROAD_02565`) × 15-PGDH (`CHEMBL1293255`)

**Verdict: `DOWNGRADE_RISK`**  
**Compound:** Losmapimod (`CHEMBL1088752`; `GW856553`/`GW856553X`, `FTX-1821`, `GSK-AHAB`; CAS `585543-15-3`, HCl `1246654-84-1`)  
**SMILES:** `Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)(C)C)cn1` (`C22H26FN3O2`, MW `383.47`)  
**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`/`HPGD`, `CHEMBL1293255`, UniProt `P15428`)  
**Prior Round 1 Verdict:** `PROMISING_NOVEL` (docking `-9.922 kcal/mol`, MD `STABLE_EXPLICIT`, RMSD `2.23 Å`, interaction `-44.9 kcal/mol`, `max_tanimoto = 0.2987`, `QED = 0.8235`).  
**Executive Red-Team Conclusion:** Round 1 underestimated **four material translational risks**: (1) **severe primary-target & off-target kinase confounding** (`p38α` `Ki = 7.2–7.9 nM` and previously unflagged **`STK24/MST3` `Kd = 11.0 nM`**) at clinical `Cmax,u` (`11.3–26.4 nM`); (2) **rare hepatobiliary/DILI serious AE clustering** in `LATITUDE-TIMI 60` (`6/1,724` vs `1/1,752`, incl. DILI `3` vs `1`), `ReDUX4` ALT/bilirubin signals, and a **`5.4%` vs `0.8%` rash imbalance** in Phase 3 `REACH`; (3) **missing public quantitative `hERG IC50`, `ΔΔQTcF` upper CI (`NCT01756495`), and Ames data**; and (4) **method-of-use FTO crowding** on 15-PGDH aging/muscle rejuvenation (`WO2020252146A1`) despite **expired GSK composition-of-matter IP (Feb 2023)**. **Zero measured bioactivity** exists for losmapimod or any close analog on `15-PGDH`. Downgrade from `PROMISING_NOVEL` to **`DOWNGRADE_RISK`** pending gated wet-lab validation.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

* **Compound Composition-of-Matter (CoM):** Originally claimed by SmithKline Beecham / GlaxoSmithKline (`WO2003068747`, `WO2003032972`; US family `US7314881`, `US7323472`, `US8058282`). Per Fulcrum Therapeutics SEC Form 10-K filings, GSK's primary CoM patents covering losmapimod **expired on February 10, 2023** (check individual continuation PTA/terminal disclaimers prior to commercial filing).
* **Secondary Compound Method-of-Use IP (Adjacent Indications):** Fulcrum in-licensed losmapimod (2019) and holds/prosecutes method-of-use and formulation filings around **FSHD/DUX4 repression** (`US10342786`, `WO2019071144`, priority Oct 5, 2017; portfolio projected 2038–2044; FSHD program suspended after negative Phase 3 `REACH`, Sep 2024). Other third-party use filings cover glomerular disease (`US9707219`), Friedreich's ataxia (`WO2016154329`), and COVID-19 (`WO2021194991`).
* **15-PGDH Target / Aging Indication IP (FTO Watch Item — Not a Compound Block):**
  * **Stanford (`WO2020252146A1`, priority Jun 11, 2019):** *Methods of rejuvenating aged tissue by inhibiting 15-PGDH* (sarcopenia/muscle atrophy/strength restoration; complements `WO2017152044A1`/`US9918994` on PGE2/muscle regeneration and `US20240100027A1` on aged joint/OA). Note that *broad functional method claims* ("administering a 15-PGDH inhibitor to rejuvenate aged muscle") pose **indication-level FTO risk** in granted jurisdictions regardless of scaffold novelty.
  * **Case Western / Univ. Kentucky (`US9790233B2`, `WO2013158649A1`):** Covers `SW033291`-class thienopyridine/sulfoxide inhibitors and tissue-repair methods (`CHEMBL4061483`, `Ki = 0.1 nM`, `PMID:26068857`, `PMID:28398755`); structurally orthogonal to losmapimod.
* **Prior-Art Check (Losmapimod × 15-PGDH):** EuropePMC and ChEMBL returned **0 publications** and **0 patents** directly linking losmapimod to catalytic inhibition of `15-PGDH`/`HPGD`. However, losmapimod has already been tested in **elderly human skin aging** (`>65 y`, `PMID:29155150`, Vukmanovic-Stejic 2018, *J Allergy Clin Immunol*), and `p38α/β` inhibition itself is **established prior art** for rejuvenating aged muscle stem cells (Cosgrove 2014, `PMID:24531378`; Bernet 2014, `PMID:24531379`).

---

## 2. ChEMBL Close-Analog SAR, Kinase Polypharmacology & Assay-Interference Audit

* **Similarity Search (`≥ 0.70` Tanimoto, ChEMBL):** Only **7 compounds** retrieved (losmapimod + 6 close analogs at `0.72–0.78` Tanimoto): `CHEMBL1784172` (`0.78`), `CHEMBL1784173` (`0.76`), `CHEMBL5849787` (`0.75`), `CHEMBL5864316` (`0.73`), `CHEMBL1784177` (`0.72`, `MAPK14 Ki = 6.31 nM`), `CHEMBL1784176` (`0.72`).
  * **15-PGDH (`CHEMBL1293255`) coverage:** **`0/7` tested** (`sim70_on_15pgdh = []`). All bioactivity across the `426` analog records is confined to the **`p38α`/`p38β` ATP-binding pocket** (Aston 2009, `PMID:19772287`/`CHEMBL1781916`; Goldstein 2010, `PMID:19950901`/`CHEMBL1156258`).
  * **Scaffold distance to canonical 15-PGDH ligands:** `max_tanimoto = 0.2987`. Benchmark `SW033291` (`CHEMBL4061483`) exhibits `Ki = 0.1 nM` / `IC50 = 1.23–2.53 nM` (`PMID:28398755`, `CHEMBL4049436`).
* **Missed ChEMBL Off-Target Liabilities (369 total `CHEMBL1088752` records; Klaeger 2017 Kinobeads, `PMID:29191878`, `CHEMBL3991601`):**
  * `MAPK14` (`p38α`, `CHEMBL260`): `Ki = 7.2–7.94 nM` (`pChEMBL 8.10–8.14`), `Kd = 9.0 nM`; whole-blood LPS-TNFα `IC50 = 25.12 nM`; ATP-competitive `Ki = 63.1 nM` (`CHEMBL1781916`).
  * **`STK24` (`MST3`, `CHEMBL5082`): `Kd = 11.0 nM` (`pChEMBL 7.96`)** — **equipotent with p38α!** (Round 1 claimed "no major ChEMBL alert" and missed this Ste20/Hippo-adjacent kinase regulating apoptosis, axonal/cytoskeletal remodeling, and renal ion transport).
  * `MAPK11` (`p38β`, `CHEMBL3961`): `Ki = 25.12 nM`, `Kd = 29.0 nM`.
  * `MAPKAPK2` (`MK2`, `CHEMBL2208`): `Kd = 27.0 nM` (`pChEMBL 7.57`; note Kinobeads likely co-captures `p38α:MK2` endogenous complex, warranting isolated biochemical check).
  * Weak secondary hits (`>100×` above `p38α`): `ACSL5` (`CHEMBL4105818`, `Kd = 1,690 nM`), `BUB1` (`CHEMBL1772932`, `Kd = 1,921 nM`).
  * CYP direct inhibition (`CHEMBL1781916`): `CYP1A2/2C19/2D6/3A4 IC50 ≥ 79.4 µM`; `CYP2C9 IC50 = 31.6 µM` — **low reversible DDI risk**.
* **Physicochemical, Structural Alerts & Assay-Interference Risk:**
  * ChEMBL props (`CHEMBL1088752`): `ALogP = 3.86`, measured `LogD7.4 = 3.5` (`CHEMBL3301361`), `TPSA = 71.09 Å²`, `HBD = 2`, `HBA = 3`, `RTB = 5`, `Ro5 = 0`, `aromatic rings = 2`, `Fsp3 = 9/22 (0.41)`.
  * **ChEMBL structural alerts API:** `[]` (0 alerts). Manual med-chem inspection: **no canonical PAINS** (no rhodanine, Michael acceptor, catechol, quinone, nitro, or free aniline). Two minor liabilities: (a) **cyclopropylamide** undergoes primary metabolic hydrolysis (to inactive metabolite `GSK198602` per GSK ADME summaries; `<2%` excreted unchanged), and cyclopropylamides warrant routine **GSH/dansyl-GSH trapping** to exclude trace CYP ring-opening bioactivation; (b) **moderate lipophilicity (`LogD7.4 = 3.5`)** creates **colloidal aggregation / fluorescence-quenching risk** in NAD(P)H-coupled `15-PGDH` assays above ~`10–30 µM` unless `0.01%` Triton X-100/Tween-20 and orthogonal LC-MS/SPR/DSF readouts are used.
* **Binding-Site Plausibility (`P15428`):** Reported docking contacts (`SER138`, `GLN148`, `LEU139`, `MET143`, `PRO183`, `GLY184`, `PHE185`, `MET213`, `THR246`, `NAD302`) overlap the canonical UniProt `P15428` substrate/NAD+ pocket (`SER138`, `GLN148`, `151–155`, `186–188`), making the pose **physically testable** — though catalytic proton-acceptor `TYR151` and `LYS155` are absent from the close-contact list.

---

## 3. Clinical PK, Unbound `Cmax,u` Math & Selectivity Trap

* **Clinical PK (Oral):**
  * **FSHD Phase 1 (`PMID:33931884`, Mellion 2021, `15 mg` PO):** `Cmax = 85.0 ± 16.7 ng/mL` *(note: abstract prints unit typo `ng*h/mL` for `Cmax`)*, `AUC0–12 = 410 ± 50.3 ng·h/mL` (`Cav = 34.2 ng/mL`), `tmax ~3.5 h`, dose-proportional from `7.5 mg` to `15 mg` BID; **muscle tissue `[total]`:** `42.1 ± 10.5 ng/g` (`7.5 mg`, `~110 nM`) and `97.2 ± 22.4 ng/g` (`15 mg`, `~254 nM`), plasma:muscle ratio `~0.67–1.0`.
  * **PopPK (`PMID:23254770`, Yang 2013):** `CL/F = 31.2 L/h` (male) vs `24.6 L/h` (female); minor age/weight/sex effects; `t1/2 ~7.9–10 h` (literature summaries; IV bioavailability `F ~62%`, HV single `15 mg Cmax ~45.9 ng/mL`, `AUC0–∞ ~528 ng·h/L`, consistent with `NCT01039961`, primary PMID unindexed in EuropePMC).
  * **Plasma Protein Binding (PPB) Sensitivity Band:** `94.9%` HSA (`fu = 0.051`, `CHEMBL1781916`, primary conservative value matching clinical literature quoting `~95%`) vs `88.11%` whole human plasma equilibrium dialysis (`fu = 0.119`, `CHEMBL3301361`, AstraZeneca DMPK). Rat brain:plasma ratio `BPR = 0.1` (`CHEMBL1781916`, low CNS penetration).
  * **In vitro clearance (`CHEMBL3301361`):** Human hepatocytes `CLint = 3.8 µL/min/10⁶ cells`, HLM `6.92 mL/min/g` (low-to-moderate hepatic extraction).

| Regimen / Scenario | `Cmax` Total (ng/mL) | `Cmax` Total (nM) | `fu` (Source) | **`Cmax,u` (nM)** | `Cmax,u / p38α Ki` (`7.2 nM`) | `Cmax,u / STK24 Kd` (`11 nM`) | `Cmax,u / p38β Ki` (`25.1 nM`) | Req. `15-PGDH IC50` (50% / 90% occ.) | Occ. if `15-PGDH IC50` = `10` / `100` / `1,000 nM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **15 mg PO FSHD** (`PMID:33931884`) | `85.0` | `221.7` | `0.051` (HSA) | **`11.3`** | `1.57×` | `1.03×` | `0.45×` | `11.3` / `1.26 nM` | `53.1%` / `10.2%` / `1.1%` |
| **15 mg PO FSHD** (`CHEMBL3301361` `fu`) | `85.0` | `221.7` | `0.119` (AZ ED) | **`26.4`** | `3.66×` | `2.40×` | `1.05×` | `26.4` / `2.93 nM` | `72.5%` / `20.9%` / `2.6%` |
| **15 mg PO BID `Cav`** (`AUC0–12 = 410`) | `34.2` | `89.1` | `0.051` (HSA) | **`4.54`** | `0.63×` | `0.41×` | `0.18×` | `4.54` / `0.50 nM` | `31.2%` / `4.3%` / `0.5%` |
| **7.5 mg PO** (~dose-prop. `LATITUDE`) | `42.5` | `110.8` | `0.051` (HSA) | **`5.65`** | `0.79×` | `0.51×` | `0.23×` | `5.65` / `0.63 nM` | `36.1%` / `5.3%` / `0.6%` |

**Free-Concentration Takeaway:** To meaningfully engage `15-PGDH` at tolerated clinical exposures (`Cav,u = 4.5–10.6 nM`, `Cmax,u = 11.3–26.4 nM`), losmapimod would require **single-digit nM biochemical potency** (`IC50 ≤ 1–11 nM`), approaching ultra-potent `SW033291` (`Ki = 0.1 nM`) — an extraordinarily rare outcome for an unoptimized docking hit (`Tanimoto 0.30`). Moreover, **every dose capable of engaging `15-PGDH` simultaneously saturates `p38α` and `STK24`**. Worse, `p38α` regulates `COX-2`/monocyte `PGE2` production, creating a risk of **mechanistic feedback antagonism** (suppressing `PGE2` synthesis while putatively blocking `PGE2` degradation) and making **in vivo target deconvolution impossible** without a `p38`-sparing analog or genetic `Hpgd` rescue.

---

## 4. Clinical Safety, Toxicology & Efficacy Precedent

* **Repeat-Dose Phase 2/3 Clinical Safety (`ClinicalTrials.gov` v2 verified):**
  * **`LATITUDE-TIMI 60` (`NCT02145468`, `PMID:27043082`, 2016; `7.5 mg` BID × 12 wks, `n = 3,503`):** Primary MACE endpoint **failed** (`8.1%` vs `7.0%`, HR `1.16`, 95% CI `0.91–1.47`, `p = 0.24`); SAEs `16.0%` vs `14.2%`. **Serious hepatobiliary injury cluster (numerical imbalance):** `DILI` **`3/1,724` vs `1/1,752`**, `Hepatic failure` **`1` vs `0`**, `Hepatic necrosis` **`1` vs `0`**, `Hepatotoxicity` **`1` vs `0`** (composite **`6/1,724 [0.35%]` vs `1/1,752 [0.06%]`**; ALT SAE `1` vs `2`). **Cardiac SAEs:** `QT prolonged` `1/1,724` vs `0/1,752`; `Torsades` `1` vs `1`; `VT` `7` vs `5`; `VF` `7` vs `5` (post-MI background noise, not definitive QT risk). **Infections:** `Pneumonia` SAE `16/1,724` vs `12/1,752`; `UTI` `5` vs `3`.
  * **`REACH` Phase 3 FSHD (`NCT05397470`, `PMID:41649965`, 2026; `15 mg` BID × 48 wks, `n = 260`):** Primary endpoint **failed** (`ΔRSA +0.013` vs `+0.010`, LS diff `+0.003`, 95% CI `-0.014` to `+0.020`, `p = 0.7501`); Part B chemistry/ECG clinically significant events = `0`. **Rash:** **`7/130 (5.4%)` vs `1/130 (0.8%)`** (classic `p38` class signal; `~6.7×` imbalance). SAEs: `5/130` vs `8/130` (incl. `Pneumonia` `1` vs `0`, `Urosepsis` `1` vs `0`). Program **terminated**.
  * **`ReDUX4` Phase 2b FSHD (`NCT04003974`, `PMID:38631764`, 2024; `15 mg` BID × 48 wks, `n = 80`):** Primary `DUX4` endpoint failed (`p = 0.56`). Notably, `CT.gov` non-serious AEs showed **`ALT increased` `2/40` vs `0/40`**, **`Blood bilirubin increased` `1/40` vs `0/40`**, **`Yellow skin` `2/40` vs `0/40`**, **`Rash` `2/40` vs `0/40`**, `Pruritus` `1` vs `0`.
  * **Other Terminated/Negative Trials:** `FSGS` (`NCT02000440`, `PMID:32775822`: `0/17` responders, terminated); `COVID-19` (`NCT04511819`: terminated, SAEs `4/22` vs `0/26`).
* **AMES / hERG / TQT Data Gaps:** Formal thorough QT trial **`NCT01756495`** (`n = 56`, moxifloxacin `400 mg` positive control, `7.5 mg` BID & `20 mg` QD) completed in 2013 **without posted results on CT.gov or an indexed EuropePMC paper**. Quantitative `hERG IC50`, `ΔΔQTcF` upper 90% CI, and primary Ames/genotoxicity study reports are **absent from public ChEMBL/EuropePMC records** — corporate summaries describe them as favorable, but independent experimental verification is mandatory before repurposing.
* **Chronic vs Pulse Dosing Feasibility:** Daily chronic `15 mg` BID dosing in healthy older adults faces poor **benefit-risk** (`5.4%` rash, idiosyncratic DILI watch, mild infection signal, systemic `p38α/STK24` suppression). **Intermittent/pulse regimens** (leveraging `t1/2 ~7.9–10 h` and transient MuSC/immune modulation, `PMID:29155150`) are strongly preferred if direct `15-PGDH` engagement is ever proven.

---

## 5. Structured FTO & Liability Matrix

| Dimension | Status / Evidence | Quantitative Metric / Citation | Risk Level |
| :--- | :--- | :--- | :---: |
| **Compound CoM IP** | GSK core patents expired Feb 10, 2023 | `WO2003068747`, `US7314881`/`US8058282`, SEC 10-K | **LOW–MOD** *(verify PTAs)* |
| **Adjacent Use IP** | Fulcrum FSHD/DUX4 active; renal/COVID filings | `US10342786`, `WO2019071144`, `US9707219` | **LOW** *(non-FSHD)* |
| **15-PGDH / Aging IP** | Broad Stanford rejuvenation claims | `WO2020252146A1` (pri. Jun 2019); `US9790233B2` | **MOD–HIGH** *(FTO opinion)* |
| **Direct `15-PGDH` Data** | Unvalidated docking/MD only | `0/7` analogs tested (`CHEMBL1293255`); `Tanimoto 0.30` | **HIGH** |
| **Primary-Target Confounding** | `p38α`/`p38β` saturated at `Cmax,u` | `p38α Ki 7.2 nM` vs `Cmax,u 11.3–26.4 nM` (`PMID:33931884`) | **HIGH** |
| **Kinome Off-Target (`STK24`)** | Missed in R1; equipotent to `p38α` | `STK24 Kd = 11.0 nM`, `MK2 Kd = 27 nM` (`PMID:29191878`) | **HIGH** |
| **DILI / Hepatobiliary** | Rare SAE cluster + Ph2 ALT/bilirubin | `LATITUDE` `6/1,724` vs `1/1,752` (`DILI 3 vs 1`); `ReDUX4 ALT 2/40` | **MODERATE** |
| **Rash / Cutaneous** | Classic `p38` class AE | `REACH` `7/130 (5.4%)` vs `1/130 (0.8%)` (`NCT05397470`) | **MODERATE** |
| **QT / hERG / AMES** | `NCT01756495` completed, unposted | No public `hERG IC50` / `ΔΔQTcF` CI / Ames dataset | **MOD** *(data gap)* |
| **CYP DDI / Reactive Met.** | Clean CYPs; amide hydrolysis dominant | `CYP3A4/2D6/2C19/1A2 ≥79 µM`; cyclopropylamide GSH check | **LOW** |
| **Clinical Repurposing Track** | Multiple late-stage efficacy failures | `LATITUDE` HR `1.16` (`p=0.24`), `REACH` `p=0.75` (`PMID:41649965`) | **HIGH** *(class/indication)* |

---

## 6. Recommended De-Risking / Gate Criteria (Go / No-Go)

1. **Orthogonal `15-PGDH` Biochemical & Biophysical Gate:** Test purified human `15-PGDH` (`P15428`) ± `0.01%` Triton X-100 (LC-MS PGE2→15-keto-PGE2 readout, **NOT** solely NADH fluorescence) + SPR/DSF alongside `SW033291` positive control. **Go threshold:** reproducible **`IC50 ≤ 10 nM`** (otherwise `Cmax,u`-matched occupancy is `<50%` and confounded).
2. **Selectivity / Target-Deconvolution Counter-Screen:** Measure `MAPK14`, `MAPK11`, **`STK24` (`MST3`)**, and `MAPKAPK2` in parallel; confirm cellular `PGE2` stabilization in `HPGD`-WT vs `HPGD`-KO cells (to exclude `p38α`-driven `COX-2`/`PGE2` feedback).
3. **ADME / Safety Gap Closure:** Confirm `hERG IC50` (>30 µM), Ames/micronucleus negativity, cyclopropylamide GSH-trapping (reactive metabolite screen), and retrieve `NCT01756495` `ΔΔQTcF` upper 90% CI (`<10 ms`) before any in vivo study.
4. **FTO Counsel & Regimen:** Obtain jurisdiction-specific claim-chart clearance on Stanford `WO2020252146A1` / `US9918994` for aging/sarcopenia indications; evaluate **pulse dosing** only if Gate 1–2 pass. If `15-PGDH IC50 > 50 nM`, **re-prioritize** as a pure `p38α/STK24` anti-inflammaging tool rather than a `15-PGDH` repurposing hit.