<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03129 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK Audit: Obatoclax (`15pgdh_BROAD_03129`)

**Verdict:** `PK_SAFETY_BLOCK` *(co-failure: severe `PK_LOW_EXPOSURE`, IV-only non-oral route, unvalidated target potency)*
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH, `HPGD`, UniProt `P15428`, 266 aa, `CHEMBL1293255`)
**Candidate:** Obatoclax (`GX15-070`; mesylate `GX15-070MS` / `CEP-41601`) | Consensus Docking: `-9.905 kcal/mol`

## 1. Compound & Target Identity

| Field | Obatoclax (Free Base) | Obatoclax Mesylate (Clinical Salt) |
| :--- | :--- | :--- |
| IDs | `CHEMBL408194` (alt `CHEMBL4525540`); `CID 11404337`; CAS `803712-67-6` | `CHEMBL2107358` (alt `CHEMBL4777255`); `CID 16681698`; CAS `803712-79-0` |
| Formula / MW | `C20H19N3O` / `317.39 g/mol` (PubChem `317.4`) | `C21H23N3O4S` / `413.50 g/mol` (PubChem `413.5`) |
| InChIKey | `CVCLJVVBHYOXDC-IAZSKANUSA-N` | `ZVAGBRFUYHSUHA-LZOXOEDVSA-N` |
| Properties | `XLogP 3.3`, `ALogP 4.49`, measured `LogD7.4 2.55` (`CHEMBL3301361`), `TPSA 49.4` Å² (ChEMBL `53.17`), HBD `2`, HBA `2-3`, RotB `2-3`, QED `0.73` | Same free base + mesylate (`TPSA 112` Å² salt entry) |
| Status | Max Phase `3.0`, `oral=false`, `first_approval=null` | Phase 3 WITHDRAWN (`NCT01563601`, N=0, Business Decision) |

**15-PGDH Potency Gap:** Zero ChEMBL bioactivities exist for `CHEMBL408194`, `CHEMBL4525540`, `CHEMBL4777255`, or `CHEMBL2107358` on `CHEMBL1293255` (15-PGDH), and zero EuropePMC publications report experimental 15-PGDH inhibition by obatoclax. Benchmark inhibitor **SW033291** (`CHEMBL4061483`) shows `Ki=0.1 nM` (`pChEMBL=10.00`) and `IC50=0.76-2.2 nM` (`CHEMBL4049436`, `PMID:28398755`, `CHEMBL5726509`; tissue repair `PMID:26068857`; aged-muscle rejuvenation `PMID:33303683`).

## 2. Regulatory Status, Formulation, %F & Clinical Dosing

- **Labels:** No FDA, DailyMed (`0` SPLs), or EMA label; OpenFDA `drug/label.json` returned `404`.
- **Route & Excipients:** Exclusively **IV infusion** as `GX15-070MS` formulated with **PEG 300 and polysorbate 20** (allergy excluded in `PMID:20538761`). Antihistamine/corticosteroid premedication was required in some cohorts after grade 3 hypersensitivity (`PMID:23515850`).
- **Oral Bioavailability (`%F`) & Food Effect:** **N/A / undisclosed.** No oral clinical formulation exists; no human `%F` or food-effect study was located.
- **Clinical Oncology IV Regimens:**
  - 1-h IV weekly (`GX001`): MTD **`1.25 mg/m²`** (~2.2 mg at 1.73 m²) due to acute CNS DLTs (`PMID:20538761`).
  - 3-h IV weekly (`GX005`): MTD **`20 mg/m²`** (~34.6 mg) — 16-fold higher than 1-h MTD solely by slowing infusion (`PMID:20538761`).
  - 3-h IV q3w (CLL): MTD **`28 mg/m²`** (~48.4 mg), range 3.5-40 mg/m² (`PMID:18931344`, `NCT00600964`).
  - 3-h IV x3 d q2w (AML >=70 yr): MTD **`20 mg/day`**; 30 mg/day caused grade 3 CNS DLTs in 2/3 (`PMID:25285531`, `NCT00684918`).
  - 3-h IV x3 d q3w (ES-SCLC + carboplatin/etoposide): **`30 mg/day`** fixed (`PMID:22333598`, `PMID:24997137`; withdrawn `NCT01563601`).
  - 24-h IV q2w (MF/MDS): **`60 mg`** fixed (`PMID:20709666`, `PMID:25052051`); 3-h IV D1,D3 q3w (+ topotecan): **`14 mg/m²`** (`PMID:20165849`, `NCT00521144`).

