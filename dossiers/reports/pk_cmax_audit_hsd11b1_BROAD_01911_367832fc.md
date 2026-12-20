<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_01911 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Ganaxolone -> 11β-HSD1 (`hsd11b1_BROAD_01911`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: FDA-approved (`Ztalmy`, `2022`, OpenFDA) for CDKL5 deficiency seizures at `50 mg` TID up to **`600 mg` TID (`1,800 mg/day`)** with food (`>28 kg`; `6–63 mg/kg/day` if `≤28 kg`; PMID:35429480).
- **Bioavailability (%F) & Food Effect**: Absolute `%F` is unquantified in the OpenFDA label (`Tmax = 2–3 h`, `t1/2 = 34 h`; `55%` fecal [`2%` unchanged], `18%` urine; metabolized by CYP3A4/5/2B6/2C19/2D6 and UGTs). **High-fat meals raise `Cmax` `3-fold` and `AUC` `2-fold`**; efficacy in fasted state is unknown (OpenFDA).
- **Total & Unbound Plasma Cmax**: In healthy volunteer multiple-dose studies (`50–500 mg`, PMID:9579942), steady-state **`Cmax` ranged `32–376 ng/mL` (`96.2–1,131 nM` at MW `332.53`)**. Because ganaxolone is **`~99%` protein-bound in serum (`fu ≈ 0.01`, OpenFDA)**, **unbound oral `Cmax` is only `~1.0–11.3 nM`** (in PTSD `600 mg` BID, `>35%` of subjects fell below target trough exposure, PMID:28667510).
- **BBB Penetration**: CNS-penetrant neurosteroid (`ALogP 4.99`, `PSA 37.30 Å²`, `HBD 1`; not a P-gp or BCRP substrate, OpenFDA), directly engaging central `GABA_A` receptors.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1568698`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, approved `2022`, `MW 332.53`, `ALogP 4.99`, `PSA 37.30`, `0` Ro5 violations, `QED 0.73`.
- **Targets vs. 11β-HSD1**: Potent **`GABA_A` receptor** positive allosteric modulator (`IC50 = 42–80 nM`, `EC50 = 100–266 nM`, `pChEMBL = 6.58–7.38`) and **PTP1B** inhibitor (`PMID:42167577`). Zero experimental `HSD11B1` activity in ChEMBL (`8` records); docking `-10.709 kcal/mol` (`STABLE_BINDER`, `RMSD 2.104 Å`).
- **Safety**: OpenFDA Warnings for **dose-limiting somnolence/sedation** (PMID:43061504), **suicidal behavior/ideation**, withdrawal seizures, and **Schedule V abuse/dependence**.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `26` total (`5` epilepsy/CDD/ASD: `NCT05249556`, `NCT05604170` terminated, `NCT00441896`); zero `HSD11B1` or adult aging trials.
- **Conclusion**: `99%` protein binding (`~1–11 nM` free `Cmax`), `3×` food-effect variability, and `42 nM` `GABA_A` sedation ceiling prevent engaging unvalidated `HSD11B1` (`PK_LOW_EXPOSURE`).