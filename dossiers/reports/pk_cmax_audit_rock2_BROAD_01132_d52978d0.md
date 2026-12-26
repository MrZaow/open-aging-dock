<!-- task_key=pk_cmax_audit:rock2_BROAD_01132 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: Cipargamin (`BROAD_01132` / KAE609) for ROCK2

**Candidate:** Cipargamin (`KAE609`, `NITD609`; PubChem CID `44469321`; CAS `1193314-23-6`, `1252008-89-1`; MW `390.2 g/mol`; XLogP `3.9`; `0` rotatable bonds)  
**Target:** Rho-associated protein kinase 2 (`ROCK2`) | **Docking Consensus:** `-10.971 kcal/mol` (`md_verdict`: `null`)  
**Verdict:** `PK_LOW_EXPOSURE`

---

### 1. Human Dosing Regimen & Oral Bioavailability (`%F`)
- **Regulatory & Clinical Status:** Cipargamin is an investigational Phase 2 spiroindolone antimalarial (`PfATP4` inhibitor); it is **not FDA- or EMA-approved** and has **no OTC formulation**. All human trials evaluate short-course (1–5 day) regimens:
  - **Phase 1 Oral SAD/MAD (PMID `25114127`):** Single doses `1–300 mg`; multiple doses `10–150 mg` once daily (QD) for 3 days in healthy adults.
  - **Phase 2 Oral Malaria Trials:** `30 mg QD x 3 days` (PMID `25075833`, `NCT01524341`); `10–150 mg` single dose and `10–50 mg QD x 3 days` (`NCT03334747`, PMID `34410358`, `34930267`).
  - **Phase 1/2 IV Studies:** `10.5–210 mg` single IV and `60–120 mg QD x 5 days` IV (`NCT04321252`, PMID `39058022`; severe malaria `NCT04675931`).
- **Oral Bioavailability (`%F`):**
  - **Human Absolute `%F`:** Explicitly not yet determined in a crossover human study (*"No absolute bioavailability studies in humans have been conducted so far"*, PMID `25114127`).
  - **Cross-Study Human & Preclinical Estimates:** Rodent oral bioavailability is `100%`. In humans, comparing oral apparent clearance `CL/F = 3.85–5.49 L/h` (`4.03 L/h` at 30 mg fasted, PMID `25114127`) with IV systemic clearance `CL = 2.43–4.33 L/h` (PMID `39058022`) indicates high oral bioavailability (`~60–90%`). In a `[14C]`-ADME study (`300 mg` oral, PMID `26921387`), unchanged fecal parent accounted for `~32%` of the dose, with biliary clearance and CYP-mediated oxidation to `M23` dominating elimination (renal unchanged excretion `≤0.01%`).
  - **Food Effect:** A high-fat meal at `30 mg` did not alter AUC (`AUC0-inf` fed/fasted ratio `1.016`), but lowered `Cmax` by `27%` (`254` vs `356 ng/mL`) and delayed `Tmax` from `2.52 h` to `4 h` (PMID `25114127`).

---

### 2. Human Peak Plasma `Cmax` (Total & Unbound), `t1/2`, and BBB Penetration
Using `MW = 390.2 g/mol` and human plasma protein binding reported as **`>99.7%`** (unbound fraction **`fu ≤ 0.003`**):

