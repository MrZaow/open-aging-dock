<!-- task_key=pk_cmax_audit:ephx2_CHEMBL4297383 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## PK & Exposure Audit: GSK-1521498 (`CHEMBL4297383`) for sEH / EPHX2

### 1. Compound Profile & Target Context
- **Identifiers:** GSK-1521498 | ChEMBL: `CHEMBL4297383` | PubChem CID: `24737629` | CAS: `1007573-18-3`
- **Physicochemical Properties:** MW `402.45 g/mol` (ChEMBL; `402.4` PubChem), `XLogP = 4.9` (`ALogP = 4.67`), `PSA = 53.60 Å²`, `HBD = 2`, `HBA = 3`, `5` rotatable bonds, `0` Lipinski violations.
- **Canonical Pharmacology vs. Audited Target:** ChEMBL mechanism records (`CHEMBL233`) and PubMed literature establish GSK-1521498 as a potent, selective **mu-opioid receptor (MOR / OPRM1) orthosteric antagonist / inverse agonist** (>10-fold selective over human KOR/DOR; PMID `21712426`, `24973897`). There are **0 experimental EPHX2/sEH bioactivity records** in ChEMBL (`chembl_total_nM_records = 0`) and no published experimental sEH validation; EPHX2 candidacy rests solely on computational docking (`consensus_kcal = -11.902 kcal/mol`) and MD (`STABLE_BINDER`).

---

### 2. Human Dosing Regimens & Oral Bioavailability (`%F`)
- **Clinical Dosing:** Investigated exclusively via oral capsule and oral solution across Phase 1/2 trials (`NCT00857883`, `NCT00976105`, `NCT01195792`, `NCT01366573`, `NCT01738867`):
  - **Single Ascending Dose (SAD):** `10–150 mg` (well tolerated up to `100 mg`; PMID `21610207`); `0.4–100 mg` in PET imaging (PMID `21502953`); `20 mg` SD in ethanol interaction (PMID `23934621`).
  - **Multiple Ascending Dose (MAD) / Phase 2 Chronic:** `2 mg`, `5 mg`, and `10 mg` once daily (QD) for `5–35 days` (PMID `22162534`, `23147384`, `27109624`). Phase 2 binge-eating obesity efficacy cohorts used **`2 mg` and `5 mg` QD**.
- **Oral Bioavailability (`%F`):** **Not publicly disclosed** (no human IV reference arm published). Study `ORA111314` (`NCT00857883`) evaluated relative oral bioavailability (capsule vs. solution) and food effect, confirming reproducible oral systemic absorption.

---

### 3. Human Pharmacokinetics, Unbound `Cmax`, & BBB Penetration
- **Absorption & Elimination:** Median `Tmax` is `1–2 h` in single-dose summaries and `2–5 h` (range `1–8 h`) during MAD (PMID `22162534`). Terminal plasma `t1/2` is approximately **`20–24 h`** (reported estimate `22.7 h`), reaching steady state within `~7 days` on QD dosing (PMID `22162534`). Systemic exposure scales dose-proportionally across `10–150 mg` SD and slightly greater-than-dose-proportionally across `2–10 mg` QD.
- **Protein Binding (`fu`):** Exact human plasma fraction unbound (`fu`) is **undisclosed** in public sources. Given high lipophilicity (`XLogP = 4.9`, `ALogP = 4.67`), high plasma protein binding is expected (inferred sensitivity range `fu = 0.01–0.05`, i.e., 95–99% bound).

| Oral Dose Regimen | Total `Cmax` (ng/mL) | Total `Cmax` (nM) | Est. Unbound `Cmax,u` (`fu = 0.01`) | Est. Unbound `Cmax,u` (`fu = 0.05`) | Source / Trial |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **2 mg QD** (Day 1 / Day 10) | `9.81` / `15.4` | `24.4` / `38.3` | `0.24` / `0.38 nM` | `1.22` / `1.91 nM` | Phase 1 MAD / Phase 2 (`NCT00976105`, `NCT01195792`) |
| **5 mg QD** (Day 1 / Day 10) | `31.1` / `47.4` | `77.3` / `117.8` | `0.77` / `1.18 nM` | `3.86` / `5.89 nM` | Phase 1 MAD / Phase 2 (`NCT00976105`, `NCT01195792`) |
| **10 mg QD** (Day 1 / Day 10) | `73.1` / `109` | `181.6` / `270.8` | `1.82` / `2.71 nM` | `9.08` / `13.54 nM` | Phase 1 MAD / fMRI (`NCT00976105`, `NCT01738867`) |
| **20 mg SD** (healthy adults) | `118` (CV ~26.7%) | `293.2` | `2.93 nM` | `14.66 nM` | Ethanol interaction (`NCT01366573`, PMID `23934621`) |

