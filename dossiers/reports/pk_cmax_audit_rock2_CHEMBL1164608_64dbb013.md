<!-- task_key=pk_cmax_audit:rock2_CHEMBL1164608 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Fluazuron -> ROCK2 (`rock2_CHEMBL1164608`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Veterinary Status and Complete Absence of Human PK
- **Regulatory & Clinical Status**: **Strictly veterinary ectoparasiticide** (`Acatak pour-on`, `CHEMBL1164608`, `oral=false`, `parenteral=false`, OpenFDA label not found, **`0` ClinicalTrials.gov trials**). Used topically in cattle (`2.5 mg/kg` pour-on, `PMID:34872579`, `PMID:40543358`) and experimentally in guinea pigs (`10 mg/kg`, `PMID:35689268`, `PMID:41011754`) to inhibit tick chitin synthesis (`PMID:31205477`).
- **PK & Physicochemical Profile**: **Zero human dosing, `%F`, `Cmax`, `PPB`, `t1/2`, or BBB data exist**. Highly lipophilic, poorly drug-like pesticide (`MW 506.21`, **`ALogP 6.44`**, `2` Ro5 violations [`MW > 500`, `ALogP > 5`], `PSA 80.32 Å²`, `QED 0.40`). In livestock, topical administration shows slow dermal/adipose persistence (`AUC0-31 = 589–1,276 ng·d/mL`, threshold `20–25 ng/mL`, `PMID:40543358`, `PMID:39260103`) and 2.9–3.3-fold transfer into suckling calves via milk (`PMID:34872579`).

## 2. ChEMBL Activity and Mammalian Toxicology Blockers
- **Targets vs. ROCK2**: **Zero** experimental bioactivity records in ChEMBL (neither ROCK2 nor any human target); docking `-10.515 kcal/mol`.
- **Toxicology & Safety Blockers**:
  - **Immunotoxicity**: Causes selective **depletion of CD8+ T lymphocytes** and potential host immunosuppression (`PMID:31205477`).
  - **Reproductive & Genotoxicity**: Decreases bovine oviduct epithelial cell viability and **induces DNA damage** (`comet assay`), abnormal pronuclear chromatin condensation, and impaired blastocyst development (`50–100 µg/mL`, `PMID:41004887`, `PMID:39047407`).
  - **Embryotoxicity**: Delays hatching in zebrafish embryos at `≥1.0 mg/L` (`PMID:42626850`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` human trials on ClinicalTrials.gov.
- **Conclusion**: Non-human veterinary pesticide with `ALogP 6.44` (`2` Ro5 violations), zero human PK, CD8+ immunotoxicity, and genotoxic/reproductive toxicity enforces `PK_SAFETY_BLOCK`.