| Oral Regimen (Healthy Adults, PMID `25114127`) | Total `Cmax` (ng/mL) | Total `Cmax` (nM / µM) | Unbound `Cmax` (`fu ≤ 0.003`) | `Tmax` (h) | `t1/2` (h) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **10 mg SD** | `105 ± 6.95` | `269 nM` (`0.269 µM`) | `≤ 0.81 nM` | `2.0` | `24.8` |
| **30 mg SD (fasted)** | `364 ± 57.6` | `933 nM` (`0.933 µM`) | `≤ 2.80 nM` | `2.52` | `23.2` |
| **30 mg QD Day 3** *(Phase 2 dose)* | `468 ± 69.2` | `1,199 nM` (`1.20 µM`) | `≤ 3.60 nM` | `2.0` | `22.4` |
| **100 mg QD Day 3** | `1,170 ± 206` | `2,998 nM` (`3.00 µM`) | `≤ 9.00 nM` | `2.0` | `23.1` |
| **150 mg QD Day 3** *(Max oral MAD)* | `1,770 ± 232` | `4,536 nM` (`4.54 µM`) | `≤ 13.6 nM` | `2.5` | `26.9` |
| **300 mg SD** *(Max oral SAD)* | `2,090 ± 482` | `5,356 nM` (`5.36 µM`) | `≤ 16.1 nM` | `5.43` | `24.0` |

- **Accumulation & Half-Life:** Oral `t1/2` is `21.4–28.0 h` (`20.8 h` in malaria patients, PMID `25075833`), producing a Day 3/Day 1 accumulation ratio (`Racc`) of `1.54–2.01`.
- **BBB Penetration:** In silico ADMET profiling (PMID `40512986`, `XLogP 3.9`, MW `390.2`, `0` rotatable bonds) predicts BBB permeability. However, **no experimental human CSF or brain `Kp,uu` data exist**, and CNS free exposure will be tightly restricted by `>99.7%` plasma protein binding (`fu ≤ 0.003`).

---

### 3. Target Potency Comparison, ClinicalTrials.gov, & Safety Constraints
- **Unbound `Cmax` vs. Predicted `ROCK2` Potency:** The docking consensus score (`-10.971 kcal/mol`) mathematically corresponds to a nominal `Kd` of `~9–18 nM` (`298–310 K`), whereas raw docking scores typically overestimate true biochemical `IC50` by 10–100× (plausible off-target `IC50 ~100–1,000+ nM`), and **no experimental ROCK2 activity has been reported** for cipargamin. Even against an optimistic `9–18 nM` threshold, the standard `30 mg QD` regimen achieves an unbound `Cmax` of only **`≤ 3.6 nM`** (`<0.4× Kd`), and maximal `150 mg QD` / `300 mg SD` doses reach only **`≤ 13.6–16.1 nM`** transiently at `Cmax`. Against realistic off-target `ROCK2` cellular potencies (`≥100 nM`), systemic unbound exposure is >7–30× too low.
- **ClinicalTrials.gov Audit:** All 5 pre-fetched trials (`NCT07811882`, `NCT04675931`, `NCT01860989`, `NCT05750628`, `NCT01524341`) and additional registered trials (`NCT03334747`, `NCT02543086`, `NCT04321252`) investigate *P. falciparum* or *P. vivax* malaria. **Zero trials** evaluate aging, cellular senescence, or ROCK2-related fibrotic/inflammatory endpoints.
- **Safety & Chronicity Gaps:** Transient ALT/AST elevations prompted premature termination of a volunteer malaria challenge study (`NCT02543086`, PMID `33199389`), though a larger active-controlled Phase 2 African study (`NCT03334747`, PMID `34930267`) showed Grade ≥2 LFT elevations in `2/135` cipargamin vs. `2/51` artemether-lumefantrine patients. Dose-dependent GI events and yellow semen discoloration (metabolite `M23`) occur at higher doses, and **no chronic (>5-day) human safety data exist**.

### 4. Conclusion
**Verdict: `PK_LOW_EXPOSURE`.** Although cipargamin has high oral absorption (`~60–90%` estimated human `%F`) and micromolar total plasma `Cmax` (`1.20–4.54 µM`), extreme plasma protein binding (`>99.7%`, `fu ≤ 0.003`) constrains unbound human `Cmax` to **`≤ 3.6–13.6 nM`** across `30–150 mg QD` regimens—insufficient for unvalidated off-target `ROCK2` engagement, with zero aging/ROCK2 trials and no chronic-dosing safety package.