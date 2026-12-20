<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02339 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: JNJ-38877605 -> 15-PGDH (`15pgdh_BROAD_02339`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Trial Status**: Evaluated in `1` Phase 1 dose-escalation study in advanced/refractory solid tumors (`NCT00651365`), which was **TERMINATED** (`whyStopped: "Early termination due to increase in serum creatinine levels and minimal PD activity"`). No US FDA label (OpenFDA `404`).
- **PK Parameters (%F, Cmax, Protein Binding) & BBB**: Quantitative human `%F`, `Cmax` (`ng/mL`), `t1/2`, human `fu`, and BBB/CSF concentrations were **not published** in the Phase 1 report (`PMID:25745036`) because clinical dosing could not be escalated past subtherapeutic levels. Physicochemically (`MW 377.36`, `ALogP 3.21`, `PSA 73.79 A^2`, `HBD 0`), `JNJ-38877605` undergoes rapid human **aldehyde oxidase (AOX)** oxidation (`PMID:25745036`, `PMID:30284817`); deuteration of the AOX site in monkey studies later increased `AUC` `1.88-fold` and `Cmax` `1.56-fold` (`PMID:30284817`), confirming AOX first-pass clearance limits parent exposure in humans.

## 2. ChEMBL Properties, Potency, and Disqualifying Renal Toxicity
- **ChEMBL (`CHEMBL2133806`)**: `max_phase=1.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` Ro5 violations, `QED 0.48`.
- **Targets vs. 15-PGDH**: Ultra-potent **MET (`HGFR`, `CHEMBL3717`) inhibitor** (`IC50 = 0.95 nM`, `Kd = 2.0 nM`), with off-target affinity for **`PIP4K2C` (`Kd = 320 nM`)** and **`NQO2` (`Kd = 323 nM`)**. Zero `15-PGDH` bioactivity (`26` potent ChEMBL records); docking `-10.264 kcal/mol` (`STABLE_BINDER`, `1.154 A`).
- **Mechanism of Clinical Failure (`PMID:25745036`)**: Even at **subtherapeutic doses**, mild-to-recurrent **renal toxicity occurred in virtually all treated patients**. Correlative rabbit/human studies proved human **aldehyde oxidase (AOX)** generates high systemic levels of poorly soluble **`M1/3`, `M5/6`, and `M10` metabolites** that precipitate as **intratubular renal crystals** causing degenerative/inflammatory nephropathy—unpredicted by rat/dog toxicology and unpreventable by alternative schedules or probenecid.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: Only `1` terminated Phase 1 trial (`NCT00651365`); zero aging or `15-PGDH` trials.
- **Conclusion**: Universal human AOX-mediated insoluble-metabolite crystal nephrotoxicity at subtherapeutic doses—precluding further clinical development (`PMID:25745036`)—constitutes an absolute `PK_SAFETY_BLOCK`.