*(Molar conversions use MW = `402.45 g/mol`.)*

- **BBB Penetration:** **High human CNS penetration directly confirmed.** `[11C]`-carfentanil PET in humans (PMID `21502953`) demonstrated direct, time-independent brain MOR occupancy proportional to plasma concentrations, with a human brain occupancy `EC50 = 7.10 ng/mL` (`17.64 nM` total plasma). NHP total-body PET (PMID `38722383`) confirmed rapid brain entry (`4–6 min`, `72–84%` brain RO), and human fMRI trials confirmed central reward-circuitry modulation (PMID `23245760`, `27109624`, `31900526`).

---

### 4. Exposure vs. Target Potency & Safety Constraints
- **EPHX2 Potency Comparison:** Docking `consensus_kcal = -11.902 kcal/mol` corresponds mathematically to a theoretical `Kd ≈ 1.9–4.1 nM` (at 298–310 K), but uncalibrated docking energies routinely overestimate true biochemical affinity, and **no experimental EPHX2 IC50/Ki exists**. At clinically tested Phase 2 doses (`2–5 mg QD`), estimated unbound `Cmax,ss` is only **`~0.4–5.9 nM`** (and **`~2.7–13.5 nM`** at `10 mg QD`), leaving insufficient margin for plausible unvalidated off-target potency (typically `>50–500 nM`).
- **On-Target MOR Ceiling:** Because brain MOR occupancy `EC50` is only `17.64 nM` total (`7.10 ng/mL`), chronic dosing at `2–10 mg QD` (`38.3–270.8 nM` total) strongly engages central MOR. Although `2–10 mg QD` had acceptable general safety/laboratory profiles (PMID `22162534`, `23147384`), **`10 mg QD` caused dose-related mild-to-moderate impairments in attention and reductions in pressure pain threshold/tolerance** (PMID `22162534`), and `20 mg` produced mild transient alertness/mood changes (PMID `23934621`). Escalating doses to drive higher unbound EPHX2 exposure is therefore constrained by central MOR pharmacodynamics.

---

### 5. ClinicalTrials.gov Aging / Age-Related Audit
All **5** registered trials are `COMPLETED` Phase 1–2 studies in adults (ages `18–65` years) for **obesity/binge-eating or alcohol use**, with **0 aging, longevity, or senescence trials**:
- `NCT00857883` (Phase 1, n=56, ages 18–50): First-time-in-human SAD, food-effect, relative BA (Obesity).
- `NCT00976105` (Phase 1, n=49, ages 18–60): 10-day repeat dosing (`10 mg` cohort, zolpidem benchmark; Obesity).
- `NCT01195792` (Phase 2, n=60, ages 18–60): 35-day `2 mg` / `5 mg` QD bodyweight/binge-eating trial (Obesity; no weight/fat-mass separation vs placebo, PMID `23147384`).
- `NCT01366573` (Phase 1, n=1 reported in registry; PMID `23934621` n=28, ages 21–55): `20 mg` + ethanol PK/PD interaction (Alcoholism).
- `NCT01738867` (Phase 1, n=56, ages 18–65): `10 mg` QD x5d vs naltrexone `OPRM1 A118G` fMRI study (Alcoholism).

---

### 6. Verdict: `PK_LOW_EXPOSURE`
While GSK-1521498 exhibits a `20–24 h` half-life and confirmed human BBB penetration, absolute `%F` and `fu` are undisclosed, and high lipophilicity (`XLogP 4.9`) constrains estimated unbound `Cmax,ss` at Phase 2 doses (`2–5 mg QD`) to **`~0.4–5.9 nM`** (`~2.7–13.5 nM` at `10 mg QD`). Dose escalation beyond `10 mg QD` is capped by potent central MOR antagonism (`EC50 = 17.64 nM` total; attention and pain-threshold deficits at `10 mg QD`), making unbound exposure insufficient/unverified for unvalidated EPHX2 inhibition.