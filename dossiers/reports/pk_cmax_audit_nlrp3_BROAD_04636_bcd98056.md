<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04636 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 `pk_cmax_audit`: Vorapaxar (`nlrp3_BROAD_04636`)

**Verdict: `PK_SAFETY_BLOCK`** *(Secondary flag: `PK_LOW_EXPOSURE` — dual-blocked)*

> **Executive Summary:** Approved **2.08 mg vorapaxar** (2.5 mg sulfate) PO QD (`%F ~100%`) yields steady-state total `Cmax` = **0.11 µM (110 nM, 54.2 ng/mL)**, but extreme plasma protein binding (**99.82–99.9%**, `fu = 0.0010–0.0018`) leaves unbound `Cmax,u` = **0.11–0.20 nM** (**0.34–0.41 nM** w/ active M20)—**505–909× below 100 nM**, **5,051–9,091× below 1 µM**, and **50,505–90,909× below 10 µM**. Escalation to engage cytosolic NLRP3 (`Q96P20`) is **blocked** by an FDA Boxed Warning for fatal bleeding/ICH, 4-week platelet offset with **no reversal agent**, elevated geriatric bleeding (`>71 yr`: 7.0% vs 5.1%), EU withdrawal (2017), and US NDA discontinuation.

## 1. Identity & Target Context

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **Codes / Brand** | Vorapaxar (`SCH 530348`, `MK-5348`; Zontivity) | DailyMed `f2abe3ed-ed3d-4215-a489-b18341ce85bc` |
| **ChEMBL / MW** | `CHEMBL493982` (`C29H33FN2O4`, **492.59 Da**); salt `CHEMBL2107386` (**590.67 Da**) | ChEMBL; FDA §11 |
| **InChIKey** | `ZBGXUVOIWDMMJE-QHNZEKIYSA-N` (base); `NQRYCIGCIAWEIC-CKLVGUEFSA-N` (salt) | ChEMBL |
| **PhysChem** | `ALogP 5.63`, `TPSA 77.52 Å²`, `HBD 1`, `HBA 5`, `RTB 5`, Ro5 viol. `1` | ChEMBL |
| **Primary Target** | PAR-1/`F2R` (`P25116`, `CHEMBL3974`): `Ki 1.1, 8.1, 13.0 nM`; `IC50 25, 47 nM` | `CHEMBL1150318`; `PMID:18447380` |
| **Audited Target** | NLRP3 (`Q96P20`, `CHEMBL1741208`): **0/258 curated assays**; docking `-9.659 kcal/mol` | UniProt; ChEMBL |
| **Marketing Status** | FDA `NDA204886` (`2014-05-08`, **Discontinued**); EU MA `2015-01-19` (**withdrawn `2017-06-23`**) | Drugs@FDA; EMA EPAR |

## 2. Human Clinical PK Parameters

