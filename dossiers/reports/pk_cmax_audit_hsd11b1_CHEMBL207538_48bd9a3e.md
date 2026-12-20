<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL207538 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Brexanolone -> 11β-HSD1 (`hsd11b1_CHEMBL207538`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Route, and Human Plasma Exposure
- **Clinical Dosing Regimen**: **Intravenous-only** continuous 60-hour infusion (`30 → 60 → 90 → 60 → 30 µg/kg/h`; `ZULRESSO`, OpenFDA, PMID:42563143), requiring on-site healthcare supervision and continuous pulse oximetry. No oral formulation (`oral=False` in ChEMBL).
- **Total & Unbound Plasma Cmax**: Mean steady-state plasma concentrations at `60 µg/kg/h` and `90 µg/kg/h` are **`52 ng/mL` (`163 nM`)** and **`79 ng/mL` (`248 nM`)** at MW `318.50` (OpenFDA); a lactating volunteer PK study (`N=12` at `90 µg/kg/h`) measured `Cmax = 89.7 ng/mL` (`281.6 nM`, 95% CI `74.19–108.39 ng/mL`; PMID:35869362). Plasma protein binding is **`>99%`** (`fu < 0.01`, OpenFDA), yielding **unbound steady-state `Cmax` `<2.5–2.8 nM`** (`<1.6 nM` at `60 µg/kg/h`).
- **Disposition & BBB**: `t1/2 ≈ 9 h`, `CL ≈ 1 L/h/kg`, `Vd ≈ 3 L/kg`; non-CYP metabolism via AKRs, UGTs, and SULTs (`47%` feces, `42%` urine as inactive metabolites, OpenFDA). Lipophilic neurosteroid (`ALogP 4.60`, `PSA 37.30 Å²`) that rapidly penetrates the BBB (PMID:42563143, PMID:41139588); direct human CSF `Cmax` was not reported in retrieved records.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL207538`)**: Phase `4`, `oral=False`, `parenteral=True`, **`black_box_warning=1`**, `withdrawn_flag=False`, first approved `2019`, `MW 318.50`, `ALogP 4.60`, `PSA 37.30`, `0` Ro5 violations, `QED 0.77`.
- **Targets vs. 11β-HSD1**: Potent **GABA_A receptor** positive allosteric modulator (`CHEMBL2093872`, `IC50 = 22.0 nM`, `pChEMBL = 7.66`; α4β3δ `EC50 = 75.5 nM`, α1β2γ2 `EC50 = 160.0 nM`). Zero experimental `HSD11B1` bioactivity in ChEMBL (`209` records) or EuropePMC; docking `-10.733 kcal/mol` (`STABLE_BINDER`, RMSD `2.628 Å`).
- **Safety Blockers**: **FDA Boxed Warning** and mandatory **ZULRESSO REMS** for **excessive sedation and sudden loss of consciousness** (`4%–5%` loss of consciousness/presyncope, hypoxia risk; OpenFDA, PMID:42563143). Solubilizing excipient betadex sulfobutyl ether sodium accumulates `5.5-fold` (`AUC`) in severe renal impairment and must be avoided in ESRD (`eGFR < 15 mL/min`, OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `49` total trials (`NCT02942017` Phase 3 PPD), `2` Alzheimer's/MCI trials (`NCT02221622` Phase 1 completed `n=24`; `NCT04838301` Phase 2 active `n=100`, hippocampal volume), none targeting `HSD11B1`.
- **Conclusion**: Non-oral 60-hour monitored IV REMS administration, FDA Boxed Warning for sudden loss of consciousness, and `<2.8 nM` unbound exposure enforce `PK_SAFETY_BLOCK`.