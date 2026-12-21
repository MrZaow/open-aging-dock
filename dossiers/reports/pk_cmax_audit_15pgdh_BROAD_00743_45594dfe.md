<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00743 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: BMS-626531 -> 15-PGDH (`15pgdh_BROAD_00743`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Dosing, Oral Bioavailability (%F), and PK Data Gaps
- **Clinical Development**: **Zero** ClinicalTrials.gov records, **zero** OpenFDA drug labels, and **zero** EuropePMC publications retrieved under `"BMS-626531"` / `"BMS626531"` (despite `Phase 1` annotation in the input manifest).
- **Human PK Gaps**: **Zero** published human clinical dose, oral `%F`, total or unbound `Cmax`, `AUC`, `t1/2`, or human CSF/BBB penetration data are available in public APIs.
- **In Vitro ADME (`CHEMBL2401979`)**: Human serum plasma protein binding (**`PPB = 64.0%`, `fu = 0.36`**) was measured alongside physicochemical properties (`MW 443.43`, `ALogP 4.05`, `PSA 88.91 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.62`).

## 2. ChEMBL Properties, Potency, and Off-Target Risks
- **ChEMBL (`CHEMBL2401979`)**: Matched at `100%` SMILES similarity (`max_phase=None`, `black_box_warning=0`, `withdrawn_flag=false`). Linked to `CHEMBL2401637` (`PMID:23746475`, 2013 hinge-flip p38α discovery paper).
- **Targets vs. 15-PGDH**: Potent **p38α (`MAPK14`, `Kd = 3.3 nM`, `IC50 = 4.0 nM`)** and **p38β (`MAPK11`, `IC50 = 4.0 nM`, `Kd = 6.2 nM`)** MAPK inhibitor, suppressing LPS-induced human PBMC TNFα at **`IC50 = 50 nM`**. Zero `15-PGDH` bioactivity in ChEMBL (`7` total records); docking `-9.793 kcal/mol` (`STABLE_BINDER`, `RMSD 2.277 Å`).
- **Safety/Selectivity Notes**: Potent `3.3–4.0 nM` p38α/β MAPK inhibition carries class-related hepatic/CNS/inflammatory modulation risks if dosed systemically, with no human safety or PK margin established.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered studies.
- **Conclusion**: Complete absence of human clinical PK (`Cmax`, `%F`, `t1/2`, dose) and `0` CT.gov trials dictate `PK_LOW_EXPOSURE`.