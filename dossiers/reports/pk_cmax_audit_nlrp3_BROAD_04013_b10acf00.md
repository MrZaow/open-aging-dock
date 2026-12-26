<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04013 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# PK / Cmax Audit: Silibinin vs. NLRP3 (`nlrp3_BROAD_04013`)

**Compound:** Silibinin — task SMILES matches **silybin A** (`CHEMBL431701`); marketed mixture `CHEMBL9509` (~1:1 silybin A/B); IV salt silibinin dihemisuccinate disodium (`CHEMBL4298011`). **Target:** NLRP3 (`UniProt:Q96P20`, 1,036 aa); consensus docking `-9.379 kcal/mol`. **Physicochem (`CHEMBL431701`/`9509`):** MW `482.44 g/mol`, ALogP `2.36`, TPSA `155.14 Å²`, HBD `5`, HBA `10`, RTB `4`, Ro5 `0`, QED `0.37`. **Verdict: `PK_LOW_EXPOSURE`.**

## 1. Executive Summary
Although **20–50%** of oral silymarin is absorbed (`PMID:32065376`, `PMID:29755356`), extensive first-pass `UGT1A1`/`1A3`/`1A8`/`1A10` glucuronidation, sulfation, and biliary efflux limit rat absolute `%F` to **`0.73%`** (`PMID:17692492`) and human parent `t1/2` to **`0.7–2.0 h`** (`PMID:19841158`, `PMID:1572758`, `PMID:7874377`). At standard **`140 mg TID (420 mg/d)` Legalon**, steady-state unconjugated `silybin A+B` median `Cmax` is **`54 ng/mL` (`111.9 nM`)** (`PMID:19841158`). With human plasma protein binding **`94.3–97.8%`** (`fu = 0.022–0.057`, midpoint **`0.04`**, `PMID:23612650`), **`Cmax,u = 4.48 nM`** (`2.46–6.38 nM`), giving `Cmax,u/IC50` of **`0.045×` (`100 nM`)**, **`0.0045×` (`1 µM`)**, and **`0.00045×` (`10 µM`)**. Even **`13 g/d` silybin-phytosome** only transiently peaks at `19.7 µM` total (`Cmax,u ≈ 788 nM` at 1 h; `48 nM` trough; prostate `~0.5 µM` total) with Gr 1–2 hyperbilirubinemia in `9/13` patients (`PMID:17077998`, `PMID:20127732`). Poor BBB properties (`TPSA 155.14 Å²`, `HBD 5`, `ABCB1` efflux) and lack of a verified sub-µM direct NLRP3 `IC50`/`Ki` justify **`PK_LOW_EXPOSURE`**.

## 2. Regulatory Status & Standard Dosing
- **US (FDA/DailyMed/openFDA):** No FDA-approved monomolecular silibinin label (`DailyMed total_elements=0`; 0 NDA/ANDA labels in openFDA). Oral products are DSHEA supplements; IV `Legalon SIL` is IND/compassionate-access only (`NCT00915681`, `PMID:22352731`).
- **EU (EMA/National):** Oral standardized `Legalon 140` / `Eurosil 85` is authorized at **`140 mg TID (420 mg/d)`** for hepatoprotection/dyspepsia (`PMID:32065376`); HMPC-style OECD 471 tests show no mutagenicity (`PMID:41534860`). IV **`Legalon SIL`** (`CHEMBL4298011`) treats *Amanita* poisoning at **`5 mg/kg` load + `20 mg/kg/d` continuous IV/24 h** (`PMID:22352731`, `PMID:18771667`).

## 3. Human PK Parameter Table (`MW=482.44 g/mol`, `fu=0.04`)
> *Caveat:* Hydrolyzed **total** assays overestimate free parent **4–40×** (`PMID:17913795`, `PMID:7924893`). Only parent drives free engagement.

