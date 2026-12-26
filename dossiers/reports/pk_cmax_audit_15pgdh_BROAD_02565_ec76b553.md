<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02565 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Losmapimod (`15pgdh_BROAD_02565`)

**Verdict:** `PK_LOW_EXPOSURE`  
**Candidate:** Losmapimod (`GW856553`; CAS `585543-15-3`; PubChem CID `11552706`; ChEMBL `CHEMBL1088752`; MW `383.5 g/mol`; XLogP `3.8`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh`)  
**Docking / MD Prior:** `consensus_kcal = -9.922 kcal/mol`, `md_verdict = STABLE_EXPLICIT`

---

## 1. Human Dosing Regimens & Oral Bioavailability (`%F`)

Losmapimod is an investigational oral selective p38α/β MAPK inhibitor (Phase 3 reached; no FDA/EMA market approval or OTC dosing). Clinical trial regimens establish two standard chronic oral schedules:
- **7.5 mg twice daily (BID):** Evaluated in Phase 2/3 cardiovascular and inflammatory trials (e.g., LATITUDE-TIMI 60 `NCT02145468` [`PMID 27043082`], COPD `NCT01218126`, neuropathic pain [`PMID 25751578`]).
- **15 mg twice daily (BID):** Maximum chronic regimen evaluated over 48–52 weeks in facioscapulohumeral muscular dystrophy (FSHD) trials (`NCT04003974` [`PMID 38631764`], `NCT04004000` [`PMID 38959779`], and Phase 3 REACH `NCT05397470` [`PMID 41649965`]), as well as FSGS (`NCT02000440` [`PMID 32775822`]). Single oral doses up to **20 mg** have been tested in Phase 1 (`NCT01648192`, `NCT01756495`, [`PMID 27136906`]).
- **Absolute Oral Bioavailability (`%F`):** **62%** (`0.62`, 90% CI `0.56–0.68`) determined in healthy volunteers comparing 15 mg oral tablets vs. a 3 mg IV infusion (`NCT01039961`, [`PMID 23215699`]).
- **Absorption & Elimination:** `Tmax` is **3–4 hours**; apparent terminal half-life (`t1/2`) is **7.9–10 hours**, reaching steady state within 2 days with an accumulation ratio of **1.56×** on BID dosing (`PMID 27136906`).

---

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), and Tissue / BBB Penetration

| Parameter | 15 mg Single PO (`PMID 23215699`) | 15 mg BID / Steady State (`PMID 33931884`) | 7.5 mg BID Est. (Dose-Prop.) |
| :--- | :---: | :---: | :---: |
| **Total Plasma `Cmax`** | `45.9 ng/mL` (`119.7 nM`) | `85.0 ng/mL` (`221.6 nM`)* | `~42.5 ng/mL` (`~110.8 nM`) |
| **Plasma Protein Binding / `fu`** | `~95%` (`fu ≈ 0.05`) | `~95%` (`fu ≈ 0.05`) | `~95%` (`fu ≈ 0.05`) |
| **Unbound Plasma `Cmax,u`** | **`6.0 nM`** (`0.0060 µM`) | **`11.1 nM`** (`0.0111 µM`) | **`~5.5 nM`** (`0.0055 µM`) |
| **AUC** | `AUC0-∞ = 528.0 µg·h/L` | `AUC0-12 = 410 ng·h/mL` | `~205 ng·h/mL` |

*\*Note: `PMID 33931884` abstract lists `85.0 ± 16.7 ng*h/mL` as a unit typo for `Cmax` (`ng/mL`) alongside `AUC0-12 = 410 ± 50.3 ng*h/mL`. Plasma protein binding of `~95%` (`fu ≈ 0.05`) is reported in `PMID 32775822` (`PMC7403548`).*

- **Skeletal Muscle Partitioning:** In FSHD muscle biopsies (`PMID 33931884`), total losmapimod muscle concentrations reached `42.1 ± 10.5 ng/g` (7.5 mg) and `97.2 ± 22.4 ng/g` (15 mg) at `tmax` ~3.5 h (plasma-to-muscle ratio `~0.67–1.0`), demonstrating good peripheral skeletal muscle access relevant to peripheral 15-PGDH biology.
- **BBB / CNS Penetration:** Preclinical distribution indicates low CNS penetration with a total brain-to-plasma ratio **`Kp ≈ 0.1:1`**. Clinically, lack of efficacy in lumbosacral radiculopathy (`PMID 25751578`) was attributed in part to insufficient spinal cord/CNS losmapimod exposure. Unbound brain `Cmax` is therefore estimated in the sub-nanomolar to ~1 nM range.

---

## 3. Potency Comparison & ClinicalTrials.gov Aging / Safety Assessment

- **Unbound `Cmax` vs. Predicted Target Potency:** Converting `consensus_kcal = -9.922 kcal/mol` via $\Delta G = RT \ln K_d$ gives a nominal thermodynamic `Kd` of **`52.9 nM`** (298 K) to **`100.3 nM`** (310 K). Even without typical docking-score inflation (frequently 1–2 kcal/mol optimistic), human unbound `Cmax` at the highest chronic clinical dose (15 mg BID: **`6.0–11.1 nM`**) sits **~5–17× below** this predicted `Kd` (implying <10–17% peak occupancy and lower trough coverage). Furthermore, losmapimod potently inhibits its primary target p38α/β MAPK (`pHSP27` reduction of 55% after 15 mg PO, `PMID 23215699`) in this exact nanomolar window, leaving little systemic margin to escalate oral dosing for an off-target 15-PGDH interaction.
- **ClinicalTrials.gov Landscape (15 trials total):** No trials target general aging or sarcopenia directly; however, older-adult and chronic-myopathy cohorts provide extensive human safety data:
  - **Muscle / FSHD:** `NCT05397470` (Phase 3 REACH, 15 mg BID × 48 wk, `n=260`), `NCT04003974` (Phase 2b ReDUX4), `NCT04004000`, `NCT04264442`.
  - **Cardiovascular / COPD (older cohorts):** `NCT02145468` (Phase 3 LATITUDE-TIMI 60, 7.5 mg BID in ACS), `NCT01218126` / `NCT01541852` / `NCT02299375` (Phase 2 COPD), `NCT00633022` (atherosclerosis).
  - **PK / Safety / Other:** `NCT01039961` (IV/PO %F), `NCT05002231` (15 mg tablet food-effect/relative BA), `NCT01648192` (Phase 1 SAD/MAD), `NCT01756495` (thorough QT: no QT prolongation, `PMID 23325437`), `NCT02000440` (FSGS), `NCT04511819` (COVID-19, terminated).
- **Safety Summary:** Chronic 15 mg BID dosing for 48–52 weeks is well tolerated (mostly mild headache, dizziness, GI upset, or mild ALT elevations; no drug-related SAEs or QTc liability). Thus, safety does **not** block repurposing; **low unbound systemic/CNS exposure relative to likely 15-PGDH potency** is the primary PK bottleneck.

---

## 4. Conclusion & Potential Workaround

Losmapimod exhibits good oral bioavailability (`62%`) and clean chronic safety at 15 mg BID, but **95% plasma protein binding (`fu ≈ 0.05`)** constrains peak unbound plasma exposure to **`6.0–11.1 nM`** (`~0.6–1.1 nM` estimated in brain given `Kp ≈ 0.1`), which is ~5–17× below the nominal `-9.922 kcal/mol` thermodynamic `Kd` (`53–100 nM`). **Verdict: `PK_LOW_EXPOSURE`**. For peripheral 15-PGDH indications (e.g., localized muscle or tissue regeneration), **localized delivery** (intramuscular depot, topical, or inhaled formulations) could achieve high local unbound concentrations while avoiding systemic p38α/β dose-limiting pharmacology.