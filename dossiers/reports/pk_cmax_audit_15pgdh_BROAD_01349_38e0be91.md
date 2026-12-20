<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01349 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Darolutamide -> 15-PGDH (`15pgdh_BROAD_01349`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Regimen (OpenFDA `NUBEQA`)**: `600 mg` orally twice daily (`1,200 mg/day`) with food, co-administered with a GnRH agonist/antagonist or prior bilateral orchiectomy.
- **Bioavailability (%F) & Food Effect**: Absolute oral `%F` is approximately **`30%`** under fasted conditions (`300 mg` tablet), increasing **`2.0–2.5-fold`** with food (effective fed `%F ~60–75%`; OpenFDA). `Tmax = 4 h`, `t1/2 ~ 20 h`, `2-fold` accumulation to steady state (Days 2–5).
- **Total & Unbound Plasma Cmax (OpenFDA)**: At `600 mg BID`, mean (`%CV`) steady-state parent **`Cmax = 4.79 mg/L` (`12.01 µM` at MW `398.85`)** and `AUC_12h = 52.82 h·µg/mL`. Plasma protein binding is **`92%`** (`fu = 0.08`), giving **steady-state unbound parent `Cmax = 961 nM` (`0.96 µM`)**. Active metabolite ketodarolutamide shows `1.7-fold` higher total plasma exposure but `99.8%` protein binding (`fu = 0.002`).
- **BBB Penetration**: Low CNS penetration (`PSA 119.62 Å²`; P-gp/BCRP substrate, PMID:31571146). In a randomized crossover ASL-MRI trial (`NCT03704519`, PMID:37103658), darolutamide caused no significant cerebral blood flow reduction vs placebo (unlike enzalutamide), consistent with low BBB penetration (PMID:41760423).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4297185`)**: Phase `4` (first approved `2019`), `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 398.85`, `ALogP 2.67`, `PSA 119.62`, `0` Ro5 violations, `QED 0.59`.
- **Targets vs. 15-PGDH**: Potent **Androgen receptor** (`CHEMBL1871`) antagonist (`Ki = 11.0 nM`, `IC50 = 26.0 nM`, `pChEMBL 7.58–7.96`). **Zero experimental `15-PGDH` bioactivity** in ChEMBL (`60` records); docking `-9.87 kcal/mol` (`STABLE_BINDER`, RMSD `1.034 Å`).
- **Safety & DDI Blockers (OpenFDA + EPMC)**:
  1. **Endocrine Ablation**: `~87x` unbound `Cmax/Ki` at AR forces systemic androgen blockade/hypogonadism and metabolic dysfunction (PMID:42593785).
  2. **Cardiovascular & CNS Warnings**: OpenFDA warns of **ischemic heart disease (`3.4%` vs `2.2%` placebo; fatal `0.4%`)**, **seizures**, and **embryo-fetal toxicity**, plus FAERS interstitial pneumonia signals (PMID:42698470).
  3. **Transporter DDIs**: Inhibits `BCRP`/`OATP1B1`/`OATP1B3`, increasing rosuvastatin exposure **`5.2-fold`** (PMID:31571146).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `166` total trials (`NCT04319783`, `NCT05171387`, `NCT05526248`), `14` aging/older prostate cancer queries (`NCT06446401`, `NCT06661122`); zero `15-PGDH` or non-oncology aging studies.
- **Conclusion**: Despite `961 nM` unbound exposure, potent `11 nM` AR endocrine ablation, ischemic heart disease/seizure warnings, and `5.2x` BCRP DDI preclude chronic `15-PGDH` geroprotective repurposing (`PK_SAFETY_BLOCK`).