| Regimen | Analyte | `Tmax` | `Cmax,tot` (`ng/mL`/`µM`) | `Cmax,u` (nM) | `AUC` (`ng·h/mL`) | `t1/2` | Notes | Ref |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| Legalon `140 mg q8h` (d7) | Parent SA (med) | ≤2h | `40`/`0.083` | `3.3` | `AUC0-8: 136` | `0.8h` | `CL/F 130 L/h` | `PMID:19841158` |
| Legalon `140 mg q8h` (d7) | Parent SA+SB (med) | ≤2h | `54`/`0.112` | **`4.5`** | `AUC0-8: 190` | `0.7h` | Conj `1,568`, `t1/2 4.4h` | `PMID:19841158` |
| Legalon `700 mg q8h` (d7) | Parent SA (med) | ≤2h | `580`/`1.20` | `48.1` | `AUC0-8: 1,550` | `1.2h` | `CL/F 75 L/h` (11×/38×) | `PMID:19841158` |
| Legalon `700 mg q8h` (d7) | Parent SA+SB (med) | ≤2h | `1,015`/`2.10` | **`84.2`** | `AUC0-8: 2,802` | `1.4h` | Conj `10,652`, `t1/2 5.5h` | `PMID:19841158` |
| Legalon 70×8 (`240 mg` SD) | Serum silibinin | NR | `180–620`/`0.37–1.29` | `14.9–51.4` | NR | NR | Bile `23–97 µM`; ur `1–2%` | `PMID:6513680` |
| Silymarin `140 mg` (ABCB1) | Silybin CC/TT | NR | `144.8`/`60.1` (`0.30`/`0.12`) | `12.0`/`4.8` | `AUCinf: 347/228` | NR | 2× higher CC vs TT | `PMID:26595166` |
| Silipide `80 mg` eq SD | Free silybin | `2.4h` | `141±31`/`0.292` | **`11.7`** | Conj ~3× free | `~2h` | Bile `11%` vs `3%` | `PMID:7874377`, `PMID:1329780` |
| SMEDDS `140 mg` SD | Plasma silybin | `0.8h` | `812.4`/`1.68` | `67.4` | `AUCinf: 677` | `1.91h` | Fasted lipid formulation | `PMID:30108644` |
| Legalon/Liverman `120 mg` | Total/hydrolyzed* | `1.8`/`0.9h` | `1,330`/`6,040` (`2.8`/`12.5`) | `110`/`501`* | `6,000`/`15,100` | NR | *Incl. conjugates | `PMID:14692709` |
| Silipide `0.36–1.44 g/d` | Plasma silibinin | NR | `145–1,930`/`0.3–4.0` | `12–160` | NR | NR | Colon `20–141 nmol/g` | `PMID:16675592` |
| Phytosome `13 g/d` (PCa) | 1h peak / trough | `~1h` | `9,504`/`19.7` (tr `1.2`) | **`788`** (tr `48`) | NR | Short | Prostate `~0.5 µM` tot | `PMID:20127732` |
| Legalon SIL IV `20 mg/kg/d` | Unconj + ester | Cont. | NR in fetched labels | High | NR | Short | Bili `0.98→2.12 mg/dL` | `PMID:22352731`, `PMID:22155914` |

Other BA benchmarks: `PMID:1572758` (~10% free, `t1/2 <1h`, total `~6h`, urine `5%`, `CLr ~30 mL/min`); `PMID:2088770` (ur `<3%`); `PMID:29273470` (`NCT02529605`, softgel `+365%/+450%` `Cmax`); `PMID:39861153` (cocrystal 16× rat `%F`). `Silipide`: `CAS 134499-06-2`.