| Parameter | Verified Value | Notes / Conditions | Source |
| :--- | :--- | :--- | :--- |
| **Oral Regimen** | **2.08 mg** base QD (eq. **2.5 mg** sulfate) | w/ aspirin and/or clopidogrel; ±food; no monotherapy data | DailyMed §2.1–2.2 |
| **Loading (studied)** | 10–40 mg SD (TRACER: 40 mg load) | Not approved; >80% TRAP inhibition in 1 h | `PMID:21935705`; SumR |
| **Bioavailability (`%F`)** | **~100%** (microdose P07045) | Rat `33%`, monkey `86%` (SN 03329) | ClinPharmR p.6,16; PharmR T14 |
| **`Tmax` / Permeability** | **1 h** (1–2 h); M20 `4 h` | Caco-2 `Papp,A→B 27.9–34.0×10⁻⁶ cm/s` | DailyMed §12.3; PharmR p.62 |
| **Food / pH Effect** | High-fat: `Cmax ↓21%`, `AUC0-72h ↓3%`, `Tmax +45 min` | Fed/fasted GMR `79.1%`/`96.9%`; Gaviscon `↓38%`/`↓11%`; PPI `↓15%`/`↓10%` | `PMID:27121935`; ClinPharmR T3 |
| **SD `Cmax` (2.5 mg)** | **23.4 ng/mL** (20.7–26.4) = **47.5 nM** | Fasted; `AUC0-72h 314 ng·h/mL` (284–348) | `PMID:27121935` |
| **SD `Cmax` (10/40 mg)** | 10 mg: **77.4–98.2 ng/mL** (`157–199 nM`); 40 mg: **206–279 ng/mL** (`418–566 nM`) | ESRD study (10 mg); hepatic study (40 mg, `AUCtf 14,200–18,200 ng·h/mL`) | `PMID:22315147`; `PMID:22527342` |
| **SS Total `Cmax` (QD)** | **0.11 µM (110 nM) = 54.2 ng/mL** | Day 21+; `5–6×` accum. (`4.7–6.4×`); PopPK `AUC0-τ ~1,300 ng·h/mL` (`Dose/CL = 945`) | ClinPharmR p.14–15,28 |
| **Protein Binding** | **99.9%** (`fu=0.0010`, 03359); **99.82–99.84%** (`fu=0.0016–0.0018`, PK005) | Label `≥99%`; HSA `99.1–99.2%` (4% HSA); **M20**: `99.01–99.21%` (`fu=0.0079–0.0099`) | PharmR T15, p.45–46 |
| **B/P Ratio / `Vd`** | **B/P = 0.60**; `Vd = 379–424 L` (PopPK `Vd/F = 634 L`) | `≤11.1%` RBC, `<1%` platelet partitioning | DailyMed §12.3; ClinPharmR p.14,16 |
| **`CL/F` / `t1/2`** | `CL/F = 2.2 L/h`; `t1/2,eff = 3–4 d`; **`t1/2,term = 8 d` (5–13 d)** | SS by Day 21; M20 formation rate-limited | DailyMed §12.3; ClinPharmR p.14 |
| **M20 (`SCH 2046273`)** | **~20%** of parent AUC (8–31% range) | Monohydroxy (`MW 508.59`, `m/z 509`); equipotent PAR-1 (`EC50 3.4` vs `4.5 nM`) | ClinPharmR p.9; `CHEMBL3542381` |
| **Metabolism / Excretion** | **CYP3A4** (→ inactive M19, `CHEMBL498785`) & **CYP3A4/2J2** (→ M20) | 6-wk `[14C]`: **83.5%** (**58.4% feces, 25.1% urine**); `<2%` parent feces, **0% urine** | `PMID:20926621`; ClinPharmR T4 |
| **DDIs / Transporters** | **Ketoconazole**: `AUC 196%`, `Cmax 193%`. **Rifampin**: `AUC 45.5%`, `Cmax 61.4%` | **Not P-gp substrate**; inhibits P-gp (`IC50 1.2 µM`, gut: digoxin `Cmax +50%`), BCRP (`2.5 µM`), OAT3 (`2.2 µM`), CYP2C8 (`1.5 µM`) | `PMID:23426761`; PharmR p.13; ClinPharmR p.27–29 |
| **Special Populations** | ESRD `AUC 98%`, `Cmax 76%`; hepatic no rise; `>65 y`: `AUC +41%`, `Cmax +29%`; `<60 kg`: `AUC +33%` (med. `+48–49%`) | Avoid strong CYP3A mod., severe hepatic impairment (variceal bleed), `<60 kg` | `PMID:22315147`; `PMID:22527342`; `PMID:27121783`; ClinPharmR p.22–23 |

## 3. BBB & Tissue Distribution

- **Human CNS:** No CSF or `Kp,uu,brain` data exist in NDA 204886 or PubMed.
- **Adult Rat QWBA (`SN 03342`, 3 mg/kg PO `[14C]-SCH 530348`, PharmR Table 16, p.47):**
  - **Brain:** `149 ng-eq/g` (2 h) & `163 ng-eq/g` (8 h) vs Blood `239` & `232` → **`Brain/Blood = 0.62` (2 h), `0.70` (8 h)**; BQL by 24 h.
  - **Spinal cord:** `147` (2 h, `0.62×`) & `164` (8 h, `0.71×`); BQL by 24 h.
  - **Peripheral / non-BBB (8 h ng-eq/g):** Liver `1,910` (2 h `3,110`), Spleen `2,320`, Adrenal `3,130`, Pituitary `2,240` (24 h `4,010`; `555` at 168 h), Myocardium `1,170`, Kidney `1,600`, Lung `1,190`; **melanin retention** in eye/skin to 168 h.
