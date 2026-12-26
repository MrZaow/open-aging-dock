<!-- task_key=pk_cmax_audit:cd38_BROAD_04290 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Tecovirimat (BROAD_04290) -> CD38

## 1. Candidate & Target Summary
- **Candidate:** Tecovirimat (`BROAD_04290`, PubChem CID `16124688`, CAS `869572-92-9` / `816458-31-8`, MW `376.3 g/mol`, XLogP `2.6`)
- **Clinical Status:** Launched (TPOXX / Tecovirimat SIGA; approved orthopoxvirus VP37/F13L inhibitor)
- **Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`)
- **In Silico Docking / MD:** Consensus `-10.576 kcal/mol` (`STABLE_BINDER`); no experimental tecovirimat–CD38 biochemical IC50/Ki reported in literature.

## 2. Human Clinical Dosing & Oral Bioavailability (%F)
- **Approved Oral Regimen (FDA Label / EMA EPAR):** **600 mg twice daily (BID)** for **14 days** in adults (>=40 kg), administered within 30 minutes after a moderate- or high-fat meal.
- **Extended Oral Regimen Studied:** **600 mg BID for 28 days** evaluated in healthy adults (`NCT04971109`, Phase 3, Completed).
- **Oral Bioavailability (`%F`):** Absolute oral bioavailability has **not been determined in humans** (no human IV-vs-oral absolute `%F` study submitted in FDA NDA/EMA EPAR). Nonclinical oral `%F` is ~50% in monkeys, ~40–45% in mice, and ~15% in rabbits. In humans, taking tecovirimat with a moderate-/high-fat meal increases systemic AUC by **~39–60%** relative to fasting conditions.

## 3. Human Plasma PK, Unbound Cmax & BBB Penetration
From FDA prescribing information (600 mg BID fed steady state) and EMA EPAR:
- **Steady-State Total `Cmax`:** **2,106 ng/mL** (CV 33%) = **5.60 µM** (**5,597 nM** at MW `376.3 g/mol`)
- **Time to Peak (`Tmax`):** **4–6 hours** post-dose
- **Plasma Protein Binding & `fu`:** **77%–82%** bound (`fu` = **0.18–0.23**, midpoint `0.205`)
- **Steady-State Unbound `Cmax`:** **1.01–1.29 µM** (**1,007–1,287 nM**, midpoint **~1.15 µM**)
- **Elimination Half-Life (`t1/2`):** **~20 hours** (`Vz/F` = `1,030 L`; `CL/F` = `31 L/hr`)
- **BBB / CNS Penetration:** Crosses the blood-brain barrier in mice, dogs, and monkeys (EMA EPAR). In repeat-dose monkeys (300 mg/kg/day), mean brain-to-plasma ratios were **~0.55–0.58** (males: `834 ng/g` brain vs `1,435 ng/mL` plasma; females: `1,152 ng/g` brain vs `2,090 ng/mL` plasma) and CSF-to-plasma ratios were **~0.085–0.10** (`143` and `177 ng/mL` CSF). Human CSF/brain PK has not been measured.

## 4. Target Potency Comparison & ClinicalTrials.gov Review
- **Exposure vs. Plausible Potency:** A consensus docking score of `-10.576 kcal/mol` corresponds mathematically to a theoretical `Kd ~17.5 nM` at 298 K; even allowing for 1–2 orders of magnitude docking overestimation (plausible experimental IC50 `~0.1–2 µM`), human steady-state unbound plasma `Cmax` (**1.01–1.29 µM**) with a **~20 h** half-life readily reaches sub-micromolar to low-micromolar target engagement.
- **ClinicalTrials.gov Check (5 trials identified):**
  - `NCT04971109` (Phase 3, Completed): 28-day oral safety, tolerability, and PK of TPOXX.
  - `NCT02474589` (Phase 3, Completed): Safety, tolerability, and PK in healthy adults.
  - `NCT04392739` (Phase 4, Completed): Safety, tolerability, and PK in adults >120 kg.
  - `NCT06156566` (Phase 4, Terminated): European trial into mpox infection.
  - `NCT06442501` (Not yet recruiting): Observational mpox pregnancy cohort.
  - **Aging / CD38 Trials:** **0** trials investigating tecovirimat for aging, longevity, NAD+ metabolism, or CD38 modulation.

## 5. Safety & Chronic Dosing Constraints
- **Short-Term Tolerability:** Generally well tolerated over 14–28 days (most common AEs >=2%: headache, nausea, abdominal pain, vomiting); thorough QT study showed **no clinically relevant QTc prolongation** at therapeutic exposures; negative in genotoxicity assays.
- **Barriers to Chronic Use:**
  1. **No >28-day human safety data & no carcinogenicity studies:** Regulatory approval is for **14 days**, longest clinical trial (`NCT04971109`) is **28 days**, and FDA label notes carcinogenicity studies have not been conducted.
  2. **Narrow CNS safety margin:** In repeat-dose dog toxicology, tremors occurred near clinical RHD `Cmax` exposures (`100 mg/kg/dose`) and EEG-confirmed convulsions occurred at `~4x` RHD `Cmax` (`300 mg/kg`).
  3. **DDI / Metabolic Liability:** Moderate CYP3A induction and CYP2C8/CYP2C19 inhibition; FDA label warns of hypoglycemia when co-administered with repaglinide.

## 6. Verdict: `PK_PULSE_ONLY`
Unbound human steady-state `Cmax` (**1.01–1.29 µM**) is sufficient to engage sub-micromolar/low-micromolar CD38 binding if experimentally validated, ruling out `PK_LOW_EXPOSURE`. However, clinical safety is only established for **14–28 day courses**, carcinogenicity and chronic >28-day human safety are unstudied, and a narrow nonclinical CNS tremor/seizure margin plus CYP DDI liabilities preclude unvalidated chronic daily dosing for aging—supporting **`PK_PULSE_ONLY`** pending experimental CD38 IC50 confirmation.