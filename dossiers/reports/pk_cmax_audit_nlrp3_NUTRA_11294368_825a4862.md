<!-- task_key=pk_cmax_audit:nlrp3_NUTRA_11294368 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Withanolide A (`NUTRA_11294368`) vs. NLRP3

## 1. Candidate & Physicochemical Profile
- **Compound**: Withanolide A (`CID: 11294368`, `CAS: 32911-62-9`, `MW: 470.6 g/mol`, `XLogP: 3.3`, `Rotatable Bonds: 2`)
- **Regulatory Status**: OTC botanical constituent of *Withania somnifera* (Ashwagandha); no FDA/EMA drug label exists for isolated Withanolide A.
- **Target & Docking**: NLRP3 (`nlrp3`), consensus docking score `-9.62 kcal/mol` (theoretical $\Delta G$-derived $K_d \approx 89\text{ nM}$ at 298 K).

---

## 2. Human Dosing, Oral Bioavailability (`%F`), and Plasma PK
Standard OTC/clinical Ashwagandha extracts are dosed orally at **125–600 mg/day** (typically delivering 8–30 mg total withanolides/day) and up to **480 mg/day** of 35%-glycoside extract (WS-35 / Shoden®, 185 mg total withanolides in single-dose PK studies).

| Formulation / Model | Oral Dose (Total Withanolides) | `%F` | Total `Cmax` | `Tmax` | `t1/2` | Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Pure Withanolide A (Rat, SD)** | 25 mg/kg PO vs 2 mg/kg IV | **5.2%** | 48.04 ± 5.78 ng/mL (102 nM) | 0.33 h | 2.23 h | PMID:30284738 |
| **KSM-66® (Human, n=14)** | 600 mg (30 mg) | NR (human) | **0.09 ± 0.10 ng/mL (0.19 nM)** | 1.0 h | 0.74 h | PMID:39599622 |
| **Prolanza™ SR (Human, n=14)** | 600 mg (30 mg) | NR (human) | **0.49 ± 0.34 ng/mL (1.04 nM)** | 1.0 h | 7.46 h | PMID:39599622 |
| **Witholytin® (Human)** | 1 cap (7.97 mg) | NR (human) | **2.93 ± 1.32 ng/mL (6.23 nM)** | 1.36 h | 4.19 h | PMID:39599622 |
| **WS-35 / Shoden® (Human, n=16)** | 480 mg (185 mg) | NR (human) | **4.70–4.74 ng/mL (10.0–10.1 nM)** | 1.81–1.83 h | 10.76–10.95 h | PMID:40792075 |
| **WS-10 / WS-5 / WS-2.5 (Human, n=16)** | 185 mg total withanolides | NR (human) | **2.56–2.93 ng/mL (5.44–6.22 nM)** | 2.04–2.20 h | 3.76–4.03 h | PMID:40792075 |

- **Oral Bioavailability (`%F`)**: Human absolute `%F` has not been established due to lack of an IV human arm; preclinical absolute `%F` is **5.2%** in Sprague-Dawley rats (PMID:30284738), consistent with extensive first-pass metabolism/clearance. Higher-glycoside formulations (WS-35) and optimized matrices (Zenroot™ 125 mg, PMID:40748423) increase relative total-withanolide AUC, but individual Withanolide A plasma concentrations remain in the low nanomolar range (`0.19–10.1 nM`).
- **Protein Binding (`fu`) & Unbound `Cmax`**: Equilibrium dialysis in rat/human-relevant matrices demonstrates **high plasma protein binding** for Withanolide A (PMID:30284738; HSA binding $K \approx 3.04 \times 10^4\text{ M}^{-1}$), though an exact numerical `%PPB` is not reported in the accessible abstracts. Using a conservative unbound fraction bound of `fu <= 0.05–0.10`, estimated human **unbound `Cmax`** is **~0.01–0.10 nM** at standard 600 mg OTC doses (KSM-66/Prolanza) and **~0.1–1.0 nM** even at the supraphysiologic 480 mg WS-35 dose.
- **BBB Penetration**: Despite high passive permeability in PAMPA (PMID:30284738), IV rat tissue distribution showed the brain had the **lowest** exposure of all measured organs (`C_lung > C_liver > C_kidney ≈ C_spleen > C_heart > C_brain`). Intranasal delivery (`10 mg/kg`, PMID:31870211) is required in mouse models to bypass peripheral clearance and achieve high brain concentrations, indicating poor oral/systemic BBB exposure in humans.

---

## 3. Target Potency Comparison & ClinicalTrials.gov Review
- **Potency Gap**: No direct sub-micromolar biochemical `IC50` for Withanolide A against purified NLRP3 has been established (unlike covalent analog Withaferin A, PMID:42186057). In cellular neuroinflammation/microglial assays (e.g., BV-2 cells, cytokine/pyroptosis modulation), Withanolide A requires **1–10 µM (1,000–10,000 nM)** concentrations. Human unbound plasma `Cmax` (**~0.01–1.0 nM**) falls **~90- to 9,000-fold below** the theoretical docking $K_d$ (`~89 nM`) and **1,000- to 1,000,000-fold below** cellular anti-inflammatory concentrations (`1–10 µM`). Even total plasma `Cmax` (`<= 10.1 nM`) fails to reach either threshold.
- **ClinicalTrials.gov (Aging / PK / Inflammation)**:
  - **`NCT06171724`** (*Ashwagandha Pharmacokinetics Study in Older Adults*, Shoden® 240/480 mg, Early Phase 1): **TERMINATED** (protocol amendment not reapproved in time). Urine metabolite profiling from older adults dosed with 240/480 mg Shoden® (PMID:42353009) showed `<3%` urinary recovery and minimal parent Withanolide A in Shoden® (`<0.01 µmol/mg`).
  - **`NCT07008300`** (*Safety, Tolerability, and Pharmacokinetics of an Oral Withania Somnifera Product in Older Adults*, Shoden® 120/240 mg, Early Phase 1): **WITHDRAWN** (budget/time constraints).
  - **`NCT03533972`** (*Ashwagandha in Chronic Generalized Periodontitis*, Phase 1/2): **COMPLETED** (measured serum CRP and salivary SOD; not NLRP3-specific).
  - **`NCT04872946`** (*Topical and Oral Regimen for Skin Health*): **COMPLETED**.

---

## 4. Verdict: `PK_LOW_EXPOSURE`
Withanolide A exhibits low oral bioavailability (`%F = 5.2%` in rat), sub-10 nM total human plasma `Cmax` (`0.19–10.1 nM` across OTC and high-glycoside extracts), high plasma protein binding yielding sub-nanomolar unbound `Cmax` (`~0.01–1.0 nM`), and poor systemic brain distribution. Oral human systemic and CNS exposures are orders of magnitude below concentrations needed to engage NLRP3.