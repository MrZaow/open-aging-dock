<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01747 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Free-Exposure Audit: Falecalcitriol (`15pgdh_BROAD_01747`)

**Verdict: `PK_SAFETY_BLOCK`** *(compounded by extreme `PK_LOW_EXPOSURE` and potential mechanistic opposition)*  
**Target:** 15-PGDH / *HPGD* (`CHEMBL1293255`; UniProt `P15428`) | **Docking:** `-9.992 kcal/mol` (MD: `null`)  
**Candidate:** Falecalcitriol (`BROAD_01747`, `ST-630`, `RO 23-4194`, `Hornel®`/`Fulstan®`)  
**IDs:** `CHEMBL2106158` | DrugBank `DB12529` | CAS `83805-11-2` | KEGG `D01662` | PubChem CID `7848725` *(via KEGG)* | ChEBI `31590` | InChIKey `XPYGGHVSFMUHLH-UUSULHAXSA-N`  
**Regulatory:** **PMDA-approved (Japan, 2001)** for SHPT (dialysis), hypoparathyroidism, and rickets/osteomalacia. **NOT approved by FDA or EMA** *(no DailyMed/EMA labels; ChEMBL still shows `max_phase: 2.0`).*

## 1. Executive Decision

Falecalcitriol is **not translationally viable** as a systemic 15-PGDH inhibitor for aging indications. It is a **super-potent, long-acting VDR (`NR1I1`) agonist** dosed at **0.3 µg/day PO**. At healthy steady state (Day 14), unbound peak plasma concentration (`Cmax,u`) is **0.0445–0.3114 pM** (`4.45×10⁻⁵` to `3.11×10⁻⁴ nM`) — **321,080× to 2,247,558× below `100 nM`**. Even ignoring plasma protein binding (`fu = 1.0`), `Cmax,total` (`0.02225 nM`) sits **4,495× below `100 nM`**.

Escalation is **categorically blocked by dose-limiting VDR-mediated hypercalcemia**: serious hypercalcemia occurs in **11.8%** of patients (14.3% in re-examination surveillance) already at **0.3 µg/day**. Reaching `Cmax,u = 100 nM` linearly requires **96.3–674.3 mg/day** (**3.2×10⁵–2.2×10⁶×** labeled dose), guaranteeing fatal hypercalcemic crisis and vascular calcification. Moreover, VDR signaling can **transcriptionally induce 15-PGDH** (`PMID:22801352`), directly opposing the enzymatic inhibition sought for aged muscle, cartilage, and hematopoiesis (`PMID:33303683`, `PMID:41308124`, `PMID:40608981`).

## 2. Physicochemical & Assay Context

| Property | Value | Source |
| :--- | :--- | :--- |
| Formula / MW | `C27H38F6O3` / `524.58 g/mol` (exact `524.2725 Da`) | KEGG `D01662` (`CHEMBL2106158`: `524.59`) |
| ALogP / TPSA / RotB | `6.79` / `60.69 Å²` / `6` | `CHEMBL2106158` |
| HBD / HBA / Ro5 viol. | `3` / `3` / `2` (MW > 500, ALogP > 5) | `CHEMBL2106158` |
| 15-PGDH Bioactivity | **None reported** (0 hits on `CHEMBL1293255`) | ChEMBL API (top known 15-PGDH inhibitors: `IC50 0.05–0.22 nM`) |
| Other ChEMBL Data | 6 inactive HTS entries (`SARS-CoV-2`, `3CL-Pro` @ 20 µM, `HDAC6`) | `CHEMBL2106158` |

The C26/C27 hexafluoroisopropyl tail (`-CF3 × 2`) elevates lipophilicity (`ALogP 6.79`), driving extensive protein binding, prolonged elimination, and sub-microgram tablet strengths (`0.15 µg`, `0.3 µg`). SMILES matches `CHEMBL2106158` identically.

## 3. Clinical PK Parameter Table (PMDA / Fulstan® & Hornel® Interview Forms)

Primary human PK comes from Japanese PMDA regulatory labels and Kissei/Taisho Pharmaceutical Interview Forms (IF), assayed by HR-SIM GC-MS (LLOQ `2 pg/mL`, `PMID:8155746`).

