<!-- task_key=pk_cmax_audit:maob_BROAD_02525 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Linifanib -> MAO-B (`maob_BROAD_02525`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and CNS Penetration for MAO-B
- **Clinical Development & Dosing**: Discontinued/unapproved Phase 3 oral multikinase inhibitor (`ABT-869`, `CHEMBL223360`, OpenFDA not found), evaluated at `12.5 mg` PO QD (`PMID:24807459`), `17.5 mg` PO QD in Phase III HCC (`PMID:25488963`, `n=1,035`, median OS `9.1` vs `9.8 mo` sorafenib), and `0.05–0.25 mg/kg/day` (`PMID:22382879`, `PMID:22078932`).
- **Plasma Exposure & Food Effect**: At `12.5 mg` PO QD (`PMID:24807459`), **`Cmax = 0.32 µg/mL` (`852.4 nM` at MW `375.41`)**, `Tmax = 2–3 h`, `AUC24 = 4.29 µg·h/mL`, with dose-proportionality across `0.10–0.25 mg/kg` (`PMID:22382879`). Food reduces `Cmax` by `40%`, and evening dosing reduces `Cmax` by `36%` (`PMID:24810181`). Human `%F` and clinical `fu` (interacts with BSA site II, `PMID:28419132`) were not quantified in retrieved abstracts.
- **BBB/CNS Access (Critical for MAO-B)**: Target `MAO-B` requires brain astroglial/neuronal engagement, yet `PSA 95.83 Å²` and `4` H-bond donors disfavor passive BBB penetration, and **zero human CSF or brain PK data** exist for linifanib in EuropePMC or ClinicalTrials.gov.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL223360`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 375.41`, `ALogP 4.90`, `PSA 95.83`, `4` HBDs, `0` Ro5 violations, `QED 0.41`.
- **Targets vs. MAO-B**: Zero experimental `MAO-B` bioactivity across `1,405` ChEMBL records (`STABLE_BINDER` docking only: `-12.767 kcal/mol`, `RMSD 1.201 Å`), while potently inhibiting **FLT3** (`Kd = 0.63 nM`), **KIT** (`1.7 nM`), **PDGFRβ** (`1.9 nM`), **VEGFR1/CSF1R** (`IC50 = 3.0 nM`), **VEGFR2** (`4.0 nM`), and **RIPK1** (`PMID:37115711`).
- **Safety Blockers**: Severe anti-angiogenic toxicity precludes chronic CNS/geroprotective dosing: **Grade 3/4 hypertension (`40%` at `0.25 mg/kg/day` in `PMID:22078932`; `21%` in `PMID:24810181`)**, **Grade 3/4 fatigue (`24%`)**, **PPE (`15%`)**, **proteinuria**, **Grade 3 ALT elevation**, and **cardiac T-wave inversion** (`PMID:22382879`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `19` total oncology trials (`NCT00716534`, `NCT00707889`, `NCT00718380`, `NCT00517920`), `0` aging or CNS trials.
- **Conclusion**: Severe VEGFR/PDGFR/FLT3 toxicity (`21–40%` Grade 3/4 hypertension, PPE, transaminitis, T-wave inversion), unverified CNS exposure, and zero `MAO-B` potency establish `PK_SAFETY_BLOCK`.