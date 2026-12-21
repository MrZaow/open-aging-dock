<!-- task_key=pk_cmax_audit:rock2_CHEMBL2105324 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Panuramine -> ROCK2 (`rock2_CHEMBL2105324`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory, Dosing, and Human Pharmacokinetics
- **Database & Trial Coverage**: Annotated as `max_phase=2.0` (`oral=False`) in ChEMBL (`CHEMBL2105324`; PubChem `CID:72002`), but returns **0 OpenFDA labels (`404`)** and **0 registered trials on ClinicalTrials.gov** under `panuramine` or `Wy 26002`.
- **Human Dose, %F, Cmax & BBB**: EuropePMC (`20` hits for `panuramine` / `Wy 26002`) contains **zero human clinical, dosing, `%F`, `Cmax`, `fu`, or CSF PK studies**—only 1984–1991 rodent neurochemistry and behavior papers (`PMID:6514142`, `PMID:3156384`, `PMID:3016589`, `PMID:2958719`) plus unrelated 1984–1991 conference proceedings abstracts (`PMID:6697065`, `PMID:4052736`).

## 2. ChEMBL Properties, Potency, and Safety Context
- **ChEMBL (`CHEMBL2105324`)**: `MW 387.48`, `ALogP 3.94`, `PSA 61.44 Å²`, `HBA 3`, `HBD 2`, `0` Ro5 violations, `QED 0.71`, `0` ChEMBL bioactivity records (`total_acts=0`; zero ROCK2 validation; docking `-10.771 kcal/mol`).
- **Preclinical Pharmacology**: Selective rat brain **5-HT uptake (SERT)** inhibitor (`IC50 = 22 ± 4 nM` vs norepinephrine `848 nM` and dopamine `>10 µM`) active centrally in vivo against p-chloroamphetamine 5-HT depletion (`PMID:6514142`).
- **Safety**: Human clinical safety/tolerability data are completely absent from public APIs.

## 3. Audit Rationale
- **Conclusion**: Obsolete 1980s SSRI candidate with zero published human dosing, `%F`, `Cmax`, `fu`, or clinical trial records—and zero ROCK2 experimental potency—falls under `PK_LOW_EXPOSURE`.