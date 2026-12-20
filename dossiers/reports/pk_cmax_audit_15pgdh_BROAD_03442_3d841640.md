<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03442 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Piketoprofen -> 15-PGDH (`15pgdh_BROAD_03442`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Route of Administration, and Human PK
- **Clinical Formulation & Route**: Piketoprofen (`piketoprofen-amide`, PMID:34592918) is an arylpropionic acid NSAID prodrug related to ketoprofen, marketed regionally in Europe/Spain solely as a **topical** anti-inflammatory cream/gel/spray for localized musculoskeletal pain (PMID:15552721, PMID:15725293, PMID:27103611). It is **not FDA-approved** and has **no oral human clinical formulation** (`oral=false` in ChEMBL).
- **%F, Plasma Cmax, Protein Binding, and BBB**: Zero human oral dose, `%F`, plasma `Cmax`, protein binding, or BBB/CSF PK studies exist in EuropePMC or ClinicalTrials.gov (`0` trials). As a topical NSAID, percutaneous absorption is designed to act locally in superficial joint/muscle tissues with minimal systemic plasma exposure (PMID:27103611, PMID:26068955).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL2106966`)**: `max_phase=2.0`, `oral=false`, `parenteral=false`, `topical=false` (unflagged regional topical), `black_box_warning=0`, `withdrawn_flag=false`, `first_approval=null`, `MW 344.41`, `ALogP 4.36`, `PSA 59.06`, `0` Ro5 violations, `QED 0.70`.
- **Target Activity vs. 15-PGDH**: Zero curated mechanisms and zero experimental `15-PGDH` (`HPGD`) bioactivities in ChEMBL (`7` total records; `assigned_target_hits=[]`). In silico docking `-10.633 kcal/mol` (`MARGINAL_BINDER`).
- **Safety Warnings**: Well-documented **photoallergic contact dermatitis (PACD)** and allergic contact dermatitis caused by its benzophenone photoreactive moiety, including consort photocontact dermatitis and cross-reactivity with ketoprofen and dexketoprofen (PMID:15552721, PMID:11016682, PMID:15725293, PMID:18186752, PMID:7774201; NSAIDs represent `60%` of PACD culprits in a 11-year Spanish photopatch cohort, PMID:39716414). Systemic NSAID exposure would also carry class GI/renal/CV COX-inhibition toxicity (PMID:34592918).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov (`ctgov_all total=0`, `ctgov_aging total=0`).
- **Conclusion**: Absence of oral human dosing, systemic PK (`Cmax`/`%F`), or clinical trials—combined with topical-only delivery designed to avoid systemic exposure and high photoallergic skin sensitization risk—places piketoprofen squarely in `PK_LOW_EXPOSURE`.