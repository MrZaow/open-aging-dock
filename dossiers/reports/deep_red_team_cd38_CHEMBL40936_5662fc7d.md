<!-- task_key=deep_red_team:cd38_CHEMBL40936 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `cd38_CHEMBL40936`
- **Patent / FTO & Novelty**: Live ChEMBL search yields **`0` analogs above `70%`** (`closest: isothiazole CHEMBL42058 at 70.0%`, `CHEMBL41953 66.1%`, `CHEMBL41434 65.5%`; `PubChem CID 478759`), giving clear medicinal chemistry SAR space.
- **Safety & Tolerability Evidence**: Live ChEMBL data records **`MTD > 200 mg/kg`** (`mouse`) and **`MTL > 100 ug/mL`** (`Vero` vs `HSV-2 MIC 0.26 ug/mL`), `MW = 363.35`, `ALogP = 3.19`, `PSA = 91.12 A^2`, `Ro5 = 0`, `0` structural alerts, and **`1.019 A` OpenMM MD stability** (`-10.563 kcal/mol`).
- **Verdict (`CONFIRMED`)**: Advance to synthesis & `CD38` cyclase/hydrolase `IC50` (+ mammalian kinase/topoisomerase check).