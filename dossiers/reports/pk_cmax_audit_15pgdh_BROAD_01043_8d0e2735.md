<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01043 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CH-5183284 (Debio 1347) -> 15-PGDH (`15pgdh_BROAD_01043`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Exposure, and BBB Profile
- **Development & Dosing**: Investigational oral selective FGFR1–3 inhibitor (`Debio 1347` / `zoligratinib`, unapproved—OpenFDA not found). Evaluated orally at `10–150 mg` QD in Phase 1 (`NCT01948297`, `n=77`, `PMID:30745300`) and **`80 mg` QD** continuously in 28-day cycles in the Phase 2 FUZE basket trial (`NCT03834220`, `n=63`, `PMID:38771739`; BSA-scaled `80 mg/1.73 m²` in pediatric gliomas, `PMID:34250399`).
- **Human Plasma PK**: Plasma elimination **`t1/2 = 11.5 h`** (`PMID:30745300`). In `NCT03834220` (`80 mg` QD), geometric mean steady-state **`Ctrough,ss = 306.8–619.6 ng/mL` (`861–1,739 nM` at MW `356.39`)** and `AUCtau,ss = 13,999–23,327 h·ng/mL` across cohorts. Exact human `Cmax`, absolute oral `%F`, and human plasma protein binding (`fu`) were not reported in retrieved abstracts or CT.gov results.
- **BBB / CNS Activity**: Single-center pediatric glioma cases (`PMID:34250399` / `PMC8168087`) showed partial responses (`91.7%` and `74.5%` tumor reductions) in FGFR-altered CNS tumors, though adult human CSF concentrations were not quantified (`ALogP 3.35`, `PSA 105.38 Å²`, `HBD 3`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3907479`, verified by InChIKey)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 356.39`, `ALogP 3.35`, `PSA 105.38`, `HBD 3`, `0` Ro5 violations, `QED 0.43`.
- **On-Target Kinase Potency vs. 15-PGDH**: Potent ATP-competitive **FGFR1** (`Kd = 3.0 nM`, `IC50 = 5.0–9.3 nM`), **FGFR2** (`IC50 = 7.6 nM`), and **EphB6** (`Kd = 7.0 nM`) inhibitor; weak **`KCNH2` (`hERG`) `IC50 = 6,900 nM`** (`pChEMBL = 5.16`). Zero experimental `15-PGDH` bioactivity in ChEMBL (`STABLE_BINDER` docking `-10.596 kcal/mol`, `RMSD 1.084 Å`).
- **Safety Blockers**: `NCT03834220` was **terminated** for lower-than-expected antitumor efficacy (`5%` ORR), reporting **`23/63` (`36.5%`) SAEs** and **`35%` Grade ≥3 TRAEs** (`hyperphosphatemia 13%`, `stomatitis 5%`). Phase 1 (`PMID:30745300`) documented DLTs of **hyperphosphatemia** (`22%` overall), **hypercalcemia**, **hyperbilirubinemia**, **hyperamylasemia**, **stomatitis**, and dry mouth/eyes, with `52%` requiring dose modifications and late dermatologic/nail/ocular toxicity (`≥80 mg/day`); pediatric patients showed **ALT elevation** and hypoalbuminemia (`PMC8168087`), plus class FGFR bone/epiphyseal risks (`PMID:42058998`).

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `3` trials (`NCT01948297` terminated, `NCT03834220` terminated, `NCT03344536` completed); `0` aging trials.
- **Conclusion**: Steady-state trough exposures (`861–1,739 nM`) massively saturate `3.0–7.6 nM` FGFR1–3, driving hyperphosphatemia, hyperbilirubinemia/ALT elevation, stomatitis, and `36.5%` SAEs (`PK_SAFETY_BLOCK`).