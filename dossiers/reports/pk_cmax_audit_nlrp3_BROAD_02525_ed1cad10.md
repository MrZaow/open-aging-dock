<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02525 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 PK & Safety Audit: Linifanib (`BROAD_02525`) vs. NLRP3

**Mol:** Linifanib (`ABT-869`, `A-741439`, `AL-39324`, `RG-3635`) | **Target:** NLRP3 (`UniProt:Q96P20`, 1,036 aa)  
**Prior:** Docking `-9.291 kcal/mol`, MD `STABLE_BINDER` | **Verdict:** **`PK_SAFETY_BLOCK`**

> **Executive Summary:** Linifanib is an **investigational (unapproved)** oral VEGFR/PDGFR/CSF1R/FLT3 TKI whose Phase 3 HCC trial (`NCT01009593`) failed OS with worse toxicity than sorafenib (`P<0.001`). At the max tolerable dose (`0.25 mg/kg` or `17.5 mg` PO QD), steady-state unbound peak exposure is **`Cmax,u = 11.1–13.1 nM`** (`fu = 0.010`) — **9×–900× below** `0.1–10 µM` assumed NLRP3 `IC50`s — yet saturates on-target RTKs (`1.4–17.7× Kd`) and drives prohibitive toxicity (G3/4 HTN `25–40%`, SAEs `53.3%`). Chronic systemic repurposing for NLRP3 aging indications is blocked.

## 1. Identity & Regulatory Status

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| IDs | **`CHEMBL223360`** *(not meta-isomer `CHEMBL5186441`)*; `CHEBI:91435`, `KEGG:D09635`, `UNII:CO93X137CW` | ChEMBL/ChEBI/KEGG/GINAS |
| InChIKey / MW | `MPVGZUGXCQEXTM-UHFFFAOYSA-N` / `C21H18FN5O`, **`375.41 g/mol`** | ChEMBL / KEGG |
| Properties | `ALogP 4.90`, `TPSA 95.83 Å²`, `HBD 4`, `HBA 3`, `RTB 3`, 4 arom. rings, `QED 0.41`, Ro5 `0` | ChEMBL |
| Label Status | **Not FDA/EMA-approved; no DailyMed label** (`openFDA label` & `Drugs@FDA`: 404; `max_phase 3.0`) | openFDA / ChEMBL |
| FAERS | 32 reports (hepatic encephalopathy n=4, ascites n=4, fatigue n=3, nausea n=3, acute hepatic failure n=1) | openFDA FAERS |

## 2. Dosing Regimens & Quantitative PK Parameter Table

- **RP2D / MTD:** `0.25 mg/kg PO QD` fasted (`~15–17.5 mg/d`); **MTD `0.30 mg/kg QD`** (DLTs: G3 HTN, proteinuria; `PMID:19720910`).
- **Phase 3 (`NCT01009593`):** **`17.5 mg PO QD`** fixed dose (`PMID:24094464`, `n=266` exposure-safety modeling; `PMID:25488963`).
- **Combos / AML:** `7.5–12.5 mg QD` w/ chemo (`PMID:25559798`, `PMID:25066269`, `PMID:24807459`); AML `15 mg` alone / `10 mg` + cytarabine (`PMID:22280537`).