- **Placental / Fetal Brain (`DM27226`, GD18 rat, 5 mg/kg PO, PharmR Table 17):** Fetal brain `Cmax = 719 ng-eq/g` vs maternal blood `874` (`ratio 0.82`) and fetal blood `593` (`ratio 1.21`).
- **Caveat:** Although non-P-gp lipophilicity (`ALogP 5.63`) allows passive permeation, QWBA reflects **total radioactivity** (parent + metabolites/lipid binding); `fu,p = 0.001–0.0018` severely limits free brain levels. EAE benefit (`PMID:26285165`) reflects endothelial/BBB stabilization (ZO-1, MMP-9), not proven microglial NLRP3 engagement.

## 4. Unbound Concentration Math (`Cmax,u = Cmax,total × fu`) vs IC50

Using `MW = 492.59` (parent) and `508.59` (M20). Steady-state **2.08 mg QD**: `Cmax,total = 0.11 µM (110 nM, 54.2 ng/mL)`.

| Moiety / Scenario | `Cmax,total` | `fu` (Source) | **`Cmax,u`** | `/ 100 nM` | `/ 1 µM` | `/ 10 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent SS** | `110 nM` | `0.0010` (`99.9%`, 03359) | **`0.110 nM`** (`0.00011 µM`) | `0.00110` (`909×↓`) | `0.000110` (`9,091×↓`) | `0.000011` (`90,909×↓`) |
| **Parent SS** | `110 nM` | `0.0016–0.0018` (PK005) | **`0.176–0.198 nM`** | `0.00176–0.00198` (`505–568×↓`) | `0.000176–0.000198` | `0.000018–0.000020` |
| **Label Floor** | `110 nM` | `≤0.01` (`≥99%`, SPL) | **`≤1.10 nM`** | `≤0.0110` (`≥91×↓`) | `≤0.00110` | `≤0.00011` |
| **M20 (~20%)** | `21.3 nM` | `0.0079–0.0099` (PK005) | **`0.168–0.211 nM`** | `0.00168–0.00211` | `0.000168–0.000211` | `0.000017–0.000021` |
| **Parent + M20** | `131.3 nM` | PK005 respective `fu` | **`0.344–0.409 nM`** | `0.00344–0.00409` (`244–291×↓`) | `0.000344–0.000409` | `0.000034–0.000041` |
| **+ Ketoconazole** | `212.3 nM` | `0.0010–0.0018` | **`0.212–0.382 nM`** | `0.00212–0.00382` | `0.000212–0.000382` | `0.000021–0.000038` |
| **40 mg SD Load** | `418–566 nM` | `0.0010–0.0018` | **`0.418–1.020 nM`** *(floor `≤5.3`)* | `0.0042–0.0102` | `0.00042–0.00102` | `0.000042–0.000102` |

Vorapaxar achieves PAR-1 efficacy (`EC50 ~1–5 ng/mL` total, `4.5 nM` Ca²⁺ efflux) at `0.11–0.20 nM` free **only** via near-irreversible occlusion of PAR-1's extracellular pocket (`2.2 Å` structure, `PMID:23222541`). Without sub-nM slow-off-rate NLRP3 binding, reaching `100 nM` free requires **`~1,050–1,890 mg/day`** (`505–909×` approved dose)—pharmacologically incompatible with survival. *(FDA PharmR p.37 cites `5.3 nM` at 40 mg using the `fu=0.01` floor, overstating measured free levels ~5–10×.)*

## 5. Clinical Trials, Inflammaging Context & Safety Blockers

| NCT ID | Phase / Status (`n`) | Key Finding |
| :--- | :--- | :--- |
| `NCT00526474` | Ph3 COMPLETED (`26,449`) | **TRA 2°P** (`PMID:22443427`): MACE `HR 0.87`; mod/severe bleed `4.2% vs 2.5%` (`HR 1.66`); ICH `1.0% vs 0.5%`; prior stroke ICH **`2.5% vs 1.0%` (`HR 2.52`, `PMID:23396280`)**. |
| `NCT00527943` | Ph3 **TERMINATED** (`12,944`) | **TRACER** (`PMID:22077816`): DSMB stop; **ICH `1.1% vs 0.2%` (`HR 3.39`, p<0.001)**. |
| `NCT02875028` | Ph4 COMPLETED (`16`) | **Human endotoxemia** (`PMID:29864779`, 10–20 mg): cut LPS TNF-α `-66%`, IL-6 `-50%`, CRP `-23%`, PAI-1 (`PMID:31291665`). |
| `NCT02394730` | Ph1/2 COMPLETED (`65`) | **ADVICE HIV** (`PMID:30257802`, 2.5 mg QD 12 wk): **null** D-dimer (`-0.02 log10`, p=0.56); 25 bleeds (1 severe). |
| `NCT02548650` | Ph4 COMPLETED (`66`) | Add-on antiplatelet in DM vs non-DM. |
| `NCT00684515` | Ph2 COMPLETED (`90`) | Japanese cerebral infarction safety. |
| `NCT00617123` | Ph3 COMPLETED (`258`) | Ocular safety (rat retinal vacuolation follow-up). |
| `NCT00132912` | Ph2 COMPLETED (`1,030`) | Non-emergent PCI (`TRA-PCI`). |
| `NCT02545933` / `NCT03207451` / `NCT02475837` / `NCT02975583` | Ph2–4 (`130`/`81`/`17`/`0`) | Prasugrel/ticagrelor; thrombin gen.; AV fistula; PAD graft (**WITHDRAWN**). |

**Aging/NLRP3 Links:** Preclinical benefits reflect **upstream PAR-1 blockade**—hepatocyte senescence/NASH (`PMID:37036206`), kidney fibrosis (`PMID:33078834`), ApoE-KO inflammation (`PMID:34944024`), indirect PAR1–NLRP3–IL-1β axis (`PMID:42815856`), and off-target FOXO1/HMOX1 ferroptosis (`PMID:41005298`). Clinically, `2.08 mg QD` did **not** alter hs-CRP, P-selectin, or sCD40L (DailyMed §12.2) nor D-dimer (`NCT02394730`).

**Why `PK_SAFETY_BLOCK`:**
1. **FDA Boxed Warning (`EFO:0011062`):** Contraindicated in stroke/TIA/ICH/active bleeding; GUSTO mod/severe bleed `HR 1.55` (`3.7% vs 2.4%` non-stroke/TIA; DailyMed T1); TRACER stopped for ICH (`HR 3.39`).
2. **No Reversal / 4-Week Offset:** `50%` platelet inhibition persists 4 wk post-stop; neither dialysis nor platelet transfusion reliably reverses overdose (DailyMed §5.1, §10).
3. **Aging/Frailty Risk:** Age `>71 yr` GUSTO mod/severe bleed reached **`7.0% vs 5.1%`** placebo (FDA SumR T5); `<60 kg` had `HR 1.87` bleeding & `HR 1.28` MACE (ClinPharmR p.23).
4. **Endothelial & Post-Market Risk:** Orthosteric blockade disrupts cytoprotective APC–PAR1 signaling, causing nM endothelial injury (`PMID:25587041`); openFDA FAERS (`214` reports, `93` serious: GI hemorrhage `17`, epistaxis `11`, death `8`) & `PMID:41686764` confirm bleeding dominance.
5. **Preclinical Toxicity:** Rat retinal vacuolation, phospholipidosis (`≥10 mg/kg/d`, 6-mo), and F1 memory deficit (`4×` NOAEL margin; PharmR p.182; SumR p.2); carcinogenicity negative (`9–30×` AUC).

**Recommendation:** Deprioritize vorapaxar for chronic NLRP3/aging repurposing; pursue hemostasis-sparing biased PAR-1 modulators (e.g., parmodulins) or direct NLRP3 inhibitors.