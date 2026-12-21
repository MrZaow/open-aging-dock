<!-- task_key=pk_cmax_audit:rock2_CHEMBL4783351 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Emavusertib -> ROCK2 (`rock2_CHEMBL4783351`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Investigational Phase 2 oncology **IRAK4** inhibitor (`CA-4948`, `AU-4948`; `OpenFDA` `404`, `2` FAERS events: neutropenia, leukopenia, amylase/lipase increased). `12` CT.gov oncology trials (`NCT03328078` PCNSL RECRUITING; `NCT04278768` AML/MDS SUSPENDED; `NCT05178342` LUCAS LR-MDS TERMINATED for futility).
- **Dosing & PK Gaps**: Dosed orally at `100–300 mg BID` continuously or `21/28` days (`NCT03328078`, `NCT04278768`, `PMID:42749863`). Quantitative human `%F`, plasma `Cmax` (`ng/mL`), and human `fu` were **not reported** in retrieved EuropePMC abstracts or CT.gov records (`PMID:33335659` notes good preclinical oral bioavailability in mouse, rat, and dog).
- **BBB / CNS Penetration**: `MW 491.51`, `ALogP 2.24`, `PSA 142.88 Å²`, `HBD 2`, `1` Ro5 violation (`PSA > 140`). Despite high PSA, preclinical PCNSL and melanoma brain metastasis studies demonstrate BBB penetration and CNS myddosome suppression (`PMID:36749885`, `PMID:42338303`), supporting ongoing clinical testing in PCNSL (`NCT03328078`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4783351`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.42`, `9` bioactivities.
- **On-Target Pharmacology vs. ROCK2**: Potent **IRAK4** (`CHEMBL3778`) inhibitor (`IC50 = 31.7–32.6 nM`, `pChEMBL = 7.49–7.50`) with FLT3-ITD activity (`PMID:38666914`). Zero experimental `ROCK2` bioactivity in ChEMBL (`0` records; docking `-9.862 kcal/mol`).
- **Severe Clinical Safety Blockers (`PMID:42749863` / `PMC13583006`, Phase 2 LUCAS LR-MDS `N=36`, `NCT05178342`)**:
  1. **Rhabdomyolysis**: Grade 2 **rhabdomyolysis** occurred in Cycle 1 at `300 mg BID`, prompting treatment discontinuation and a protocol amendment reducing the starting dose to `200 mg BID`.
  2. **SAEs, Myelosuppression & Fatal Infection**: `15/36` (`41.7%`) patients reported SAEs (`9/28` potentially drug-related), accompanied by **dose-dependent neutropenia** and **4 deaths**—including **1 on-treatment death from drug-related neutropenia complicated by pneumonia**.
  3. **Futility Termination**: Terminated early after interim futility analysis (`0/36` achieved primary hematologic endpoint).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` hematologic/solid tumor oncology trials (`0` aging trials).
- **Conclusion**: Dose-limiting rhabdomyolysis, `41.7%` SAEs, dose-dependent neutropenia with fatal pneumonia, innate-immune IRAK4 suppression, and zero `ROCK2` validation compel `PK_SAFETY_BLOCK`.