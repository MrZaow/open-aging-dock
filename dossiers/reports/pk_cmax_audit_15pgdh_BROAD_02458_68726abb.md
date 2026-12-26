<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02458 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Lasmiditan (`BROAD_02458`) for 15-PGDH

- **Candidate:** Lasmiditan (`15pgdh_BROAD_02458`, CAS `439239-90-4`, PubChem CID `11610526`, MW `377.4` g/mol, XLogP `2.8`)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`), consensus docking score `-9.752 kcal/mol`
- **Verdict:** `PK_PULSE_ONLY`

---

## 1. Dosing Regimen & Regulatory Profile
Per the FDA prescribing information for **REYVOW** (DailyMed SPL `aea3358c-ff41-4490-9e6d-c7bf7b3de13f`) and EMA EPAR (**Rayvow**):
- **Approved Indication:** Acute treatment of migraine with or without aura in adults; **not** indicated for preventive or chronic daily therapy.
- **Clinical Oral Dose:** **50 mg, 100 mg, or 200 mg** taken orally as needed (`PRN`), with or without food.
- **Dosing Limits:** Maximum **1 dose per 24 hours**; the safety of treating an average of **more than 4 migraine attacks in a 30-day period has not been established**.
- **Schedule & Safety Warnings:** DEA **Schedule V (CV)** controlled substance (abuse potential / euphoric mood in human abuse potential studies). Carries **no contraindications** and **no QTc prolongation** up to 400 mg, but carries mandatory warnings for **driving impairment** (patients must not drive or operate machinery for **at least 8 hours** after every dose), **CNS depression** (dizziness, somnolence, fatigue, paresthesia; PMID `37436579`), serotonin syndrome, and medication overuse headache.

---

## 2. Human Pharmacokinetics & BBB Penetration
| Parameter | Value | Source |
| :--- | :--- | :--- |
| **Oral Bioavailability (`%F`)** | **55%–66%** (FDA) / **50%–58%** (EMA EPAR); ~40% in older non-optimized estimates | FDA/EMA; PMID `38173066` |
| **Time to Peak (`tmax`)** | Median **1.8 h** (range 0.7–4.0 h); fasted median **1.5 h**, fed **2.5 h** | FDA label; `NCT02233296` |
| **Total `Cmax` (200 mg oral)** | **322.8 ng/mL** (fasted, `855.3 nM` / `0.855 uM`) to **394.7 ng/mL** (fed, `1,045.8 nM` / `1.046 uM`); **259 ng/mL** (`686.3 nM`) in healthy cohort of renal study | `NCT02233296`; `NCT03009162` |
| **Plasma Protein Binding / `fu`** | **55%–60%** bound (**`fu = 0.40–0.45`**), concentration-independent (`15–500 ng/mL`) | FDA label |
| **Unbound `Cmax` (200 mg oral)** | **274.5–384.9 nM** (`0.275–0.385 uM`, fasted) to **418.3–470.6 nM** (`0.418–0.471 uM`, fed) | Derived from `NCT02233296`, `NCT03009162` (`MW 377.4`) |
| **Elimination Half-Life (`t1/2`)** | Geometric mean **~5.7 hours**; no accumulation with daily dosing; primarily non-CYP ketone reduction | FDA label |
| **Food Effect** | High-fat meal increases `Cmax` `+22%`, `AUC` `+19%`, delays `tmax` `+1 h` | FDA label; `NCT02233296` |
| **BBB Penetration** | **High / readily brain-penetrant** (lipophilic 5-HT1F agonist, `XLogP 2.8`; central mechanism & CNS AEs) | EMA EPAR; PMID `37436579` |

---

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **Exposure vs. Predicted Potency:** Consensus docking of `-9.752 kcal/mol` corresponds to a nominal thermodynamic $K_d \approx 71\text{ nM}$ at 298 K (though uncalibrated docking scores do not guarantee biochemical $IC_{50}$, and unoptimized hits often require `0.1–10 uM`). At the maximum approved 200 mg oral dose, human **unbound `Cmax` (`275–471 nM`)** transiently reaches or exceeds nominal `~71–400 nM` target potency around `tmax` (`1.5–2.5 h`) in both plasma and CNS compartments.
- **Why Not Chronic (`PK_REACHABLE_CHRONIC`):** With a `~5.7 h` half-life and zero accumulation on daily dosing, unbound concentrations fall rapidly below sub-micromolar thresholds between doses. More critically, chronic continuous 15-PGDH inhibition is clinically constrained by the FDA label's **unestablished safety beyond 4 doses/30 days**, mandatory **8-hour post-dose driving/machinery prohibition**, **CNS depression** via on-target 5-HT1F agonism, and **Schedule V** status.
- **ClinicalTrials.gov Audit:** Of **36** registered lasmiditan studies (e.g., `NCT03247790`, `NCT03009162`, `NCT02233296`, `NCT03962738`, `NCT00883051`), all evaluate migraine, PK, or safety; **0 trials** exist for **aging, 15-PGDH, sarcopenia, or fibrosis**.

---

## 4. Conclusion
Lasmiditan achieves `275–471 nM` unbound peak plasma exposure at 200 mg with high BBB penetration, sufficient for **transient peak engagement** if experimental 15-PGDH $IC_{50}$ is confirmed in the `<300 nM` range. However, its short `5.7 h` half-life, acute-only label (`<=4 doses/30 days`), 8-hour driving ban, and Schedule V CNS profile restrict viability to **`PK_PULSE_ONLY`** (intermittent/evening pulse regimens), pending biochemical validation of 15-PGDH inhibition and confirmation that 5-HT1F off-target CNS effects are acceptable.