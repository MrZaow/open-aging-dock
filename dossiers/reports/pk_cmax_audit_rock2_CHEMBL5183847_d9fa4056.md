<!-- task_key=pk_cmax_audit:rock2_CHEMBL5183847 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Ensitrelvir -> ROCK2 (`rock2_CHEMBL5183847`)

## Verdict: `PK_PULSE_ONLY`

## 1. Dosing, Oral PK, and Human Plasma Exposure
- **Clinical Regimen (OpenFDA `XOCOVA`)**: Approved as an oral **5-day pulse** (`375 mg` on Day 1, then `125 mg` QD on Days 2–5, with or without food; `PMID:39565561`, `NCT06161688`).
- **Total & Unbound Cmax (OpenFDA PopPK, SCORPIO-PEP)**:
  - Day 1: geometric mean **`Cmax = 18.1 mcg/mL`** (`CV 22.6%`; `34.0 µM` at MW `531.89`), `Cmin = 13.2 mcg/mL`, `AUC0-tau = 345.9 mcg·h/mL`, `Tmax = 2.50 h`.
  - Day 5: geometric mean **`Cmax = 18.2 mcg/mL`** (`CV 40.5%`; **`34.2 µM`**), `Cmin = 13.0 mcg/mL` (`24.4 µM`), `AUC0-tau = 380.8 mcg·h/mL`, `Tmax = 2.00 h`; Day 10 concentration `1.48 mcg/mL`. Similar levels (`16.4–18.0 mcg/mL`) in hemodialysis (`PMID:41920295`).
  - **Protein Binding & Unbound Exposure**: Human serum protein binding is **`97.7%–98.7%`** (`fu = 0.013–0.023`; OpenFDA; `~98%` in `PMID:42313994`), yielding **unbound Day 5 `Cmax ≈ 445–787 nM`** and unbound `Cmin ≈ 318–562 nM`.
- **Absorption, %F, Clearance & BBB**: Absolute `%F` is not reported in the FDA label (high-fat meal has no clinically significant effect; fecal recovery `64.8%` [`50.7%` unchanged], urine `25.8%` [`19.0%` unchanged]). `CL/F = 0.316 L/h`, `Vc/F = 16.7 L`, **`t1/2 = 42.2–48.1 h`** (biliary elimination + CYP3A). Substrate of **P-gp and BCRP** (`MW 531.89`, `ALogP 1.75`, `PSA 120.68 Å²`, `1` Ro5 violation), limiting passive BBB entry, though studied in Long COVID (`NCT06161688`, `n=40`, `0/20` SAEs).

## 2. ChEMBL Properties, Potency, and Chronic Limitations
- **ChEMBL (`CHEMBL5183847`)**: `max_phase = 3.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.35`. Zero `ROCK2` bioactivity (`27` potent records; primary target SARS-CoV-2 Replicase polyprotein 1ab `CHEMBL4523582`, **`IC50 = 0.013 nM`**, `Kd = 6.0 nM`; docking `-10.205 kcal/mol`).
- **Safety & Chronic Blockers (OpenFDA / CTGov)**: Clean concentration-QTc up to `2,000 mg` (`3.4×` Day 5 `Cmax`; `hERG` `%` unquantified) and well tolerated in acute 5-day use (`PMID:42931125`, `43098345`). However, chronic dosing is precluded by **FDA-labeled embryofetal toxicity** (skeletal malformations/lethality at `7–9×` RHD in rabbits/rats), **strong CYP3A inhibition** (`midazolam AUC +6.77×`, `dexamethasone AUC +3.47×` on Day 5 persisting `1.58×` at Day 14 due to `42–48 h` `t1/2`), and **P-gp/BCRP inhibition** (`digoxin Cmax 2.17×`, `rosuvastatin Cmax 1.97×`; `PMID:40599489`, `41915378`). `STRIVE` (`NCT05605093`, `n=602`) closed for futility.

## 3. Audit Conclusion
- Reaches `445–787 nM` unbound `Cmax` on an acute 5-day pulse, but strong persistent CYP3A/transporter DDIs and embryofetal risk restrict it to `PK_PULSE_ONLY`.