## 4. ADME, Protein Binding, Food Effect & DDIs
- **%F & Food Effect:** Crude GI absorption is `20–50%` (`23–47%`, `PMID:29755356`), but rat absolute `%F = 0.73%` (`PMID:17692492`). No dedicated formal human high-fat fed vs fasted bioequivalence RCT with exact `Cmax`/`AUC` ratios was retrieved in PubMed/EuropePMC; lipid/phospholipid/SMEDDS matrices improve uptake 3–10× (`PMID:8149949`, `PMID:1329780`, `PMID:30108644`).
- **Protein Binding (`fu`):** Human/dog/rat/mouse ultrafiltration of `[3'-14C]silibinin hemisuccinate` (`1–100 µM`): **`94.3–97.8%` bound (`fu = 0.022–0.057`)**, RBC partitioning `<7%` (`PMID:23612650`). Binds **HSA Site I** (Trp214/Arg218, `PMID:28250272`), displacing warfarin *in vitro* (`PMID:29710546`). Rat free silibinin PPB was lower (`70.3±4.6%`, `fu = 0.297`, `PMID:17692492`) and is shown solely as sensitivity.
- **Metabolism & Disease Effect:** Major Phase II conjugation at C-7/C-20 OH via **`UGT1A1/1A3/1A8/1A10`** (preferential **silybin B**, `PMID:21524189`, `PMID:15019041`); near `Tmax`, free/sulfate/glucuronide = **`17%/28%/55%`** (`PMID:17913795`). Minor Phase I O-demethylation via **`CYP2C8`** (`PMID:17670841`). Total AUC rises **`2.4×` (HCV)**, **`3.3×` (NAFLD)**, and **`4.7×` (cirrhosis)** vs healthy `2,021 ng·h/mL` (`PMID:18566043`); cholestasis drives total AUC `>40×` free (`PMID:7924893`).
- **Transporters & DDIs:** *In vitro* inhibition: `CYP2C9` MBI `KI = 5 µM` (`PMID:15155549`), `Ki = 18–19 µM` (`PMID:10895987`); `CYP3A4` MBI `KI = 32–166 µM`, `Ki = 9–12 µM`; **`UGT1A1` `IC50 = 1.4 µM`** (SN-38 `Rgut >11`, `PMID:36343684`); **`OATP1B1/1B3/2B1`** `IC50` SA `9.7/2.7/4.5 µM`, SB `8.5/5.0/0.8 µM` (`PMID:23401473`, `PMID:16495352`). **Clinically**, standard-dose CYP DDIs are minimal: no effect on irinotecan (`PMID:16278402`, `Cmax 0.025–0.257 µM`) or CYP1A2/2C9/2D6/3A4/5 cocktail (`PMID:25028567`); `1,650 mg/d` raised midazolam AUC `+9%` and `(S)`-warfarin `+13%` (`PMID:24670388`). Intestinal P-gp inhibition raised talinolol AUC **`+36.5%`** (`PMID:19555315`).

## 5. BBB Penetration & Tissue Distribution
- **CNS Limitation:** `TPSA 155.14 Å²`, `5 HBD`, high HSA binding, and active **P-gp (`ABCB1`) efflux** (`PMID:26595166`) predict poor intact BBB penetration (`PMID:41033116`). **No verified human CSF or healthy-brain `Kp,uu` exists.** Rodent AD models require lipid nanocarriers (`5.7×` brain uptake vs free, `PMID:35850386`) or exosomes (`PMID:34579884`). Clinical `Legasil` activity in NSCLC brain metastases (`PMID:26959886`, `NCT05793489`) likely exploits disrupted blood-tumor barriers/astrocyte STAT3 and does not establish intact-BBB free exposure.
- **GI/Hepatobiliary Gradient:** Oral silibinin reaches **`20–141 µM` in colon**, **`23–97 µM` in bile**, and **`0.3–2.5 µM` in liver** vs **`~0.5 µM` total in prostate** even at `13 g/d` (`PMID:16675592`, `PMID:6513680`, `PMID:20127732`), supporting gut-restricted mechanisms (e.g., ileal HDAC2/FXR/FGF-15/19, `PMID:38839561`).

## 6. Target-Engagement Math (`Cmax,u = [Cmax,tot / 482.44] × 1,000 × fu`)

