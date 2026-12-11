## Target & Candidate Overview
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)], `CHEMBL1293255`).
- **Candidate**: `BROAD_04102` — **SR-2640**, `CHEMBL18132`, PubChem CID `128355`, CAS `105350-26-3`.
- **Docking Summary**: Ensemble Vina `-10.609 kcal/mol`, 10 pocket contacts (`GLN148_A`, `NAD302_A`, `PHE185_A`).

## Verified ChEMBL Pharmacology, PK & Novelty
- **Potencies (`7/88 < 100 nM`)**: Selective **`CYSLTR1 (LTD4) IC50 = 23.0 nM`** (`Cavia porcellus IC50 = 3.0 nM`) and **`Thioredoxin reductase 1 (TXNRD1) Potency = 67.0 nM`**, `CYP1A2 AC50 = 1,000 nM`. `0 / 978` active PubChem assays; `0` PubMed 15-PGDH hits; `PAINS = 0`.
- **Oral Bioavailability & PK Gap**: `max_phase = null` and `oral = False` in ChEMBL; human Phase 2 oral `%F`, `Cmax,u`, and chronic safety remain uncharacterized in peer-reviewed PK literature (primarily a preclinical/early leukotriene tool).

## Regimen Classification & Verdict
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY`** -> **`UNCERTAIN_NEEDS_DATA`**. Run OpenMM MD and recombinant 15-PGDH IC50 alongside `TXNRD1` (`67 nM` redox off-target) and `CYSLTR1` counter-screens (`CAS 105350-26-3`).