| Parameter | Value | Condition / Species / Notes | Source |
| :--- | :--- | :--- | :--- |
| **Human `%F`** | **Not disclosed** | No IV arm; `[14C]` AME (`NCT01286974`) stopped at `n=3` | CT.gov |
| **Animal `%F`** | Mouse `100%`, Dog `47%`, Rat `27%`, Monkey `10.6%` | `10/2.5/5/2.5 mg/kg` PO; poorly soluble (ASD `4×` cryst.) | `CHEMBL1142982` (`PMID:17343372`); `PMID:32470638` |
| **Food effect** | **`Cmax −40%`**, `AUC∞` negl.; popPK **`−14% F`** | Crossover Ph1 (`NCT00733187`, `n=34`); popPK (`n=1,010`) | `PMID:24810181`; `PMID:24307488` |
| **Diurnal / Form.** | PM: **`−27% F`**, DN `Cmax 64%` of AM; soln `2×` rate | PM 2-h fast vs AM 10-h fast; solution vs tablet | `PMID:24810181`; `PMID:24307488` |
| **`Tmax`** | `2.20 ± 0.45 h` (SS); `~3 h` (popPK) | `1.65–2.94 h` across JP/Asian/Cauc cohorts | `PMID:22382879`; `PMID:24094464` |
| **`Cmax,tot` (SD)** | `0.305 ± 0.068 µg/mL` (`812.4 nM`) | `0.25 mg/kg` D1; DN `Cmax`: JP `0.019`, Cauc `0.018`, Asian `0.020` | `PMID:22382879` (`PMC3362725`) |
| **`Cmax,tot` (SS)** | **`0.418 ± 0.055 µg/mL` (`1,113.4 nM`)** | `0.25 mg/kg` D15 (`n=5`, `64 kg`); linear `0.10–0.25 mg/kg` | `PMID:22382879` (`PMC3362725`) |
| **`Cmax,tot` (17.5 mg)** | **`~0.490 µg/mL` (`~1,305 nM`)** est. | DN `Cmax,ss 0.028 µg/mL/mg`; Cauc `0.018×1.46×17.5 = 460 ng/mL` | Derived (`PMID:22382879`) |
| **`AUC24,ss`** | **`5.46 ± 1.16 µg·h/mL` (`14.54 µM·h`)** | `R = 1.46 ± 0.23` (`~1.5×` D1 `3.78`); `17.5 mg` est. `6.48` | `PMID:22382879`; `PMID:19720910` |
| **PPB / `fu`** | **Human `99.0%` / `fu = 0.010`** | Mouse `98.2%`, Rat `99.1%`, Monkey `96.8%`; BSA Site II | `CHEMBL1142982`; `PMID:28419132` |
| **`Cmax,u` (SS)** | **`11.13 nM` (`0.0111 µM`)** (`17.5 mg`: `~13.05 nM`) | `AUC24,u = 145.4 nM·h`; `17.5 mg` `Cavg,u = 7.19 nM` | Calculated (Sec. 3) |
| **`CL/F` & `t1/2`** | `CL/F = 2.7 ± 1.2 L/h`; **`t1/2 = 18.4 ± 5.7 h`** | Eff. `t1/2 = 15 h` (`R≈1.5`); popPK `~1 d`; animal `Vdss 1.1–2.7 L/kg` | `PMID:19720910`; `PMID:22382879` |
| **Metab. / Excr.** | Acid metab. **`A-849529`**; **`<15%` renal** | `91%` intact 6 h (hepatocytes); CYP/UGT `f_m` unpublished | `PMID:16969771`; `PMID:17066370` |
| **Covariates** | Female `−25% CL/F`; CRC `+41% CL/F`; AML `−43% F` | HCC `+63% Vd`, RCC `+86% Vd` (`n=1,010` popPK) | `PMID:24307488` |
| **BBB / CNS** | **No human CSF or `Kp,uu,brain`** | `TPSA 95.8 Å²`, **`HBD 4`** disfavor intact BBB; glioma `Ktrans −75%` = leaky vessels | ChEMBL; `PMID:22080168` |

**DDI & PPB Notes:** Ketoconazole (`NCT01114191`, `n=12`) and rifampin (`NCT01401933`, `n=14`) DDI studies are *Completed* with **no posted results**. Murine efficacy threshold (`0.08 µg/mL = 213.1 nM`; `PMID:16648571`) × mouse `fu 0.018` = **`3.84 nM` free** (matches KDR cell `IC50 4 nM`), and FLT3 whole-blood `IC50 ~100 nM` vs cell `4–6 nM` (`PMID:17209055`) independently validate `~99%` PPB.

## 3. Unbound Concentration Math & NLRP3 Engagement Ratios

`MW = 375.41 g/mol`, human `fu = 0.010`:

$$C_{\text{max,tot}}\,(\text{nM}) = \frac{C_{\text{max,tot}}\,(\text{ng/mL})}{375.41} \times 1000, \quad C_{\text{max,u}} = C_{\text{max,tot}} \times f_u$$

