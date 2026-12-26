<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL15023 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 `pk_cmax_audit`: TRIFLUPERIDOL (`CHEMBL15023`) → 15-PGDH (`HPGD`, `P15428`)

## Executive Verdict: **`PK_SAFETY_BLOCK`** *(compounded by `PK_LOW_EXPOSURE`)*

**Trifluperidol** (`CHEMBL15023`; `15pgdh_CHEMBL15023`; docking `-9.849 kcal/mol`) is a **discontinued, high-potency first-generation butyrophenone antipsychotic** (never US FDA-approved; OpenFDA HTTP 404). It is **disqualified for chronic geroprotective repurposing targeting 15-PGDH** (`HPGD`, UniProt `P15428`, `CHEMBL1293255`) for two converging reasons:

1. **Hard safety block (`PK_SAFETY_BLOCK`)**: Antipsychotic class FDA boxed warning for **1.6–1.7× all-cause mortality** in elderly dementia (`4.5%` vs `2.6%` over ~10 weeks), with conventional agents showing **relative risk 2.20–2.24 vs atypicals** (`PMID:25752911`); potent **hERG inhibition (`Potency = 63.1 nM`, `CHEMBL1257039`)** and **in vivo QTc prolongation (`Emax = +74.7 ms`, `PMID:18262683`)**; severe CNS **D2 blockade** (EPS, tardive dyskinesia, neuroleptic malignant syndrome [`PMID:2611583`]); **Sigma-1 (`0.80–0.83 nM`)** and **CYP2D6 (`170 nM`)** off-targets; and phospholipidosis liability (`PMID:20020916`).
2. **Severe exposure deficit (`PK_LOW_EXPOSURE`)**: Using **experimental human PPB (`92.32%`, `fu = 0.0768`, `CHEMBL3301361`)** and **haloperidol** (`CHEMBL54`) analog bridging, therapeutic oral `Cmax,u` (`1–6 mg/d`; WHO DDD `2 mg/d`) is **`~0.19–0.94 nM`** (worst-case `1.88 nM` at `10 ng/mL`). At `2 ng/mL` total, **`Cmax,u/IC50 = 0.0038×`** at `100 nM` (**`53×–5,300×` too low** across `100 nM–10 μM`). Escalating to `100 nM` unbound (`533.1 ng/mL` total) puts free drug **`1.6×` above** hERG potency (`63.1 nM`), risking fatal Torsades de Pointes (TdP).

---

## 1. Chemical, Regulatory & Target Context

| Attribute | Trifluperidol (`CHEMBL15023`) | Haloperidol (`CHEMBL54`) |
| :--- | :--- | :--- |
| **Salt / Synonyms** | Base `CHEMBL15023`; HCl `CHEMBL1257039` (`R-2498`, `MCN-JR-2498`, `NSC-170978`) | Free base `CHEMBL54` |
| **External IDs** | CAS `749-13-3` (base), `2062-77-3` (HCl); PubChem CID `5567`; DrugBank `DB13552` *(not `DB00216`/eletriptan)* | Reference `4-Cl` analog |
| **ATC / WHO DDD** | `N05AD02` / **2 mg oral** | Same butyrophenone class |
| **Formula / MW** | `C22H23F4NO2` / **409.42 g/mol** | `C21H23ClFNO2` / **375.87 g/mol** |
| **SMILES** | `O=C(CCCN1CCC(O)(c2cccc(C(F)(F)F)c2)CC1)c1ccc(F)cc1` | `4-Cl` replaces `3-CF3` |
| **InChIKey** | `GPMXUUPHFNMNDH-UHFFFAOYSA-N` | — |
| **ALogP / TPSA / HBD / HBA / RotB / QED** | `4.79` / `40.54 Å²` / `1` / `3` / `6` / `0.55` (0 Ro5) | `4.43` / `40.54 Å²` / `1` / `3` / `6` / `0.76` (0 Ro5) |
| **Regulatory Status** | ChEMBL `max_phase=4.0` (*Triperidol*, *Psicoperidol*, *Trisedyl*); **OpenFDA 404 (no US label)**; no active EMA centralized SmPC; withdrawn/discontinued in UK/IE/FR/IT | Active FDA/EMA drug |