## 3. Human Pharmacokinetic Parameters

*Molar conversions use free-base MW `317.39 g/mol`; mesylate salt MW `413.50 g/mol` (used in `PMID:23515850`: 3-16 ng/mL = 7-39 nM, 14-155 ng/mL = 34-375 nM) is shown in brackets.*

| Parameter | Value / Range | Source / Notes |
| :--- | :--- | :--- |
| `%F` / Food effect | N/A (IV-only) | `CHEMBL408194`; `PMID:23515850` |
| `Tmax` | 1-2 h (median, 3-h IV) | Plateau before EOI (`PMID:18931344`) |
| `Cmax,total` (24-h IV pooled) | 3-16 ng/mL -> **9.5-50.4 nM** [7.3-38.7 nM] | Hematologic/MF trials (`PMID:23515850`) |
| `Cmax,total` (3-h IV pooled) | 14-155 ng/mL -> **44.1-488.4 nM** [33.9-374.8 nM] | Phase I pooled (`PMID:23515850`) |
| `Cmax,total` 20 mg/m² 3-h (n=3) | 77.9 ng/mL (CV 24%) -> **245.4 nM** [188.4 nM] | Table 5 (`PMID:18931344`) |
| `Cmax,total` 28 mg/m² MTD (n=6) | 72.9 ng/mL (CV 45%) -> **229.7 nM** [176.3 nM] | Table 5 (`PMID:18931344`) |
| `Cmax,total` 40 mg/m² >MTD (n=4) | 92.6 ng/mL (CV 40%) -> **291.8 nM** [223.9 nM] | Table 5 (`PMID:18931344`) |
| `AUC0-24h` (20/28/40 mg/m²) | 267 (18%) / 245 (44%) / 277 (47%) ng·h/mL | 245 ng·h/mL = **772 nM·h** (`PMID:18931344`) |
| `t1/2α` (distribution) | 0.26-0.41 h (`GX001`, 1-h IV) | Rapid PPB/tissue drop (`PMID:20538761`) |
| `t1/2z` (terminal) | 39.0 h (CV 43%, 28 mg/m²); 24-60 h (3-h IV), 7-14 h (24-h IV); ~34 h (`GX005`) | Most drug cleared fast (`PMID:18931344`, `PMID:20538761`, `PMID:23515850`) |
| `Clp` | 162 L/m²/h (CV 97%, ≈280 L/h = 4.67 L/min at 1.73 m²); 71.6-155 L/m²/h | >3× hepatic blood flow; `GX001` 46.3-135.2 L/h/m² (`PMID:18931344`, `PMID:20538761`) |
| `Vss` | 1,947 L/m² (CV 74%, ≈3,368 L at 1.73 m²); `GX001` 221-1,981 L/m² | Extensive tissue uptake (`PMID:18931344`, `PMID:20538761`) |
| Accumulation | Minimal/none (weekly or multiday) | `PMID:20538761`, `PMID:23515850` |
| Human PPB (`fu`) | **Undisclosed** | Described as extensive PPB/distribution (`PMID:20538761`) |
| CYP / UGT / Excretion | Low CYP1A2, CYP2C19, CYP3A4/5 inhibition (`PMID:20165849`); rat hep `CLint=22.39 uL/min/10^6 cells` (`CHEMBL3301361`) | Human UGT/CYP substrate & mass-balance undisclosed |
| BBB penetration | **High (functionally confirmed)** | Infusion-locked CNS AEs (40-91%); human `Kp,uu`/CSF undisclosed (`PMID:18931344`, `PMID:22333598`) |

## 4. Free-Concentration Math (`Cmax,u = Cmax,total × fu`)

Because human `fu` is undisclosed (`LogD7.4=2.55`, `ALogP=4.49`), `Cmax,u` is modeled across plausible `fu=0.01-0.10` (90-99% PPB; free-base MW `317.39 g/mol`), plus an unrealistic `fu=1.00` ceiling.

