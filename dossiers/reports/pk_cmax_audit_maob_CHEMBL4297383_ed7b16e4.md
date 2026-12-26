<!-- task_key=pk_cmax_audit:maob_CHEMBL4297383 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 PK Cmax Audit: GSK-1521498 (`maob_CHEMBL4297383`)

## 1. Compound Identity & Target Context
- **Candidate**: GSK-1521498 (`CHEMBL4297383`, PubChem CID `24737629`, CAS `1007573-18-3`)
- **Physicochemical Profile**: MW `402.4 g/mol`, `XLogP = 4.9`, rotatable bonds `5`
- **Audited Target**: Monoamine oxidase B (`MAO-B`), consensus docking `-11.948 kcal/mol` (`STABLE_BINDER`)
- **Known Primary Pharmacology**: Selective orthosteric **μ-opioid receptor (MOR) inverse agonist / antagonist** (`Ki / fpKi = 1.5–4.7 nM` at human MOR vs `20.0–20.4 nM` KOR and `30.2–42 nM` DOR; >14-fold MOR selectivity; PMID `21502953` / `PMC3142667`, PMID `21712426`, PMID `24973897`).
- **Experimental MAO-B Potency Data**: **0 records** in ChEMBL (`CHEMBL4297383`) and **0 publications** in PubMed linking GSK-1521498 to MAO-B inhibition.

## 2. Human Clinical Dosing Regimen & Oral Bioavailability (`%F`)
- **Regulatory Status**: Unapproved investigational agent (no FDA/EMA label; GSK clinical development discontinued after Phase 2).
- **Evaluated Oral Regimens**:
  - **Single ascending doses (Phase 1)**: `0.4–150 mg` oral solution/capsules; well tolerated up to `100 mg` (`NCT00857883`, PMID `21610207`; `NCT00976066`, `PMC3142667`).
  - **Repeat dosing (Phase 1/2)**: `2, 5, and 10 mg/day` once daily (QD) for 5–10 days (`NCT00976105`, PMID `22162534`; `NCT01738867`, PMID `27109624`), and **`2 mg/day` or `5 mg/day` QD** for 28–35 days in Phase 2 (`NCT01195792`, PMID `23147384` / `PMC3835938`).
  - **Drug-interaction study (Phase 1)**: `20 mg` single oral dose (`NCT01366573`, PMID `23934621` / `PMC4282435`).
- **Oral Bioavailability (`%F`)**: **Not publicly disclosed** (no human IV reference study reported in PubMed or ClinicalTrials.gov). Relative bioavailability of capsule vs oral solution was evaluated in `NCT00857883`, with rapid oral absorption (`Tmax = 1–4 h` single dose, `2–5 h` repeat dose; `tlag = 0.50 h` at `20 mg`) and lower first-pass metabolism than naltrexone.

## 3. Human Peak Plasma `Cmax` (Total & Unbound), Half-Life & BBB Penetration
| Parameter | Verified Human Value | Source |
| :--- | :--- | :--- |
| **Total `Cmax` (20 mg single dose)** | **118 ng/mL** (`293.2 nM`, 95% CI `105–132 ng/mL`) | `PMC4282435` (N=23) |
| **Total `Cmax` (0.4–100 mg single)** | `1.5–929 ng/mL` (`3.8–2,308 nM`) | `PMC3142667` |
| **Est. Steady-State `Cmax,ss` (2–5 mg/day QD)** | `~22–56 ng/mL` (`~55–140 nM`, ~1.9× accumulation for `t1/2 ~22.7 h`) | Scaled from `PMC4282435` & `PMC3835938` |
| **AUC(0–∞) (20 mg single dose)** | `2,839 ng·h/mL` (`7,055 nM·h`) | `PMC4282435` |
| **Terminal Half-Life (`t1/2`)** | **`20–24 h`** (`22.7 h`, 95% CI `20.2–25.4 h`); steady state by Day 7 | `PMC4282435`, `PMC3835938` |
| **Plasma Protein Binding (`fu`)** | **Not publicly disclosed** (lipophilic amine, `XLogP = 4.9`; expected high binding, plausible `fu ~0.01–0.10`) | PubChem / Literature gap |
| **Unbound `Cmax,u` (20 mg single)** | Undisclosed `fu`; `~2.9–29 nM` (for `fu = 0.01–0.10`; `<293 nM` upper bound) | Derived |
| **Unbound `Cmax,u` (2–5 mg/day QD)** | Undisclosed `fu`; `~0.55–14 nM` (for `fu = 0.01–0.10`) | Derived |
| **Human BBB Penetration** | **High** (`[11C]`-carfentanil PET `EC50 = 7.10 ng/mL` / `17.6 nM` total plasma; **64–80%** brain MOR occupancy at `2 mg/day` and **82–92%** at `5 mg/day`) | `PMC3142667`, `PMC3835938` |

## 4. Exposure vs Potency, Safety Liabilities & ClinicalTrials.gov Check
- **Exposure vs MAO-B Potency**: Without experimental MAO-B `IC50`/`Ki` data (`0` ChEMBL records), docking (`-11.948 kcal/mol`) cannot confirm sub-10 nM biochemical activity. At clinically evaluated chronic doses (`2–5 mg/day`), estimated unbound `Cmax,u` (`~0.55–14 nM` assuming `fu = 0.01–0.10`) provides narrow coverage at best.
- **Primary Pharmacology & Safety Block**: GSK-1521498 strongly engages central MORs at low doses (human PET `EC50 = 7.10 ng/mL`, achieving `64–92%` brain MOR occupancy at `2–5 mg/day`). Reported clinical pharmacodynamic/safety findings include reduced pressure pain threshold/tolerance (blockade of endogenous opioid analgesia), transient impairments in alertness/cognition at higher exposures, and GI adverse events (nausea `9%`, fatigue `9%`, vomiting `4%` at `20 mg` vs `4%/0%/0%` placebo in `PMC4282435`). Notably, the Phase 2 `28-day` study (`PMC3835938`) explicitly noted that treatment duration was *"limited by the toxicological data currently available for GSK1521498"*. Escalating doses (`20–100 mg`) to test an unvalidated MAO-B hypothesis would saturate central MOR inverse agonism and risk opioid blockade/withdrawal and CNS/GI toxicity.
- **ClinicalTrials.gov Aging Assessment**: **6 completed trials** (`NCT00857883`, `NCT00976066`, `NCT00976105`, `NCT01195792`, `NCT01366573`, `NCT01738867`), all in **Obesity / Binge Eating** or **Alcoholism** (enrolled ages `18–65`). **0 aging or age-related neurodegenerative trials** exist.

## 5. Verdict: `PK_SAFETY_BLOCK`
GSK-1521498 exhibits confirmed BBB penetration and a `20–24 h` half-life, but chronic repurposing for MAO-B is blocked by potent primary central μ-opioid receptor inverse agonism (`Ki = 1.5–4.7 nM`, `64–92%` human brain occupancy already at `2–5 mg/day`), toxicology-limited clinical duration (`28 days`), undisclosed `%F`/`fu`, and complete absence of experimental MAO-B potency validation.