| Parameter | Healthy Adults (`0.3 µg` SD / QD D14, n=6) | Hemodialysis (`0.3 µg` SD / QD D15, n=5) | Source / Notes |
| :--- | :--- | :--- | :--- |
| **Oral Dose** | SHPT: **`0.3 µg` QD**; hypoparathyroidism/rickets: **`0.3–0.9 µg` QD** (up to `0.5–1.5 µg/d`, `PMID:1537009`) | `0.3 µg` PO QD (titrated by Ca/P/iPTH) | PMDA/KEGG `D01662` |
| **Bioavailability (`%F`)** | **Human `%F`: NR** | NR | Rat `~17%`, dog `~30%` (`0.3 µg/kg`); rat `[³H]` abs. ≥19% (IF). *(Unverified blog cites ~85%.)* |
| **Food Effect** | **None (insignificant)** | NR | `1.5 µg` fasted vs fed crossover: no sig. Δ in `Cmax` or `AUC0-96` (IF) |
| **Linearity** | Linear **`0.3–1.8 µg`** | Expected linear | `Cmax`/`AUC` dose-proportional; `Tmax`/`t1/2` constant (IF) |
| **`Cmax,total` (SD)** | **`4.98 ± 1.09 pg/mL`** (`9.49 pM` / `0.00949 nM`) | **`3.84 ± 0.90 pg/mL`** (`7.32 pM` / `0.00732 nM`) | MW `524.58 g/mol` (IF) |
| **`Cmax,total` (SS)** | **`11.67 ± 1.44 pg/mL`** (`22.25 pM` / `0.02225 nM`) | **`12.70 ± 2.37 pg/mL`** (`24.21 pM` / `0.02421 nM`) | SS reached ~Day 10–11 |
| **Accumulation (`Rac`)** | `Cmax`: **`2.34×`**; `AUC0-24,ss/AUC0-∞,SD`: **`0.95`** | `Cmax`: **`3.31×`**; `AUC` ratio: **`1.00`** | Linear superposition; no human auto-induction |
| **`Tmax`** | **`4.0 ± 1.8 h`** | `~5.2 h` | PMDA IF |
| **`AUC`** | SD `AUC0-∞`: **`248.5 ± 32.0`** (`0.4737 nM·h`); D14 `AUC0-24`: **`235.8 ± 28.0 pg·h/mL`** | SD `AUC0-∞`: **`237.1 ± 40.3`**; D15 `AUC0-24`: **`236.6 ± 40.8 pg·h/mL`** | `CL/F = 300,000 pg ÷ 248.5 pg·h/mL = 1.207 L/h` (IF: `1.198 L/h`) |
| **`t1/2`** | **`52.7 h`** (`5×t1/2 = 11.0 d`) | **`61.1 h`** *(to `87.5 h` cited)* | C26/C27-F₆ blocks inactivating C24-OH |
| **`Vd` / 2-cpt** | `V1 = 41.91 L`, `V2 = 91.07 L` (`Vss/F = 132.98 L`) | Not dialyzable | `Ka = 0.655 h⁻¹`, `Kel = 0.0286 h⁻¹` (IF) |
| **PPB (`fu`)** | **`98.6%` (`1 ng/mL`) – `99.8%` (`10 ng/mL`)** → **`fu = 0.002–0.014`** | High PPB prevents HD removal | Binds DBP (lower affinity than calcitriol) & albumin (`PMID:3374126`) |
| **Metabolism** | Human CYP/UGT isoforms: **NR in IF** | NR | Rat/in vitro **CYP24A1** catalyzes **23*S*-OH** → active, stable **`ST-232`** (+ minor 23-oxo `ST-233`), retained **`14.6×`** higher in parathyroid at 48 h vs calcitriol (`PMID:12867483`, `PMID:9622848`, `PMID:10426559`). Polar metabolites undergo conjugation (incl. glucuronidation). |
| **Excretion / EHC** | Preclinical (`[³H]`): **fecal major**; **urinary `3–5%`** | Negligible HD clearance | Rat biliary **`~16%`** (0–72 h); **EHC `~39%`** of absorbed dose (IF) |
| **BBB / CNS** | **Human BBB: No data (`該当資料なし`, IF)** | NR | Rat `[³H]`: concentrates in intestine, kidney, parathyroid, bone; **brain markedly lower** (restricted CNS entry) |

## 4. Unbound `Cmax,u` Math & Target-Engagement Ratios

`Cmax,total (nM) = Cmax,total (pg/mL) ÷ 524.58`; `Cmax,u = Cmax,total × fu` (`fu = 0.002` at 99.8% PPB; `fu = 0.014` at 98.6% PPB). Because clinical `pg/mL` exposures lie below `1 ng/mL`, true `fu` via DBP binding is likely `≤ 0.014`.