| Regimen (`Cmax,total`) | `fu` | `Cmax,u` (nM) | `/100 nM` | `/1 uM` | `/10 uM` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 24-h IV high (16 ng/mL = 50.4 nM) | 0.10 | 5.04 | 0.050× | 0.0050× | 0.00050× |
| 24-h IV high (16 ng/mL = 50.4 nM) | 0.05 | 2.52 | 0.025× | 0.0025× | 0.00025× |
| 24-h IV high (16 ng/mL = 50.4 nM) | 0.01 | 0.50 | 0.005× | 0.0005× | 0.00005× |
| **3-h MTD 28 mg/m² (72.9 ng/mL = 229.7 nM)** | **0.10** | **22.97** | **0.230×** | **0.0230×** | **0.00230×** |
| **3-h MTD 28 mg/m² (72.9 ng/mL = 229.7 nM)** | **0.05** | **11.48** | **0.115×** | **0.0115×** | **0.00115×** |
| **3-h MTD 28 mg/m² (72.9 ng/mL = 229.7 nM)** | **0.02** | **4.59** | **0.046×** | **0.0046×** | **0.00046×** |
| **3-h MTD 28 mg/m² (72.9 ng/mL = 229.7 nM)** | **0.01** | **2.30** | **0.023×** | **0.0023×** | **0.00023×** |
| 3-h MTD 28 mg/m² (ceiling) | 1.00 | 229.7 | 2.30× | 0.230× | 0.0230× |
| 3-h peak upper (155 ng/mL = 488.4 nM) | 0.05 | 24.42 | 0.244× | 0.0244× | 0.00244× |
| 3-h peak upper (155 ng/mL = 488.4 nM) | 0.01 | 4.88 | 0.049× | 0.0049× | 0.00049× |

At oncology MTD, estimated `Cmax,u` (`2.3-23.0 nM`) is **4- to 43-fold below `100 nM`**, **43- to 435-fold below `1 uM`**, and **435- to 4,348-fold below `10 uM`**, decaying rapidly post-infusion (`t1/2α=0.26-0.41 h`).

## 5. Safety, BBB Neurotoxicity & Off-Target Liabilities

- **BBB-Penetrant CNS DLTs (40-91% of patients; likely neuronal `BCL-XL` inhibition):**
  - `GX001/GX005` (`PMID:20538761`): somnolence **91%**, dizziness **60%**, euphoria **57%**, headache **43%**, abnormal coordination **31%**.
  - CLL Table 3 (`PMID:18931344`, 32 cohort exposures): somnolence **23/32 (72%, 3 G3)**, euphoria **19/32 (59%)**, diplopia **7/32 (22%)**, dizziness **6/32 (19%, 1 G3)**, ataxia **5/32 (16%, 2 G3)**, confusion **5/32 (16%, 1 G3)**.
  - Older AML ≥70 yr (`PMID:25285531`): 2/3 at 30 mg/day had grade 3 CNS DLTs (confusion, ataxia, somnolence).
  - CT.gov results: `NCT00521144` serious ataxia (5), depressed consciousness (4), euphoria (4); `NCT00918931` (N=3) ataxia, confusion, memory impairment, psychosis; `NCT00719901` (N=10) psychosis (3), euphoria (4), serious depressed consciousness (1).
- **Cardiac / Heme:** Grade 3 heart failure, G3/4 anemia (27%), thrombocytopenia (18%) in MF (`PMID:20709666`); G3/4 anemia (21%), thrombocytopenia (13%), pneumonia (13%) in MDS (`PMID:25052051`); automated QTc prolongation confounded by baseline comorbidities (`PMID:23515850`, `PMID:25285531`).
- **On-Target Cytotoxicity & Assay Risks:** Pan-BCL-2 antagonism (BCL-2 `Ki=200-1,110 nM`; MCL-1 `500-2,900 nM`; BCL-XL `900-4,690 nM`; `CHEMBL1147088`/`PMID:18040043`, `CHEMBL2169820`/`PMID:23047228`, `CHEMBL3817778`, `CHEMBL6103561`). Mouse splenic lymphocyte toxicity `IC50<125 nM` (`CHEMBL1811838`); human BJ fibroblast `EC50=8.71 uM` (`CHEMBL4422630`). Off-target endosomal/lysosomal de-acidification (`PMID:34989664`) and intrinsic fluorescence (`PMID:41441857`).

