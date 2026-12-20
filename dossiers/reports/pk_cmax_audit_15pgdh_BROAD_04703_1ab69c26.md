<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04703 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Xaliproden -> 15-PGDH (`15pgdh_BROAD_04703`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Dosing, and Human Plasma Exposure
- **Regulatory & Clinical Status**: Investigational Phase 3 drug (`CHEMBL1512580`, **no OpenFDA label**). Orally administered at **`1 mg` or `2 mg` once daily** in Phase 2/3 trials for ALS (`n=54`, PMID:15204011; `n=867` and `n=1,210`, PMID:15204012), Alzheimer's disease (`NCT00104013`, `NCT00103649`), and oxaliplatin neuropathy (`NCT00272051`, `NCT00305188`, `NCT00603577` terminated). **Discontinued by Sanofi-Aventis** after failing Phase 3 primary endpoints in AD and ALS (PMID:19814656, PMID:19616185).
- **Bioavailability (%F), Cmax, and Protein Binding**: Oral pharmacodynamic activity is established (`1–2 mg/day`), but **quantitative human `%F`, `Cmax`, and plasma protein binding `%` were not published** in retrieved EuropePMC/PubMed records. Its extreme lipophilicity (`ALogP 6.19`, `PSA 3.24 Å²`, `1` Ro5 violation) causes poor aqueous solubility and low systemic utilization efficiency, motivating nanoparticle formulations (`XAL-NPMOF`, PMID:39430310).
- **BBB / CSF Penetration**: Engineered as a CNS-penetrant `5-HT1A` agonist (`ALogP 6.19`, `PSA 3.24 Å²`, `HBD 0`; brain MRI neuroprotection in rats at `10 mg/kg` p.o., PMID:12021588; PMID:19814656), though quantitative human CSF PK is absent.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1512580`)**: Phase `3`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 381.44`, `ALogP 6.19`, `PSA 3.24`, `1` Ro5 violation, `QED 0.52`, `7` total records (`0` potent `pChEMBL >= 6.0` in ChEMBL).
- **Known Targets vs. 15-PGDH**: High-affinity **5-HT1A (`CHEMBL214`)** agonist (`pKi = 8.84–9.00` [`~1.0–1.4 nM`] in rat/human receptors, PMID:19508400). Zero `15-PGDH` (`CHEMBL2424504`/`CHEMBL5650`) experimental activity; docking `-11.297 kcal/mol` (`STABLE_BINDER 1.513 Å`).
- **Safety**: At `1–2 mg/day`, dose-dependent **serotonergic side effects** occurred in Phase 3 ALS trials (PMID:15204012), and systemic side effects/insolubility limited clinical development (PMID:39430310).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` total trials (all Phase 3 oncology CIPN or AD; `0` aging/geroprotection trials).
- **Conclusion**: Micro-dose `1–2 mg/day` ceiling set by `~1 nM` `5-HT1A` agonism, severe insolubility (`ALogP 6.19`), absent human PK verification, and Phase 3 discontinuation yield `PK_LOW_EXPOSURE`.