**Target context (`15-PGDH`, `HPGD`, `P15428`, `266 aa`, `CHEMBL1293255`)**: 15-PGDH inhibition restores PGE2 signaling, rejuvenates aged muscle (`PMID:33303683`, *Science* 2021), potentiates tissue regeneration (`PMID:26068857`, *Science* 2015), and promotes cartilage repair (`PMID:41308124`, *Science* 2026). Reference inhibitors are **sub-nanomolar**: `SW033291` (`CHEMBL4061483`, `Ki = 0.1 nM`; `PMID:28398755`, `PMID:36322935`; pocket `Ser138/Tyr151/Gln148`, `PMID:34641449`) and 2025 bicyclics (`IC50 = 0.05 nM`, `CHEMBL6115043` / `PMID:40104792`). **Neither `CHEMBL15023` nor `CHEMBL1257039` has any experimental assay on `CHEMBL1293255` (0 records) or published 15-PGDH inhibition.**

---

## 2. Human Dosing, PK Parameters & Analog Bridge

> **Data gap:** No FDA label, active EMA SmPC, or modern human oral PK paper reports verified `Cmax`, `AUC`, `%F`, `t1/2`, or food effect for trifluperidol (only preclinical distribution, `PMID:5536974` [1970], and HPLC methodology, `PMID:1811235` [1991]). **Human PPB is experimentally measured for trifluperidol (`CHEMBL3301361`)**; unmeasured systemic PK parameters are bridged from near-isosteric **haloperidol** (`CHEMBL54`, identical TPSA/HBD/HBA/RotB).

| Parameter | Trifluperidol (Measured / Hist.) | Haloperidol Surrogate | Source |
| :--- | :--- | :--- | :--- |
| **Oral Dose (Adult)** | Start `0.5–1 mg/d`; maint. **`1–6 mg/d`** (hist. max `8 mg/d`); tabs `0.25–2 mg`; **DDD `2 mg/d`** | Tabs `0.5–20 mg` | *Martindale*; ATC `N05AD02` |
| **Bioavailability (`%F`)** | **NR (unmeasured in humans)** | **`60–70%`** (1st-pass) | FDA/EMA Haldol compendia |
| **Food Effect** | **NR (unmeasured)** | No major label limit | Data gap |
| **PPB / `fu`** | **`92.32%` bound → `fu = 0.0768`** *(rat `89.05%`)* | `88–92%` (`fu = 0.08–0.12`) | **Exp. human eq. dialysis (`CHEMBL3301361`)** |
| **`Vd`** | **NR** (high; ALogP `4.79`, basic amine) | `14–21 L/kg` | Surrogate compendia |
| **`t1/2` / `AUC`** | **NR in humans** (slow tissue washout) | `12–38 h` (mean `~24 h`) | Surrogate compendia |
| **Metabolism (CYP/UGT)** | **CYP2D6 `Ki = 170 nM`** (`PMID:8487254`); qHTS CYP3A4 `39.8 nM` *(artifact risk)*; class N-dealkylation/keto reduction | **UGT > carbonyl red. > CYP3A4**; CYP2D6 inhibitor & polymorphism | `PMID:8487254`; `PMID:10628896` |
| **`Cmax,total`** | **NR**; est. **`1–5 ng/mL`** (`2–6 mg/d`); worst-case `10 ng/mL` | **`1–10 ng/mL`** (`0.6–3.2` 1st-ep.) | EU regulatory guidance |
| **`Cmax,u` (`MW 409.42`)** | **`0.188–0.938 nM`** (`1.876 nM` worst-case) | `0.213–2.13 nM` (`fu=0.08`) | Arithmetic below |
| **BBB Penetration** | **High** (TPSA `40.54 Å²`, HBD `1`, ALogP `4.79`); `60–80%` D2 RO | High; **AD BBB breakdown ↑ sensitivity** | `PMID:20560996`; `PMID:43065708` |

