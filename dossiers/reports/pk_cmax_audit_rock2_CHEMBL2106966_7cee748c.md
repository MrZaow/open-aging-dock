<!-- task_key=pk_cmax_audit:rock2_CHEMBL2106966 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Piketoprofen -> ROCK2 (`rock2_CHEMBL2106966`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Unapproved in the US (`OpenFDA` `404`; `5` FAERS reports including gastric ulcer/hemorrhage, `3` gastric adenocarcinoma, `3` hemodynamic instability). Registered in ChEMBL (`CHEMBL2106966`, `max_phase=2.0`, `oral=false`) under **WHO ATC `M02AA28` (topical products for joint and muscular pain)** for arthralgia and myalgia, marketed in Europe (`Calmatel`) as **topical cream, ointment, and gel** formulations (`PMID:15552721`, `PMID:3487466`).
- **PK Parameters (%F, Cmax, Unbound Fraction)**: `0` ClinicalTrials.gov trials exist. **Zero human oral dosing, `%F`, systemic `Cmax`, `AUC`, `t1/2`, or `fu` data** were identified in EuropePMC (`11` title/abstract hits for `piketoprofen`/`Calmatel`). Topical NSAIDs achieve local tissue action with minimal systemic plasma exposure compared to oral NSAIDs (`PMID:36086745`, `PMID:27103611`).
- **BBB / Physicochemical Profile**: `MW 344.41`, `ALogP 4.36`, `PSA 59.06 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.70`. Zero human CSF or CNS PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Flags
- **ChEMBL (`CHEMBL2106966`)**: `black_box_warning=0`, `withdrawn_flag=false`, `0` experimental ChEMBL bioactivities (`0` ROCK2 hits; docking `-9.903 kcal/mol`). Acts as a COX-inhibiting arylpropionic acid amide prodrug (`PMID:34592918`, `PMID:15552721`).
- **Safety Flags**:
  1. **Cutaneous Photosensitization**: Multiple clinical reports document **allergic and photoallergic contact dermatitis** (including consort photocontact dermatitis) driven by its benzophenone core, with cross-reactivity to ketoprofen, dexketoprofen, and naproxen (`PMID:7774201`, `PMID:11016682`, `PMID:15552721`, `PMID:15725293`, `PMID:18186752`, `PMID:34812328`, `PMID:39716414`).
  2. **Systemic NSAID GI Risk**: FAERS reports (`3` gastric ulcer, `2` GI/gastric ulcer hemorrhage) reflect class COX-1 GI toxicity if systemic exposure were pursued.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` CT.gov trials.
- **Conclusion**: Exclusive topical (`M02AA28`) formulation with zero human systemic PK (`%F`, `Cmax`, `fu`), zero oral clinical history, photoallergic/GI NSAID liabilities, and zero `ROCK2` bioactivity supports `PK_LOW_EXPOSURE`.