| Regimen | `Cmax,tot` (`nM`) | `Cmax,u` (`fu=0.04`) | `fu=0.022/0.057/0.297*` | `/100 nM` | `/1 µM` | `/10 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Legalon `140 q8h` (SA+SB med) | `111.9` | **`4.48`** | `2.46/6.38/33.2` | **`0.045×`** | **`0.0045×`** | **`0.00045×`** |
| Legalon `140 q8h` (SA+SB max) | `951.4` | **`38.1`** | `20.9/54.2/282.6` | `0.381×` | `0.038×` | `0.0038×` |
| Silipide `80 mg` SD (mean) | `292.3` | **`11.7`** | `6.43/16.7/86.8` | `0.117×` | `0.012×` | `0.0012×` |
| SMEDDS `140 mg` SD (mean) | `1,684` | **`67.4`** | `37.0/96.0/500.1` | `0.674×` | `0.067×` | `0.0067×` |
| Legalon `700 q8h` (SA+SB med) | `2,104` | **`84.2`** | `46.3/119.9/624.9` | `0.842×` | `0.084×` | `0.0084×` |
| Silipide `0.36–1.44 g/d` max | `4,000` | **`160`** | `88.0/228/1,188` | `1.60×` | `0.160×` | `0.016×` |
| Phytosome `13 g/d` (1h peak) | `19,700` | **`788`** | `433/1,123/5,851` | `7.88×` | `0.788×` | `0.079×` |
| Phytosome `13 g/d` (trough) | `1,200` | **`48.0`** | `26.4/68.4/356.4` | `0.480×` | `0.048×` | `0.0048×` |

*\*Rat `fu = 0.297` (`PMID:17692492`) for sensitivity only.* **NLRP3 potency reality check:** No cell-free biochemical NLRP3 `IC50`/`Ki` exists in PubMed/EuropePMC/ChEMBL. `PMID:37731666` and `PMID:37261627` cite *in silico* docking vs MCC950, while functional studies act indirectly via `NAD+/SIRT2` (`PMID:28970254`), `STING`/ferroptosis (`PMID:37473980`), `miR-223-3p` (`PMID:36764278`), or `TLR4/NF-κB` (`PMID:28350048`, `PMID:31010153`). Published cellular assays use **`5–90 µM`** (typically `30–50 µM`, `PMID:31612353`, `PMID:23316804`, `PMID:30248539`, `PMID:17230508`) — **`1,000–10,000×` above** standard `Cmax,u` and **`~40–60×` above** transient `13 g/d` `Cmax,u`.

## 7. ClinicalTrials.gov Landscape (42 silibinin/silybin; 45 w/ silymarin aging/metabolic)

| NCT ID | Status | Ph/n | Condition & Regimen |
| :--- | :--- | :--- | :--- |
| `NCT07001150` | Completed (2025) | Ph2/50 | Parkinson's (45–65 y); silymarin `140 mg TID` ×6 mo |
| `NCT07024966` | Recruiting | NA/14 | Oxidative stress; pterostilbene + silybin + NR |
| `NCT05793489` | Active, not recr. | NA/44 | Brain mets; WBRT ± silibinin `500 mg BID/QD` |
| `NCT00487721` | Completed | Ph2/12 | Prostate cancer; phytosome `13 g/d` (`PMID:20127732`) |
| `NCT00915681` | Terminated | Ph2/148 | *Amanita* failure; IV Legalon SIL `20 mg/kg/24 h` |
| `NCT01518933` | Terminated | Ph2/20 | Post-LT HCV; IV `20 mg/kg/d` ×14 d (`PMID:24673819`) |
| `NCT02006498` | Completed | Ph2/99 | NAFLD; silymarin |
| `NCT00915200` | Completed | Ph2/114 | Diabetic nephropathy; NAC + milk thistle |
| `NCT03538327` | Completed | Ph4/50 | Hypertension; silybin |
| `NCT06114719` | Completed | Ph3/160 | Post-cardiac-surgery AF; silymarin |
| `NCT03440164`/`NCT02529605` | Completed | NA/24,12 | Healthy bioavailability comparisons |

A **2025 Cochrane review** (17 MASLD RCTs, `n=2,069`, `PMID:40552569`) found low/very-low certainty efficacy (ALT `-7.21 U/L`; no mortality/QoL data) with no excess serious AEs (`Peto OR 1.55`, 95% CI `0.26–9.28`). SAMP8 aging mice showed microglial/cognitive rescue (`PMID:27276653`).

## 8. Safety Ceiling & Verdict Rationale
Chronic oral doses (`<10 g/d`) are well tolerated (`PMID:21633595`, `PMID:19841158`). Dose-limiting mild reversible **hyperbilirubinemia** (`UGT1A1` inhibition) occurs at **`13 g/d` phytosome** (`9/13` Gr 1–2, `1` Gr 3 ALT; `PMID:17077998`) and IV `20 mg/kg/d` (`PMID:22155914`); caution in advanced HCC (`PMID:23757319`). **Verdict: `PK_LOW_EXPOSURE`** — standard oral `Cmax,u` (`4.5–11.7 nM`, `t1/2 0.7–2 h`) misses even `100 nM` by `~8.5–22×` and `1–10 µM` by `~85–2,230×`, with poor intact BBB exposure. Reclassifying to `PK_PULSE_ONLY` (peripheral) requires **confirmed biochemical NLRP3 `IC50 ≤ 100 nM`** plus enabling delivery (`SMEDDS`/cocrystal, `PMID:30108644`, `PMID:39861153`); gut/hepatobiliary efficacy remains plausible locally.