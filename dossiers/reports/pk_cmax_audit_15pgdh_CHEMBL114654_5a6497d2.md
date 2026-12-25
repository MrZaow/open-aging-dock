<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114654 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL114654` -> `15PGDH` (`15pgdh_CHEMBL114654`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical SC-57461A piperidine analog (`CHEMBL114654`, PubChem `CID 17830966`, InChIKey `KYUMVNUTRQPVHW-UHFFFAOYSA-N`, `PMID:12419366`, 2002); `max_phase=None`, `oral=False`, `parenteral=False`, `black_box_warning=0`, `withdrawn_flag=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL114654`/InChIKey. Only mouse ex vivo oral pharmacodynamics (`10 mg/kg`) is recorded; **human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0`**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C21H25NO3`)**: `MW 339.44`, `ALogP 3.45`, `TPSA 49.77 A2`, `HBD 1`, `HBA 3`, `RotB 7`, `0` Ro5 violations, `QED 0.8393`, `PAINS=[]`, `Brenk=[]`.
- **ChEMBL Bioactivities (`3` records, `PMID:12419366`)**: Potent inhibitor of human recombinant `Leukotriene A-4 hydrolase` (`CHEMBL4618`, **`IC50 = 280.0 nM`**, `pChEMBL = 6.55`), confirmed in **human whole blood LTB4 synthesis (`IC50 = 290.0 nM`, `pChEMBL = 6.54`)**, and `80.0%` ex vivo mouse LTB4 inhibition at `10 mg/kg` PO. `0` `15-PGDH` bioactivities (docking `-10.058 kcal/mol`).
- **Safety Blocker**: Sub-micromolar (`280–290 nM`) blockade of human `LTA4H` in whole blood suppresses leukotriene B4 (`LTB4`) innate immune chemotaxis and confounds eicosanoid lipid-mediator biology, with `0` human safety/PK data.

## 3. Audit Conclusion
Potent sub-micromolar human off-target `LTA4H` blockade (`280–290 nM` in human whole blood) plus zero human PK/safety characterization dictate `PK_SAFETY_BLOCK`.