*(Secondary web summaries often misattribute haloperidol's `Vd 14–21 L/kg`, `t1/2 15–37 h`, and `%F 60–70%` to trifluperidol; here they are strictly flagged as haloperidol surrogate benchmarks.)*

---

## 3. Unbound Concentration Math & Target-Engagement Ratios

Formula (`MW = 409.42 g/mol`, **exp. `fu = 0.0768`** from `CHEMBL3301361`):
$$C_{\max,\text{total}}\text{ (nM)} = \frac{C_{\max}\text{ (ng/mL)}}{409.42} \times 1000, \qquad C_{\max,u} = C_{\max,\text{total}} \times 0.0768$$

| Scenario (Oral / Analog `Cmax`) | `Cmax,total` (nM / μM) | `Cmax,u` (nM / μM) | `/100 nM` (`%Occ`) | `/1 μM` (`%Occ`) | `/10 μM` (`%Occ`) | hERG Margin (`63.1/Cmax,u`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Low (`0.5 ng/mL`, 0.5–1 mg/d)** | `1.22` (`0.0012`) | **`0.094`** (`9.4e-5`) | `0.0009×` (`0.09%`) | `0.00009×` (`0.009%`) | `0.000009×` (`0.0009%`) | `672.8×` |
| **Low-mid (`1.0 ng/mL`, 1–2 mg/d)** | `2.44` (`0.0024`) | **`0.188`** (`1.9e-4`) | `0.0019×` (`0.19%`) | `0.00019×` (`0.019%`) | `0.000019×` (`0.0019%`) | `336.4×` |
| **WHO DDD (`2.0 ng/mL`, 2 mg/d)** | `4.88` (`0.0049`) | **`0.375`** (`3.8e-4`) | **`0.0038×` (`0.37%`)** | **`0.00038×` (`0.037%`)** | **`0.000038×` (`0.0037%`)** | `168.2×` |
| **High maint. (`5.0 ng/mL`, 5–6 mg/d)** | `12.21` (`0.0122`) | **`0.938`** (`9.4e-4`) | `0.0094×` (`0.93%`) | `0.00094×` (`0.094%`) | `0.000094×` (`0.0094%`) | `67.3×` |
| **Worst-case / PM (`10.0 ng/mL`)** | `24.42` (`0.0244`) | **`1.876`** (`1.9e-3`) | `0.0188×` (`1.84%`) | `0.00188×` (`0.187%`) | `0.000188×` (`0.0188%`) | **`33.6×`** *(borderline)* |

**Reverse math for 50% occupancy (`Cmax,u = IC50`)**: `100 nM` requires **`533.1 ng/mL`** (`1,302 nM` total — `53×–267×` psychiatric levels; unbound `100 nM` is **`1.6×` above `63.1 nM` hERG**); `1 μM` requires **`5,331 ng/mL`** (`13.0 μM`); `10 μM` requires **`53,310 ng/mL`** (`130.2 μM`). In vitro microglial anti-inflammatory concentrations (`0.2–20 μM`, `PMID:12620286`, `PMID:15591644`) lie **`>100×–10,000×` above** human `Cmax,u`.

---

## 4. Safety, Off-Targets & ClinicalTrials.gov

| Liability / Target | Verified Quantitative Evidence | Source | Aging Impact |
| :--- | :--- | :--- | :--- |
| **Elderly Mortality** | FDA Boxed Warning: **`1.6–1.7×` mortality** (`4.5%` vs `2.6%`, ~10 wks); conventional vs atypical **RR `2.20–2.24`** (`N=75,445`) | OpenFDA `068fc913-779d-44c6-9585-3aa80e751bee`; `PMID:16234500`; `PMID:25752911` | **Hard blocker** |
| **hERG (`CHEMBL240`)** | Trifluperidol HCl: **`63.1 nM`** (`CHEMBL1794573`, qHTS); haloperidol patch-clamp `26.8–32.0 nM` | `CHEMBL1257039`/`CHEMBL1201862`; `PMID:12190308`; `PMID:12729675` | **`15–17×`** vs analog IC50 (**fails Redfern `30×`**, `PMID:12667944`) |
| **In Vivo QTc (Guinea Pig)** | **`EC50 = 7.65 μmol/kg` IV** (+50 ms; *ChEMBL unit artifact `3.09e6 nM`*); **`Emax = +74.7 ms`** at `10 mg/kg IV` | `CHEMBL369`/`CHEMBL1154445`; `PMID:18262683` | Severe TdP/SCD risk |
| **Sigma-1 (`CHEMBL287`/`CHEMBL3602`)** | **`Ki = 0.83 nM`** (guinea pig, human-annotated) / **`0.80 nM`** (rat liver) | `PMID:16033255`; `PMID:19673530` | **>50% occupied at `Cmax,u ≥ 0.8 nM`** |
| **CNS D2 / EPS / NMS** | Potent D2 blocker (D2/D1=`10.0`, `PMID:21413808`; D1A `446.7 nM`); **NMS**, dystonia, TD, akathisia-suicidality, lactation | `PMID:2611583`; `PMID:4812984`; `PMID:34887662` | Chronic toxicity |
| **DMPK / Off-Targets / PL** | **CYP2D6 `170 nM`** (`PMID:8487254`); **EBP `165 nM`**; **ERG2 `0.15 nM`**; **BSEP `19.7 μM`** (`PMID:22961681`); **phospholipidosis+** (`PMID:20020916`); qHTS CYP3A4 `39.8 nM`, MAPK1 `4.0 nM`, PKM `5.0 nM` *(confounded activator+inhibitor)*, mTOR `13.1–14.7 μM`, M1 `14.1–22.4 μM` | `CHEMBL1201862`; cited PMIDs | DDI & CAD lysosomal risk |

**ClinicalTrials.gov (live v2 API):** `trifluperidol` = **`0`**, `triperidol` = **`0`**, `trisedyl` = **`0`**. For `15-PGDH` (`9` hits) / `HPGD` (`10` hits), **zero small-molecule aging interventional trials exist**; relevant studies are **`NCT07751263`** (OA/AS, `NOT_YET_RECRUITING`), **`NCT01465113`** (vitamin D/Barrett's, `COMPLETED`), **`NCT01661764`** (fish oil/polyps, `COMPLETED`), **`NCT01127867`** (DHA/menopausal, `COMPLETED`), **`NCT01425476`/`NCT01769625`** (PG inhibitors/breast cancer, `COMPLETED`), **`NCT01403103`** (`WITHDRAWN`), and **`NCT00923949`** (`TERMINATED`).

---

## 5. Verdict Rationale & Action

**`PK_SAFETY_BLOCK`.** Do **not** advance `15pgdh_CHEMBL15023` clinically or in aged rodents. Its `-9.849 kcal/mol` score lacks biochemical confirmation on `P15428`, analog-bridged `Cmax,u` (`~0.19–0.94 nM`) is **`>100×–10,000×` below** `100 nM–10 μM` potency thresholds, and exposure escalation collides immediately with **hERG/QTc TdP (`63.1 nM`, `+74.7 ms`), D2/EPS/NMS, Sigma-1/CYP2D6 off-targets, phospholipidosis, and elderly antipsychotic mortality**. Deprioritize in favor of non-CNS, non-hERG 15-PGDH inhibitors (`SW033291`, quinoxalines, 2025 bicyclics; `PMID:36322935`, `PMID:40104792`).