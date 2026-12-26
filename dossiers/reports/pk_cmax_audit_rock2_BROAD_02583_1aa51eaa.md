<!-- task_key=pk_cmax_audit:rock2_BROAD_02583 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Lumacaftor (`BROAD_02583`) for ROCK2

## 1. Candidate & Structural Identifiers
- **Candidate:** Lumacaftor (`BROAD_02583`) | **CAS:** `936727-05-8` | **PubChem CID:** `16678941`
- **Physicochemical Properties:** MW `452.4 g/mol`, XLogP `4.4`, Rotatable Bonds `5`
- **Target:** Rho-associated protein kinase 2 (ROCK2)
- **In-Silico Status:** `consensus_kcal = -11.008 kcal/mol`, `md_verdict = MARGINAL_BINDER`

---

## 2. Human Dosing, Oral Bioavailability (`%F`), and PK Parameters
All clinical PK parameters below are derived from the **FDA Orkambi Prescribing Information** and **EMA/TGA Public Assessment Reports**:

| Parameter | Value / Details | Source |
| :--- | :--- | :--- |
| **Approved Oral Regimen (≥12 y)** | **400 mg q12h** (two 200 mg lumacaftor / 125 mg ivacaftor tablets every 12 h with fat-containing food; 800 mg/day) | FDA Orkambi Label |
| **Absolute Oral Bioavailability (`%F`)** | **Not established / unknown in humans** (IV formulation unfeasible due to practical aqueous insolubility `<0.1 mg/mL`); fat-containing food increases exposure **~2-fold** vs. fasting | EMA EPAR / TGA AusPAR / PMID `40551045` |
| **Steady-State Total `Cmax` (CF, 400 mg q12h)** | **25.0 ± 7.96 µg/mL** (`55.26 µM` / `55,261 nM` at MW 452.4); EMA EPAR reports **~23.7 µg/mL** (`52.39 µM`) | FDA Label Table 4 / EMA EPAR |
| **Steady-State `AUC0-12h` & `tmax`** | `AUC0-12h = 198 ± 64.8 µg·h/mL`; median `tmax = 4.0 h` (range `2.0–9.0 h`) | FDA Label Table 4 |
| **Healthy Adult Exposure** | Systemic exposure (AUC) is **~2-fold higher** in healthy adult volunteers vs. CF patients (estimated total `Cmax` ~`110 µM`) | FDA Label |
| **Plasma Protein Binding (`fu`)** | **~99% bound** (primarily albumin) → **`fu` ≈ 0.01** | FDA Label |
| **Unbound Steady-State `Cmax`** | **~0.55 µM (~553 nM)** in CF patients; **~1.1 µM (~1,105 nM)** estimated in healthy adults | Calculated (`55.26 µM × 0.01`) |
| **Half-Life (`t1/2`) & Distribution** | `t1/2 ≈ 26 h` (`25.2 ± 9.94 h` in Table 4); steady state in ~7 days (accumulation ratio ~`1.9`); `Vd/F = 86.0 ± 69.8 L`; `CL/F = 2.38 L/h` | FDA Label |
| **Elimination** | Predominantly unchanged in feces (`51%`); minimal renal elimination (`0.18%` unchanged in urine) | FDA Label |
| **BBB Penetration** | **Very low** — nonclinical brain `Cmax` is **~50-fold lower** than plasma `Cmax` (estimated unbound brain `Cmax` ~`11 nM` in CF) | TGA AusPAR |

---

## 3. Potency Comparison & Translational Feasibility (ROCK2)
1. **Systemic vs. CNS Exposure:** At the chronic 400 mg q12h regimen, sustained peripheral unbound exposure is substantial (`Cmax,u ≈ 553 nM` in CF; `~1.1 µM` in healthy volunteers; `Cavg,u ≈ 365 nM` in CF), easily covering peripheral targets with true biochemical `IC50/Kd ≤ 500 nM`. Conversely, the ~50-fold plasma-to-brain drop limits CNS exposure to single-digit/low-double-digit nanomolar unbound concentrations, precluding CNS ROCK2 engagement.
2. **Potency Uncertainty (`MARGINAL_BINDER`):** Although `consensus_kcal = -11.008` appears strong by static docking, no experimental ROCK2 `IC50` exists for lumacaftor (it is a CFTR corrector, not a validated ROCK2 inhibitor like belumosudil), and MD classifies it as `MARGINAL_BINDER`. If true off-target ROCK2 `IC50` is `>1–5 µM`, steady-state unbound plasma levels (`0.55–1.1 µM`) would remain sub-therapeutic.

---

## 4. ClinicalTrials.gov & Literature Context
- **ClinicalTrials.gov Audit (58 total lumacaftor studies):** Predominantly Cystic Fibrosis (`NCT01768663`, `NCT02807415`, `NCT02875366`, `NCT04415268`). Only **4 non-CF studies** were identified: `NCT01888393` (hepatic impairment/healthy), `NCT05968612` (healthy volunteer lumacaftor monosubstance 400 mg bioequivalence/food-effect, published in PMID `40551045`), `NCT04581408` (Long QT syndrome), and `NCT07695090` (RECRUITING; HFrEF / cerebral blood flow). **Zero trials** investigate lumacaftor for **ROCK2** or **aging/senescence**.
- **Recent PK/Safety PubMed Context:** Pediatric long-term safety over 96 weeks (PMID `42935985`), systematic PK review in special populations (PMID `40399734`), monosubstance BE in healthy adults (PMID `40551045`), and RP-UPLC bioanalysis (PMID `42562396`).

---

## 5. Safety & Repurposing Caveats
- FDA Orkambi labeling lists **no boxed warning and no contraindications**, supporting chronic twice-daily oral dosing.
- Key clinical caveats for repurposing: **strong CYP3A induction** (significant drug-drug interaction risk), **hepatotoxicity monitoring** (ALT/AST/bilirubin required quarterly in year 1; dose reduction in moderate/severe hepatic impairment), and CF-associated respiratory/blood pressure adverse events. Additionally, marketed Orkambi is co-formulated with ivacaftor, though monosubstance lumacaftor 400 mg has been evaluated clinically (`NCT05968612` / PMID `40551045`).

---

## 6. Verdict: `PK_REACHABLE_CHRONIC`
Standard chronic oral dosing (`400 mg q12h` fed) achieves sustained peripheral unbound plasma concentrations (`Cmax,u ≈ 553 nM` in CF; `~1.1 µM` in healthy adults, `t1/2 ≈ 26 h`) with acceptable chronic tolerability, making **peripheral** sub-micromolar target engagement pharmacokinetically reachable—subject to experimental ROCK2 `IC50` confirmation (given `MARGINAL_BINDER` MD status), strong CYP3A DDI management, and exclusion of CNS indications due to ~50-fold lower brain penetration.