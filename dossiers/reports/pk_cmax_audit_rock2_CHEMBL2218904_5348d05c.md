<!-- task_key=pk_cmax_audit:rock2_CHEMBL2218904 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lorpiprazole -> ROCK2 (`rock2_CHEMBL2218904`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status and Complete Human PK Gap
- **Development Status**: Legacy investigational serotonin antagonist/reuptake inhibitor (SARI) chemically related to trazodone (`CHEMBL2218904`, `max_phase=2.0`, `oral=false`, `parenteral=false`, OpenFDA label not found, **`0` ClinicalTrials.gov trials**).
- **Human PK Gaps**: **Zero published human PK data** (human clinical dose, `%F`, total/unbound `Cmax`, `t1/2`, `PPB`, or CSF measurements) were identified in EuropePMC or ClinicalTrials.gov. Literature mentions are limited to general SARI comparisons (`PMID:35881145`) and computational docking (`PMID:40748431`).
- **Physicochemical Profile**: Lipophilic, CNS-penetrant physicochemical descriptors (`MW 405.47`, `ALogP 3.56`, `PSA 37.19 Å²`, `HBD 0`, `0` Ro5 violations, `QED 0.78`), but without any human exposure verification.

## 2. ChEMBL Bioactivity and Safety Considerations
- **Targets vs. ROCK2**: **`0` experimental bioactivity records** and `0` annotated mechanisms/warnings in ChEMBL (`CHEMBL2218904`); docking `-10.325 kcal/mol` (`md_verdict: null`).
- **Safety Context**: Quantitative human safety data are absent; a 2023 SARI modeling paper (`PMID:35881145`) qualitatively notes that available SARIs including lorpiprazole and trazodone exhibit "daunting side effects" (class-related sedation, orthostatic hypotension, and serotonergic/adrenergic effects).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` trials on ClinicalTrials.gov (`0` aging trials).
- **Conclusion**: Complete absence of human dosing, `%F`, `Cmax`, `t1/2`, `fu`, and clinical trial evidence precludes assuming achievable target exposure (`PK_LOW_EXPOSURE`).