| Regimen | `Cmax,total` (`pg/mL` / `nM`) | `Cmax,u` (`fu=0.002`) | `Cmax,u` (`fu=0.014`) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Healthy `0.3 µg` SD *(obs.)* | `4.98` / `0.00949` | `0.0190 pM` | `0.1329 pM` | `1.90e-7 – 1.33e-6` | `1.90e-8 – 1.33e-7` | `1.90e-9 – 1.33e-8` |
| **Healthy `0.3 µg` QD D14 SS** | **`11.67` / `0.02225`** | **`0.0445 pM`** | **`0.3114 pM`** | **`4.45e-7 – 3.11e-6`** | **`4.45e-8 – 3.11e-7`** | **`4.45e-9 – 3.11e-8`** |
| HD `0.3 µg` SD *(obs.)* | `3.84` / `0.00732` | `0.0146 pM` | `0.1025 pM` | `1.46e-7 – 1.02e-6` | `1.46e-8 – 1.02e-7` | `1.46e-9 – 1.02e-8` |
| **HD `0.3 µg` QD D15 SS** | **`12.70` / `0.02421`** | **`0.0484 pM`** | **`0.3389 pM`** | **`4.84e-7 – 3.39e-6`** | **`4.84e-8 – 3.39e-7`** | **`4.84e-9 – 3.39e-8`** |
| *Est. `0.9 µg` QD SS (3×)* | `35.01` / `0.06674` | `0.1335 pM` | `0.9343 pM` | `1.33e-6 – 9.34e-6` | `1.33e-7 – 9.34e-7` | `1.33e-8 – 9.34e-8` |
| *Est. `1.5 µg` QD SS (5×)* | `58.35` / `0.11123` | `0.2225 pM` | `1.5572 pM` | `2.22e-6 – 1.56e-5` | `2.22e-7 – 1.56e-7` | `2.22e-8 – 1.56e-8` |
| *Est. `1.8 µg` SD (6×)* | `29.88` / `0.05696` | `0.1139 pM` | `0.7974 pM` | `1.14e-6 – 7.97e-6` | `1.14e-7 – 7.97e-7` | `1.14e-8 – 7.97e-8` |

**Healthy SS Verification (`0.3 µg` QD, Day 14):**
- `11.67 / 524.58 = 0.022246 nM` (`22.25 pM` = `2.225×10⁻⁵ µM`).
- `Cmax,u = 0.022246 × 0.002 = 4.449×10⁻⁵ nM` (`0.0445 pM`; **2,247,558× below `100 nM`**).
- `Cmax,u = 0.022246 × 0.014 = 3.114×10⁻⁴ nM` (`0.3114 pM`; **321,080× below `100 nM`**).
- Linear dose needed for `Cmax,u = 100 nM`: **`96.3 mg/d`** (`fu=0.014`) to **`674.3 mg/d`** (`fu=0.002`) — or **`1.35 mg/d`** (**4,495×** labeled dose) even at `fu = 1.0`. Active metabolite `ST-232` amplifies VDR toxicity locally without lifting systemic free exposure into the `nM`–`µM` range.

## 5. Safety Ceiling, Mechanistic Conflict & Trials

- **Hypercalcemia Block:** Serious hypercalcemia hits **11.8%** of patients (14.3% re-examination) at `0.3 µg/d` (PMDA IF; `PMID:19473635`, `PMID:17368185`, `PMID:15577105`, `PMID:40299638`), requiring ≥biweekly serum Ca checks. Falecalcitriol is **~5× more calcemic** than calcitriol in PTX rats (`650` vs `3,250 pmol/kg`, `PMID:1537009`), **2–4× more potent** in VDR-RXR transcription (`10×` lower DR3 DNA-binding conc., `PMID:7819220`), and activates mutant VDR `I268T` (`PMID:27154546`). VDR acts at **`10⁻¹²–10⁻¹⁰ M`** (`PMID:3374126`), leaving zero window in normocalcemic elderly adults (risk of vascular calcification, adynamic bone, nephrocalcinosis).
- **Mechanistic Opposition:** Anti-aging 15-PGDH programs **inhibit** 15-PGDH to raise PGE₂ (`PMID:33303683`, `PMID:41308124`, `PMID:40608981`). Conversely, calcitriol/VDR **canonically upregulates 15-PGDH** and suppresses COX-2 in ER+ breast and prostate cancer cells (`PMID:22801352`, `PMID:16024246`), lowering PGE₂ (context-dependent: reduced in benign MCF-10F, `PMID:22213327`).
- **ClinicalTrials.gov:** Only **1** study matches `"falecalcitriol"` / `"ST-630"` — **`NCT05680818`** (Phase 3, `ACTIVE_NOT_RECRUITING`, ADH1; encaleret vs SoC, falecalcitriol solely as optional background active vitamin D). **Zero** aging, longevity, sarcopenia, or inflammation trials (`Hornel`/`Fulstan`/`RO-23-4194`: 0 hits). Japanese RCTs cover SHPT only (`PMID:9708607`, `PMID:19473635`, `PMID:16679628`). Context `15-PGDH` trials: `NCT01465113` (Early Ph1, `COMPLETED`, vitamin D on 15-PGDH expression in Barrett's esophagus) and `NCT01403103` (`WITHDRAWN`, cholecalciferol/CRC).

## 6. Recommendation

**Deprioritize (`PK_SAFETY_BLOCK`).** Do not test falecalcitriol systemically for 15-PGDH aging indications. Only a completely redesigned non-secosteroid scaffold eliminating VDR (`NR1I1`) agonism (`>10⁶×` selectivity shift) and reducing `ALogP` would merit further investigation.