- **0.25 mg/kg SS (`PMID:22382879`):** `(418/375.41)×1000 = 1,113.45 nM` → **`Cmax,u = 11.13 nM`** (`fu 0.009–0.032`: `10.02–35.63 nM`).
- **17.5 mg SS est.:** `0.028×17.5 = 490 ng/mL = 1,305.2 nM` → **`Cmax,u = 13.05 nM`**; `Cavg,ss = 17.5/(2.7×24) = 0.270 µg/mL = 719.4 nM` → **`Cavg,u = 7.19 nM`**.
- **Fed / PM:** Fed (`−40%`) → `~6.7 nM` (`~7.8 nM` at `17.5 mg`); PM (`64%`) → `~7.1 nM`.

| Regimen (PO QD) | `Cmax,tot` (ng/mL / nM) | `Cmax,u` (nM) | `/100 nM` | `/1 µM` | `/10 µM` | `AUC24` (`µg·h/mL`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `0.05 mg/kg` (`~2.4 mg`) | `128` / `341.0` | `3.41` | `0.0341` | `0.00341` | `0.000341` | `1.92` |
| `0.10 mg/kg` (`~5.7 mg`) | `186` / `495.5` | `4.95` | `0.0495` | `0.00495` | `0.000495` | `2.82` |
| `0.20 mg/kg` (`~11.6 mg`) | `390` / `1,038.9` | `10.39` | `0.1039` | `0.01039` | `0.001039` | `5.63` |
| `12.5 mg` (+chemo)* | `320` / `852.4` | `8.52` | `0.0852` | `0.00852` | `0.000852` | `4.29` |
| **`0.25 mg/kg` SS (RP2D)** | **`418` / `1,113.4`** | **`11.13`** | **`0.1113`** | **`0.01113`** | **`0.001113`** | **`5.46`** |
| **`17.5 mg` fixed (est.)** | **`~490` / `~1,305`** | **`~13.05`** | **`~0.1305`** | **`~0.01305`** | **`~0.001305`** | **`~6.48`** |

*`PMID:24807459`; weight cohorts: `PMID:22382879`. Peak occupancy `C/(C+IC50)` at `11.13 nM`: **`10.0%` (`100 nM`)**, **`1.1%` (`1 µM`)**, **`0.11%` (`10 µM`)** (`~9×` escalation, `~150 mg/d`, needed just to reach `100 nM`).*

## 4. Kinase Selectivity & Off-Target Safety Window

In a 442-kinase panel (`CHEMBL1908390`, `PMID:22037378`), 30 kinases bind at `Kd ≤ 100 nM`. At `Cmax,u = 11.13 nM`:

| Target (`ChEMBL`) | Potency | `Cmax,u/Kd` | Safety / NLRP3 Role |
| :--- | :--- | :--- | :--- |
| `FLT3` (`CHEMBL1974`) | `Kd 0.63 nM` (`ITD 8.8`) | **`17.7×`** | Myelosuppression / cytopenias |
| `PDGFRβ` (`CHEMBL1913`) | `Kd 1.9 nM` (cell `2`) | **`5.9×`** | Edema, fatigue, pericyte loss |
| `KIT` (`CHEMBL1936`) | `Kd 2.0 nM` (`IC50 16`) | **`5.6×`** | Hematologic / GI toxicity |
| `CSF1R` (`CHEMBL1844`) | `Kd 3.4 nM` (`Ki 3`; cell `7`) | **`3.3×`** | Macrophage/microglial depletion, LFTs |
| `VEGFR1/2` (`FLT1`/`KDR`) | `Kd 7.5 / 8.1 nM` (cell `4`) | **`1.4–2.8×`** | **DLT hypertension & proteinuria** |
| **`NEK7`** (`CHEMBL4849`) | **`Kd > 10,000 nM`** (`PMID:18183025`) | **`<0.0011×`** | NLRP3 licensing kinase **spared** |
| **NLRP3** (`UniProt:Q96P20`) | **No exp. `IC50`/`Ki`** | **N/A** | `PMID:36672493` is bioinformatics only |

Preclinically, linifanib inhibits **RIPK1** / necroptosis (`PMID:36765040`, `PMID:37115711`, `PMID:41197454`), drives STAT3-linked adipocyte browning (`PMID:30708100`), and carries an ocular/AMD code `AL-39324` (`PMID:20210371`). None establish direct NLRP3 potency or rescue systemic toxicity.

## 5. ClinicalTrials.gov Portfolio & Safety

Across **19 linifanib trials** (**`0`** in aging, longevity, neurodegeneration, arthritis, colitis, sepsis, or NLRP3):

| `NCT` ID | Ph | Status (`n`) | Indication / Dose | Safety / PK Outcome |
| :--- | :--- | :--- | :--- | :--- |
| **`NCT01009593`** | 3 | **TERM.** (`1,035`) | HCC vs sorafenib (`17.5 mg`) | Failed OS (`9.1 vs 9.8 mo`, HR `1.046`); G3/4 AEs, SAEs, D/C **worse (`P<0.001`)** (`PMID:25488963`) |
| **`NCT00486538`** | 2 | Comp. (`53`) | RCC (`0.25 mg/kg`) | Diarrhea `74%`, fatigue `74%`, HTN `66%`; **G3/4 HTN `40%`** (`PMID:22078932`) |
| **`NCT00517920`** | 2 | Comp. (`44`) | HCC (`0.25 mg/kg`) | Diarrhea `55%`, fatigue `52%`; **G3/4 HTN `25%`**, fatigue `14%` (`PMID:22833179`) |
| **`NCT00517790`** | 2 | Comp. (`139`*) | NSCLC (`0.10`/`0.25 mg/kg`) | Fatigue `42%`, HTN `37%`, PPE `24%`, proteinuria `22%`; G3/4 HTN `14%` (`PMID:21597387`) |
| **`NCT01365910`** | 2 | **TERM.** (`30`) | KRAS-CRC (`17.5 mg`) | **SAEs `16/30` (`53.3%`)** (GI perf./bleed, AKI, hepatic fail., thromb.); HTN `67%` (`PMID:28353122`) |
| **`NCT00718380`** | 1 | Comp. (`18`) | Solid (`0.05–0.25 mg/kg`) | **HTN `94%`**, AST `72%`, neutropenia `61%`, proteinuria `56%`, PPE `50%` (`PMID:22382879`) |
| **`NCT00733187`** | 1 | Comp. (`34`) | Food/diurnal (`0.25 mg/kg`) | Fed `Cmax −40%`; PM `64%`; G3/4 fatigue `24%`, HTN `21%`, PPE `15%` (`PMID:24810181`) |
| `NCT01114191`, `NCT01401933` | 1 | Comp. (`12`/`14`) | Keto / Rifampin DDI | No results posted |
| `NCT01286974`, `NCT01506934` | 1 | Term. (`3`/`14`) | `[14C]` AME / Form. BA | Sponsor decision; human `%F` unresolved |
| `NCT03481842` | 1/2 | Withdr. (`0`) | Endometriosis suppository | Only non-oncology trial (w/ axitinib + afatinib) |

*Other Ph1/2 oncology trials (`NCT00716534`, `NCT00707889`, `NCT00645177`, `NCT01225302`, `NCT01381341`, `NCT01413893`, `NCT00754104`): non-aging; `NCT00517790` lists 140 on CT.gov (`139` in `PMID:21597387`). QTc study (`PMID:24241212`, `n=24`): max upper 95% CI ΔΔQTcF `4.3 ms` (`<10 ms`), confirming toxicity is on-target RTK-mediated (`PMID:19255283`).*

## 6. Verdict: **`PK_SAFETY_BLOCK`**

1. **Chronic safety wall:** Exposure-coupled VEGFR2/PDGFRβ/FLT3/CSF1R toxicity causes `25–40%` G3/4 HTN, `53.3%` SAEs (`NCT01365910`), and worse Phase 3 safety vs sorafenib (`P<0.001`) — untenable for chronic aging/NLRP3 use.
2. **Free-exposure shortfall:** `Cmax,u = 11.1–13.1 nM` is **`9×` below `100 nM`, `~77–90×` below `1 µM`, `~766–898×` below `10 µM`**; escalating to `~150 mg–15 g/d` hits the `0.3 mg/kg/d` MTD wall.
3. **Unresolved gaps & BBB:** `HBD 4`/`TPSA 95.8 Å²` disfavor intact-BBB entry; human `%F`, CYP3A4 DDI, and experimental NLRP3 `IC50`/`Ki` are absent. **Deprioritize linifanib** for systemic NLRP3 repurposing.