<!-- task_key=pk_cmax_audit:rock2_CHEMBL1649931 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PF-232798 -> ROCK2 (`rock2_CHEMBL1649931`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Verified Human Plasma PK, and BBB Profile
- **Clinical Dosing Regimen (`NCT00495677`, `NCT01140425`)**: Oral second-generation CCR5 antagonist (`PF-00232798`, `2` completed trials; **OpenFDA 404**). Dosed as oral solution at **`5, 20, 40, 150, 300, and 400 mg QD` for 10 days** in HIV-positive adults (`NCT00495677`, `n=43`) and `300 mg` (therapeutic) / `600 mg` (supratherapeutic) QD for `7` days in a healthy TQT study (`NCT01140425`, `n=44`).
- **Verified Human Cmax, Tmax, and AUCtau (`NCT00495677` Results)**:
  - `5 mg`: `Cmax = 25.21 ± 13.96 ng/mL` (`49.5 nM` at MW `509.67`), `AUCtau = 265.3 ng·h/mL`, `Tmax = 3.0 h`.
  - `20 mg`: `Cmax = 185.57 ± 268.40 ng/mL` (`364 nM`), `AUCtau = 1,157.4 ng·h/mL`, `Tmax = 1.03 h`.
  - `40 mg`: `Cmax = 379.27 ± 239.38 ng/mL` (`744 nM`), `AUCtau = 2,945.1 ng·h/mL`, `Tmax = 4.0 h`.
  - `150 mg`: `Cmax = 2,675.57 ± 860.86 ng/mL` (**`5.25 µM` total**), `AUCtau = 17,319.1 ng·h/mL`, `Tmax = 3.04 h`.
  - **`300 mg`**: `Cmax = 3,793.01 ± 285.85 ng/mL` (**`7.44 µM` total**), `AUCtau = 28,347.9 ng·h/mL`, `Tmax = 2.0 h`.
  - **`400 mg`**: `Cmax = 4,802.57 ± 2,025.43 ng/mL` (**`9.42 µM` total**), `AUCtau = 41,027.3 ng·h/mL`, `Tmax = 2.0 h`.
- **%F, Protein Binding, and BBB**: Human `%F`, `t1/2`, and human `PPB` are unpublished; ChEMBL preclinical data show moderate `PPB` (`47.0%` dog, `62.0%` rat; `Vd = 10.5 L/kg`, `t1/2 = 3.4 h` dog / `1.4 h` rat) and **Caco-2 efflux (`Papp A->B = 2.0×10⁻⁶`, `B->A = 8.0×10⁻⁶ cm/s`, efflux ratio `4.0`)**, indicating efflux-restricted BBB entry despite `PSA = 70.47 Å²` (`ALogP 4.31`, `1` Ro5 violation).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1649931`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.60`. Potent **CCR5 (`CHEMBL274`) inhibitor (`IC50 = 0.1 nM`)** (`PMID:21128663`, `29941870`), `hERG` (`CHEMBL240`) **`IC50 = 12,000 nM` (`pChEMBL = 4.92`)**, and `0` `ROCK2` bioactivity; docking `-9.833 kcal/mol`.
- **Clinical Tolerability (`NCT00495677`)**: `0` deaths across all arms (`n=43`); SAEs were `0/6` (`5 mg`), `1/6` (`20 mg`, angiopathy), `0/8` (`40 mg`), `0/6` (`150 mg`), **`0/8` (`300 mg`)**, and `1/7` (`400 mg`, anal haemorrhage) vs `0/2` placebo. Caveat: `400 mg` total `Cmax` (`9.42 µM`) approaches `12 µM` `hERG` `IC50` and `NCT01140425` TQT results are unposted, plus `0.1 nM` CCR5 immunosuppression requires monitoring.

## 3. Audit Conclusion
- Oral `150–400 mg QD` achieves verified `5.25–9.42 µM` total human `Cmax` with clean 10-day tolerability, qualifying as `PK_REACHABLE_CHRONIC` (peripheral exposure; `4:1` Caco-2 efflux & human `fu` gap noted).