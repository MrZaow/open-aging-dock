<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04563 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: URB597 -> 15-PGDH (`15pgdh_BROAD_04563`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Trial Status**: OpenFDA `404`. ClinicalTrials.gov lists only **`1` study (`NCT00916201`)**, proposing `10 mg/day` orally for 5 days in healthy volunteers, which was **WITHDRAWN** (`whyStopped: "Lack of funding"`). A 2026 review (`PMID:42209468`) confirms only `PF-04457845` and `JNJ-42165279`—not `URB597`—progressed to Phase II FAAH clinical trials.
- **%F, Plasma Cmax, Protein Binding, and BBB**: **Zero human oral `%F`, plasma `Cmax`, `t1/2`, `fu`, or human CSF PK values** exist in EuropePMC, PubMed, ChEMBL, or CT.gov. Physicochemically (`MW 338.41`, `ALogP 3.87`, `PSA 81.42 A^2`, `HBD 2`, `0` Ro5, `QED 0.89`), preclinical rodent studies (`0.1–0.3 mg/kg` i.p., `PMID:42429887`, `PMID:42943271`, `PMID:40373851`) demonstrate BBB permeability, but no verified human systemic exposure exists.

## 2. ChEMBL Properties, Potency, and Safety Risks
- **ChEMBL (`CHEMBL184238`)**: `max_phase=1.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` Ro5 violations, `QED 0.89`.
- **Targets vs. 15-PGDH**: Irreversible/covalent **Fatty-acid amide hydrolase 1 (`FAAH1`, `CHEMBL2243`) inhibitor (`IC50 = 0.24 nM`, `pChEMBL = 9.62`)** and **`FAAH2` inhibitor (`IC50 = 5.0 nM`)**, with off-target activity at **`TRPA1` (`EC50 = 100 nM`)**, **`HDAC6` (`IC50 = 873.9 nM`)**, **`EPHX2` (`IC50 = 1,100 nM`)**, and **`MGLL` (`9,384 nM`)**. Zero `15-PGDH` bioactivity in ChEMBL (`86` potent records); docking `-10.78 kcal/mol` (`STABLE_BINDER`, `1.599 A`).
- **Preclinical Neurotoxicity & Cardiovascular Signals**: Crucially, `PMID:40373851` (`2025`) demonstrated that `URB597` directly binds and **downregulates `DJ-1` protein** in SH-SY5Y cells and mouse striatum, impairing mitochondrial function and inducing **dopaminergic neuron loss and motor deficits** in mice. Additionally, `URB597` suppressed sleep rebound while elevating extracellular monoamines/adenosine in rats (`PMID:27746343`) and modified blood pressure in hypertensive rat models (`PMID:42196427`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` withdrawn Phase 1 trial (`NCT00916201`); zero completed human trials or aging trials.
- **Conclusion**: Absence of any completed human clinical trials or quantified human `Cmax`/`%F`/`fu`—compounded by sub-nanomolar `0.24 nM` covalent FAAH1 saturation and `DJ-1`-linked dopaminergic neurodegeneration (`PMID:40373851`)—establishes `PK_LOW_EXPOSURE`.