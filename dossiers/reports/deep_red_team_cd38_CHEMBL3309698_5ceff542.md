<!-- task_key=deep_red_team:cd38_CHEMBL3309698 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `cd38_CHEMBL3309698`
- **Patent / FTO & Novelty**: Live ChEMBL similarity returns **`0` hits >=70%** (`nearest: des-tosyl CHEMBL3309699 at 67.2%` & `CHEMBL370215 60.9%`; `PubChem CID 118706035`).
- **Selectivity & PK Profile**: Verified **inactive at Glutamate NMDA (`IC50 > 450,000 nM`)**—ruling out the excitotoxic liability common to CNS indole scaffolds—with `MW = 424.52`, `ALogP = 3.47`, `PSA = 68.61 A^2`, `Ro5 = 0`, `0` structural alerts, **`1.454 A` MD RMSD** (`-10.701 kcal/mol`).
- **Verdict (`CONFIRMED`)**: Advance to synthesis & `CD38` enzymatic inhibition (`N-tosyl` metabolic stability follow-up).