## 6. ClinicalTrials.gov Audit (`20` Trials; `0` Aging/Longevity)

All **20** trials target oncology (**0/20** aging, sarcopenia, frailty, fibrosis, or chronic inflammation).

| NCT ID | Ph | Status | N | Indication | Key Result / Note |
| :--- | :-: | :--- | :-: | :--- | :--- |
| `NCT01563601` | 3 | WITHDRAWN | 0 | ES-SCLC | Cephalon Business Decision (Aug 2012) |
| `NCT00682981` | 1/2 | COMPLETED | 218 | ES-SCLC | No sig. ORR/PFS/OS gain (`PMID:24997137`) |
| `NCT00684918` | 2 | COMPLETED | 18 | AML ≥70 yr | 0 CR; G3 CNS DLTs (`PMID:25285531`) |
| `NCT00600964` | 1 | COMPLETED | 26 | CLL | MTD 28 mg/m² 3-h IV (`PMID:18931344`) |
| `NCT00521144` | 1/2 | COMPLETED | 22 | SCLC+topotecan | Results: serious ataxia/euphoria (`PMID:21620511`) |
| `NCT00360035` | 2 | COMPLETED | 22 | MF | 0 CR/PR; G3 ataxia, heart failure (`PMID:20709666`) |
| `NCT00413114` | 2 | COMPLETED | 24 | MDS | 8% resp; 63% euphoria (`PMID:25052051`) |
| `NCT00918931` | 2 | TERMINATED | 3 | Mastocytosis | Results: ataxia, confusion, psychosis |
| `NCT00719901` | 1/2 | TERMINATED | 11 | Myeloma | Supply/accrual; psychosis (3) |
| `NCT00405951` | 1/2 | COMPLETED | 47 | NSCLC+docetaxel | 11% resp; 31% G3/4 neutropenia (`PMID:24346101`) |

*(Other trials: terminated/withdrawn `NCT00538187`, `NCT00612612`, `NCT00724841`, `NCT00933985`, `NCT01238146`; completed `NCT00359892`, `NCT00407303`, `NCT00427856`, `NCT00438178`, `NCT01150656`. Preclinical FUS-ALS iPSC neuron rescue via autophagy noted: `PMID:37759469`.)*

## 7. Verdict Rationale: `PK_SAFETY_BLOCK`

Obatoclax is unsuitable for 15-PGDH repurposing in aging/longevity: **(1)** acute BBB-penetrant CNS neuropsychiatric DLTs in 40-91% of patients (heightened in ≥70 yr adults) prohibit chronic dosing; **(2)** IV-only PEG 300/polysorbate 20 route, absent `%F`, withdrawn Phase 3 (`NCT01563601`), and `Cmax,u=2.3-23.0 nM` at MTD (`0.023-0.23×` of 100 nM) yield severe exposure failure; **(3)** pan-BCL-2 cytotoxicity, cardiac/cytopenia risks, lysosomal perturbation, fluorescence interference, and zero verified 15-PGDH activity. **Action:** Deprioritize permanently; pursue selective, oral, CNS-sparing 15-PGDH inhibitors benchmarked to `SW033291` (`CHEMBL4061483`).

## 8. Verified References

`PMID:18931344` (`PMC4968372`), `PMID:20538761` (`PMC3703245`), `PMID:19088047`, `PMID:23515850` (`PMC3601645`), `PMID:20165849` (`PMC2945625`), `PMID:21620511` (`PMC3715068`), `PMID:22333598` (`PMC3305978`), `PMID:20709666`, `PMID:24346101` (`PMC4666503`), `PMID:24997137`, `PMID:25052051`, `PMID:25285531` (`PMC4186779`), `PMID:22324354`, `PMID:22383790`, `PMID:18040043`, `PMID:23047228`, `PMID:34989664`, `PMID:41441857`, `PMID:37759469`, `PMID:26068857`, `PMID:28398755`, `PMID:33303683`; `CHEMBL408194`, `CHEMBL2107358`, `CHEMBL3301361`, `CHEMBL1811838`, `CHEMBL3817778`, `CHEMBL4422630`, `CHEMBL1293255`, `CHEMBL4061483`, `CHEMBL4049436`, `CHEMBL5726509`, `CHEMBL6103561`; UniProt `P15428`.