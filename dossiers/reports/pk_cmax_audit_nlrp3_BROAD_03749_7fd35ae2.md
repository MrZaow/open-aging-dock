<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03749 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical PK & Cmax Audit: Rilpivirine (`nlrp3_BROAD_03749`)

- **Candidate:** Rilpivirine (`BROAD_03749`, PubChem CID `6451164`, CAS `500287-72-9`, MW `366.4 g/mol`, XLogP `4.5`, Phase: `Launched`)
- **Target:** `nlrp3` — NACHT, LRR and PYD domains-containing protein 3 (NLRP3)
- **In Silico Docking / MD:** Consensus score `-9.317 kcal/mol` (`STABLE_BINDER`)
- **Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Human Dosing Regimen & Oral Bioavailability (`%F`)

Per the FDA prescribing information for **EDURANT (rilpivirine)** and EMA EPAR:
- **Approved Oral Regimen:** **25 mg once daily (QD)** taken orally **with a meal** (50 mg QD only during rifabutin coadministration; long-acting IM cabotegravir/rilpivirine 600 mg Q4W or 900 mg Q8W follows a ≥28-day 25 mg QD oral lead-in).
- **Absolute Oral Bioavailability (`%F`):** **Unknown** in humans (not established due to very low aqueous solubility and lack of an IV formulation).
- **Food & Gastric pH Dependence:** Fasted administration reduces systemic exposure by **~40%** compared with a normal-caloric (533 kcal) or high-fat (928 kcal) meal (and by ~50% with a protein-rich drink). Drugs that elevate gastric pH severely impair absorption (e.g., omeprazole 20 mg QD lowers rilpivirine `Cmax` and `AUC` by 40%; PPIs are contraindicated).
- **Tmax & Elimination Half-Life:** `Tmax` is **4–5 hours**; terminal elimination **`t1/2` is ~50 hours** (FDA label; EMA notes ~45 hours). Eliminated primarily via CYP3A-mediated oxidative metabolism (85% in feces, 25% unchanged; <1% unchanged in urine).

---

## 2. Human Plasma Cmax (Total & Unbound), Protein Binding, and BBB Penetration

| Parameter | Value (25 mg Oral QD Steady-State) | Source / Calculation |
| :--- | :--- | :--- |
| **Total `Cmax`** | **`130 ng/mL`** (`0.13 mcg/mL`, CV 54%) -> **`354.8 nM`** (`0.355 µM`) | FDA JULUCA label PK substudy (25 mg RPV QD); `130 µg/L ÷ 366.4 g/mol` (Postpartum ref in EDURANT Table 8: `167 ± 101 ng/mL` = `455.8 nM`) |
| **Total `C0h` (Trough)** | **`79 ± 35 ng/mL`** (`215.6 nM`); `AUC24h`: `2235 ± 851 ng·h/mL` | FDA EDURANT label Table 7 (`N = 679`, Phase 3 pooled) |
| **Plasma Protein Binding (`fu`)** | **~99.7%** bound (primarily albumin) -> **`fu ≈ 0.003`** | FDA EDURANT label §12.3 (EMA notes ~99.5% to albumin) |
| **Unbound `Cmax`** | **`~0.39 ng/mL`** -> **`~1.06 nM`** (`0.00106 µM`) | `354.8 nM × 0.003` (or `1.37 nM` at `167 ng/mL`) |
| **BBB / CSF Penetration** | **~1.0% – 1.4%** CSF-to-plasma ratio; total CSF `0.8 – 1.84 ng/mL` (`2.2 – 5.0 nM`) | Oral 25 mg QD: `0.8 ng/mL` (1.4%, PMID `24521854`); LA IM: `1.67–1.84 ng/mL` (1.07%–1.32%, LATTE-2 `NCT02120352`, PMID `31873746`); `1.21 ng/mL` (PMID `40712893`) |

- **CNS / BBB Interpretation:** Rilpivirine exhibits poor CNS penetration (~1% of total plasma). Although total CSF concentrations (`0.8–1.84 ng/mL`) exceed the wild-type HIV-1 protein-free `EC50`/`EC90` (`0.27`/`0.66 ng/mL`), CNS viral escape and opportunistic encephalitis linked to low CSF rilpivirine levels have been reported (PMID `27668908`), and CSF antiviral activity is lower than boosted PI regimens (PMID `26472771`). Free brain interstitial exposure is therefore in the sub-nanomolar to low-nanomolar range.

---

## 3. Target Engagement vs. Potency, Safety Limits, and Clinical Trials

- **Exposure vs. NLRP3 Potency Gap:** A docking consensus score of `-9.317 kcal/mol` implies an idealized affinity around `Kd ~150 nM` (and realistic off-target biochemical/cellular `IC50` values typically spanning `0.1–10 µM`). While preclinical/ex vivo work in chronic liver disease models reported that rilpivirine suppresses the NLRP3 inflammasome pathway, caspase-1 activation, and IL-1β expression alongside NF-κB/MAPK downregulation (PMID `37738799`), human steady-state **unbound plasma `Cmax` is only `~1.06 nM`** (`~0.0011 µM`). This leaves a **>100-fold to >1,000-fold exposure deficit** relative to plausible NLRP3 `IC50` values.
- **Dose-Escalation Ceiling (Safety Constraints):** Supratherapeutic oral dosing to overcome `fu = 0.003` is blocked by **dose-dependent QTcF prolongation**: FDA EDURANT §12.2 shows `75 mg QD` (2.6× `Cmax`, unbound `Cmax ~2.8 nM`) prolongs QTcF by `+10.7 ms` (95% upper bound `15.3 ms`), and `300 mg QD` (6.7× `Cmax`) prolongs QTcF by `+23.3 ms` (upper bound `28.4 ms`). Additional label warnings include **hepatotoxicity**, **depressive disorders / suicidal ideation** (9% any-grade, 1% Grade 3–4 in adult Phase 3), and **severe skin/hypersensitivity reactions (DRESS)**.
- **Geriatric PK & ClinicalTrials.gov Landscape:**
  - FDA EDURANT §8.5 notes insufficient subjects aged ≥65 years in pivotal trials to define geriatric PK differences; caution is advised given hepatic/renal decline and polypharmacy.
  - ClinicalTrials.gov includes **`NCT06646562`** (Phase 4, Active not recruiting: LA cabotegravir + rilpivirine in people with HIV-1 aged **≥60 years** for 24 months), **`NCT01585038`** (Phase 4, Completed: efavirenz vs. rilpivirine on vascular function, **inflammation**, and oxidative stress), **`NCT05898841`** (Phase 4, Completed: rilpivirine-based ART in HIV patients with **liver metabolic disease**), plus PK/formulation studies (`NCT01736761`, `NCT05112939`, `NCT02120352`). No trials evaluate rilpivirine directly for primary aging/geroprotection or NLRP3-driven disease outside HIV.

---

## 4. Conclusion

Although rilpivirine is an approved chronic oral drug with in silico NLRP3 binding (`-9.317 kcal/mol`) and exploratory preclinical anti-inflammatory/NLRP3 signals (PMID `37738799`), extreme plasma protein binding (`99.7%`, `fu ≈ 0.003`) limits steady-state **unbound plasma `Cmax` to `~1.06 nM`** (with only `1.0%–1.4%` CSF-to-plasma penetration), and QTcF prolongation prevents dose escalation (`≥75 mg QD`). **Verdict: `PK_LOW_EXPOSURE`.**