<!-- task_key=pk_cmax_audit:rock2_CHEMBL3989867 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK Cmax Audit: Bictegravir Sodium (`CHEMBL3989867`) vs. ROCK2

## 1. Candidate & Pre-Screen Summary
- **Compound**: Bictegravir sodium (`CHEMBL3989867`, PubChem CID `102593990`, CAS `1807988-02-8`)
- **Molecular Weight**: `471.4 g/mol` (sodium salt); free acid bictegravir `~449.4 g/mol`
- **Clinical Status**: Launched (FDA/EMA-approved HIV-1 integrase strand transfer inhibitor, co-formulated in Biktarvy: bictegravir 50 mg / emtricitabine 200 mg / tenofovir alafenamide 25 mg)
- **Target Audited**: Rho-associated protein kinase 2 (`ROCK2`)
- **In Silico Pre-Screen**: Consensus docking `-10.011 kcal/mol`, MD verdict `STABLE_BINDER`
- **ChEMBL Bioactivity**: `0` nM activity records (`chembl_total_nM_records: 0`)

---

## 2. Human Clinical Pharmacokinetics & BBB Penetration

| PK Parameter | Value (FDA Biktarvy Label / PubMed) | Notes & Conversion |
| :--- | :--- | :--- |
| **Approved Oral Regimen** | **50 mg once daily (QD)** | Fixed-dose tablet (BIC/FTC/TAF); with or without food |
| **Oral Bioavailability (`%F`)** | **> 61%** (~61%–65%) | Rapid absorption (`Tmax` ~2.0–4.0 h) |
| **Terminal Half-Life (`t1/2`)** | **~17.3 hours** | Supports steady-state once-daily dosing |
| **Steady-State Total `Cmax`** | **6.15 µg/mL** (CV 22.9%) | `~13.7 µM` (free acid MW ~449.4) / `~13.0 µM` (salt MW 471.4) |
| **Steady-State Total `AUCtau`** | **102 µg·h/mL** (CV 26.9%) | Steady-state 24 h exposure |
| **Steady-State Total `Ctrough`** | **2.61 µg/mL** (CV 35.2%) | `~5.8 µM` total trough |
| **Plasma Protein Binding** | **>99%** (~**99.7%–99.75%** bound) | Unbound fraction `fu` ≈ **0.0025–0.003** (0.25%–0.30%) |
| **Unbound Plasma `Cmax`** | **~34–41 nM** (`0.034–0.041 µM`) | `13.68 µM × (0.0025 to 0.003)` (conservative `<137 nM` at 99% bound) |
| **Unbound Plasma `Ctrough`** | **~14.5–17.4 nM** (`0.015–0.017 µM`) | `5.81 µM × (0.0025 to 0.003)` |
| **BBB / CSF Penetration** | Total CSF **6.9–11.8 ng/mL**; Unbound CSF **~4.4 ng/mL** (`~9.8 nM`) | Total CSF/plasma ratio <1% due to high protein binding (`PMID: 31784745`, `PMID: 34766996`) |

---

## 3. Target Potency Comparison (ROCK2) & Clinical Trial Landscape

### Potency vs. Unbound Exposure
- Although bictegravir achieves high total plasma concentrations (`6.15 µg/mL`, `~13.7 µM`), extreme plasma protein binding (`99.7%–99.75%`) restricts **unbound steady-state plasma `Cmax` to ~34–41 nM** (`~14.5–17.4 nM` at trough) and **unbound CSF concentrations to ~9.8 nM**.
- Bictegravir is a divalent metal-chelating HIV-1 integrase inhibitor (`INSTI`) rather than a canonical ATP-competitive kinase hinge binder. ChEMBL contains **0 nanomolar activity records** for ROCK2, and broad kinome/repurposing screens indicate negligible inhibition of human ROCK2 at therapeutic concentrations (requiring supraphysiological, micromolar free concentrations if any weak off-target binding exists).
- Even against an idealized thermodynamic conversion of the `-10.011 kcal/mol` docking score ($\Delta G = RT \ln K_d \Rightarrow K_d \approx 45\text{ nM}$ at 298 K), steady-state unbound `Cmax` (`34–41 nM`) fails to exceed the putative threshold, unbound `Ctrough` (`14.5–17.4 nM`) and CSF (`~9.8 nM`) fall well below it, and uncalibrated docking scores against off-target kinases typically overestimate experimental affinity by orders of magnitude.

### ClinicalTrials.gov & Aging/Safety Context
- **Older Adult / Aging Trials**: Bictegravir (as B/F/TAF) has been specifically evaluated in elderly cohorts aged ≥65 years in **`NCT03405935`** (Study GS-US-380-4449, Phase 3b, Completed; demonstrated sustained suppression and favorable renal/metabolic tolerability over 96 weeks) and **`NCT04222283`** (BICOLDER, HIV-1 patients >65 years at risk of polypharmacy).
- **Broader HIV Trials (Sample)**: `NCT05457530` (Withdrawn), `NCT04734652` (Phase 2, Completed), `NCT03299049` (Phase 3, Active/Not Recruiting), `NCT04442737` (Phase 4, Completed), `NCT05719441` (Phase 2, Recruiting), alongside real-world conversion safety studies (`PMID: 38032036`).
- **Practical Repurposing Constraint**: Beyond low free exposure, bictegravir is marketed solely as a fixed-dose combination with emtricitabine and tenofovir alafenamide (Biktarvy), not as single-agent monotherapy.

---

## 4. Audit Verdict: `PK_LOW_EXPOSURE`
While oral bictegravir 50 mg QD is well-absorbed (`%F >61%`), long-lived (`t1/2 ~17.3 h`), and well-tolerated in older adults (`NCT03405935`), >99.7% plasma protein binding (`fu ~0.0025–0.003`) constrains unbound steady-state `Cmax` to **~34–41 nM** and unbound CSF to **~9.8 nM**. Without confirmed nanomolar ROCK2 potency (`0` ChEMBL records; negligible kinome inhibition), clinical free drug exposure is insufficient to engage ROCK2 peripherally or in the CNS.