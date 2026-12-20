<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_01593 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Eltanolone -> 11β-HSD1 (`hsd11b1_BROAD_01593`)

## Verdict: `PK_PULSE_ONLY`

## 1. Dosing, Route Limitations, and Human Plasma Exposure
- **Clinical Route & Regimen**: Unapproved **intravenous lipid-emulsion general anesthetic** (`no OpenFDA label`; `oral=false` in ChEMBL), clinically dosed as `0.75 mg/kg` IV bolus over 20 s or `2–3.5 mg/kg/h` IV infusion (PMID:10225075, PMID:8968176, PMID:7588671, PMID:8669672).
- **Bioavailability (%F) & Clearance**: **Zero clinical oral formulation**; endogenous 3α-hydroxy neurosteroids (`pregnanolone`/`allopregnanolone`) undergo rapid hepatic first-pass metabolism causing poor oral bioavailability (PMID:39808706, PMID:41880520). IV disposition follows a 3-compartment model with very high total clearance (**`1.7–1.75 L/min`**) and rapid distribution/elimination (**`t1/2α = 1.5–2.2 min`**, `t1/2β = 40–42 min`, `t1/2γ = 222–360 min`, PMID:10225075, PMID:8968176).
- **Human Pulse Plasma Exposure (IV only)**: Targeted anesthetic serum concentrations of **`0.5–2.5 µg/mL` (`1.57–7.85 µM` at MW `318.50`)** (`IC50` EEG median frequency `0.57 µg/mL` = `1.79 µM`, PMID:7588671; `Cp50` eye-opening `382–507 µg/L` = `1.20–1.59 µM`, PMID:8669672; surgical `500–2,000 ng/mL`, PMID:10618938). Quantitative human `fu` was not reported in retrieved abstracts.
- **BBB / CSF Penetration**: Rapid passive BBB entry (`ALogP 4.60`, `PSA 37.30 Å²`, `HBD 1`), producing loss of verbal contact within `20–60 s` of IV bolus (PMID:10225075); human CSF neurosteroids are quantifiable (PMID:39334843).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL210952`)**: Phase `2` (listed Phase 3 in input), `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 318.50`, `ALogP 4.60`, `PSA 37.30`, `0` Ro5 violations, `QED 0.77`.
- **Known Targets vs. 11β-HSD1**: Potent **GABA_A receptor (`CHEMBL1907607`)** positive allosteric modulator (`IC50 = 44 nM`, `pChEMBL = 7.36`). Zero `HSD11B1` (`CHEMBL4235`) bioactivity across `103` ChEMBL records; docking `-10.82 kcal/mol` (`STABLE_BINDER 1.912 Å`).
- **Safety**: Induces acute unconsciousness/hypnosis at `~1.2–1.8 µM`, transient erythema (`28%`, PMID:10225075), and sarcoplasmic reticulum Ca2+-release reduction in rat myocardium at `10 µg/mL` (PMID:7574059).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `30` total trials (`5` in neurosteroid/aging searches, mainly allopregnanolone/sepranolone, e.g., `NCT04838301`); zero `HSD11B1` trials.
- **Conclusion**: Micromolar exposure is strictly achievable only as a short-lived IV anesthetic pulse (`t1/2α 1.5 min`, `t1/2β 40 min`) causing immediate GABA_A hypnosis, with no oral bioavailability for chronic `HSD11B1` dosing.