<!-- task_key=pk_cmax_audit:rock2_CHEMBL2105926 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Belaperidone (`LU-111995`) -> ROCK2 (`rock2_CHEMBL2105926`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status and Human PK Gaps
- **Clinical Development**: Discontinued Phase 2 antipsychotic (`LU-111995`, `CHEMBL2105926`, `max_phase=2.0`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials** across `BELAPERIDONE` and `LU-111995`).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero published human clinical dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or human CSF PK** exist in EuropePMC (`22` hits, largely synthetic cyclobutane/azabicycloheptane chemistry papers e.g. `PMID:38676653`, `PMID:34211118` plus 1999 preclinical pharmacology `PMID:10411583`, `PMID:10381770`). Physicochemical properties (`MW 379.44`, `ALogP 2.56`, `PSA 58.10 Å²`, `HBD 1`, `QED 0.76`) indicate CNS-penetrant passive permeability.

## 2. ChEMBL Properties, Pharmacology, and Cardiac Safety Blocker
- **ChEMBL (`CHEMBL2105926`)**: `max_phase=2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 379.44`, `ALogP 2.56`, `PSA 58.10`, `0` Ro5 violations, `QED 0.76`. **Zero ChEMBL bioactivity or mechanism records** exist (`0` ROCK2 data; docking `-9.937 kcal/mol`, `md_verdict: null`).
- **Primary CNS Pharmacology (`PMID:10411583`)**: Exhibits a clozapine-like antipsychotic profile with **D4 dopamine and 5-HT2A receptor antagonism**, reversing apomorphine- and isolation-rearing-induced prepulse inhibition deficits in rats.
- **Cardiac Electrophysiology Blocker (`PMID:10381770`)**: In conscious dogs with chronic AV block (`1–15 mg/kg PO`), LU-111995 **significantly prolonged Q-T interval by `5–8%`** and effective refractory period by `5–12%` (peak at `4 h` after `10 mg/kg`). In vitro in Purkinje fibers and M cells (`0.1–10 µM`), it caused **reverse use-dependent action potential duration (APD) lengthening** (maximum **`+26%` APD prolongation at `1 µM`** in Purkinje fibers at `CL 2,000 ms`, peak M-cell effect at `3 µM`) and **early afterdepolarizations (EADs) in `50%` of M-cell preparations** at `CL 2,000 ms`.

## 3. Audit Conclusion
- Direct preclinical QT prolongation (`5–8%`), `+26%` APD lengthening, and `50%` M-cell EADs coupled with CNS D4/5-HT2A antipsychotic activity, discontinued Phase 2 status, and zero human PK enforce `PK_SAFETY_BLOCK`.