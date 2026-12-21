<!-- task_key=pk_cmax_audit:rock2_CHEMBL349811 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tulopafant -> ROCK2 (`rock2_CHEMBL349811`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Bioavailability (%F), and Human Exposure
- **Clinical Dosing Regimen**: Tested in `1` small 1994 crossover clinical study (`PMID:7812682`, `n=8` mild asthmatics) at a **single `240 mg` oral dose** of `RP-59227`. Returns **0 CT.gov trials** and **0 OpenFDA labels (`404`)**.
- **PK Parameters & BBB**: At `240 mg` PO, RP-59227 significantly inhibited serum neutrophil and eosinophil chemotactic activity (`p < 0.05`) and ex vivo PAF-induced eosinophil chemotaxis (`PMID:7812682`), confirming oral systemic absorption, though it failed to attenuate early/late antigen-induced FEV1 fall. Quantitative human `%F`, plasma `Cmax`, `t1/2`, `fu`, and BBB/CSF data are completely absent from EuropePMC (`3.5–4.3×` lower potency in undiluted rabbit plasma vs washed platelets in `PMID:2372657` indicates substantial protein binding; `ALogP 5.16`, `PSA 63.99 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Context
- **ChEMBL (`CHEMBL349811`)**: `max_phase=2.0`, `MW 425.51`, `ALogP 5.16`, `PSA 63.99`, `1` Ro5 violation, `QED 0.45`.
- **Targets vs. ROCK2**: Selective **Platelet-activating factor (PAF) receptor** (`CHEMBL250`) antagonist (`IC50 = 11.0 nM`, pChEMBL `7.96`; human platelet `Ki = 6.2 ± 1.3 nM`, `PMID:2156995`). Zero experimental `ROCK2` bioactivity in ChEMBL (`2` records; docking `-10.509 kcal/mol`).
- **Safety**: Chronic human safety is uncharacterized; single `240 mg` oral dosing in `8` patients reported no specific safety blocker, and canine IV studies (`2.5 mg/kg`) reduced ischemia/reperfusion arrhythmias (`PMID:9833148`).

## 3. Audit Rationale
- **Conclusion**: Legacy 1990s PAF antagonist lacking chronic human dosing, `%F`, `Cmax`, `fu`, and ROCK2 bioactivity data enforces `PK_LOW_EXPOSURE`.