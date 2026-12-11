## Target & Candidate Overview
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)], `CHEMBL1293255`).
- **Candidate**: `BROAD_00206` — **Adavivint / Lorecivivint (SM04690)**, `CHEMBL4297639`, PubChem CID `135565709`, CAS `1467093-03-3`, Phase 1–3 OA.
- **Docking Summary**: Ensemble Vina `-10.448 kcal/mol`, 10 pocket contacts (`GLN148_A`, `NAD302_A`, `SER138_A`, `TYR151_A`).

## Verified ChEMBL Pharmacology & Oral/Systemic PK Gap
- **Potencies (`27/41 < 100 nM`)**: `DYRK1A EC50 = 5.0 nM` (`Kd = 19.95 nM`), `CLK1 Kd = 5.89 nM`, `CLK2 IC50 = 7.8 nM`, `CLK4 IC50 = 21.0 nM`. `0 / 65` active PubChem assays; `0` PubMed 15-PGDH hits; `PAINS = 0`.
- **Delivery / Bioavailability Constraint**: Developed exclusively for **intra-articular (IA) knee injection** (`oral = False`) to suppress systemic Wnt/DYRK1A/CLK toxicity; systemic plasma `Cmax` post-IA is minimal and oral human PK is unestablished.

## Regimen Classification & Verdict
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY` (local IA context)** -> **`UNCERTAIN_NEEDS_DATA`**. Requires OpenMM MD, direct recombinant `15-PGDH IC50` vs `5–8 nM` DYRK1A/CLK2, and systemic PK assessment.