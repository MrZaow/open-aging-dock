<!-- task_key=pk_cmax_audit:ephx2_BROAD_02525 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Linifanib -> sEH / EPHX2 (`ephx2_BROAD_02525`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and Human Plasma Exposure
- **Clinical Development Status**: Investigational Phase 3 receptor tyrosine kinase inhibitor (`ABT-869`, `max_phase=3.0` in ChEMBL; unapproved—OpenFDA returned not found). Failed to meet OS non-inferiority/superiority vs sorafenib in a `1,035`-patient Phase III HCC trial at `17.5 mg` PO QD (`median OS 9.1 vs 9.8 mo`, `HR 1.046`, `PMID:25488963`).
- **Clinical Dosing & Plasma Cmax**:
  - `12.5 mg` PO QD (with carboplatin/paclitaxel, `PMID:24807459`): **`Cmax = 0.32 µg/mL` (`852.4 nM` at MW `375.41`)**, `Tmax = 2–3 h`, `AUC24 = 4.29 µg·h/mL`.
  - `0.05–0.25 mg/kg/day` PO QD (`PMID:22382879`, `PMID:22078932`): dose-proportional PK across `0.10–0.25 mg/kg`.
  - **Food & Diurnal Effects (`PMID:24810181`)**: Fed state reduces `Cmax` by **`40%`** (minimal `AUC` change); evening dosing lowers dose-normalized `Cmax` to `64%` of morning fasted levels.
- **%F, Protein Binding, and BBB**: Human `%F`, clinical `fu` (binds BSA site II in vitro, `PMID:28419132`), and human CSF/BBB PK were not quantified in retrieved EuropePMC abstracts (`MW 375.41`, `ALogP 4.90`, `PSA 95.83 Å²`, `HBD 4`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL223360`)**: `max_phase=3.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 375.41`, `ALogP 4.90`, `PSA 95.83`, `0` Ro5 violations, `QED 0.41`.
- **Potency vs. EPHX2**: Sub-nanomolar to low-nM multi-kinase inhibitor: **FLT3** (`Kd = 0.63 nM`), **c-Kit** (`Kd = 1.7 nM`), **PDGFRβ** (`Kd = 1.9 nM`), **VEGFR1** (`IC50 = 3.0 nM`), **CSF1R** (`IC50 = 3.0 nM`), **VEGFR2** (`IC50 = 4.0 nM`), **PDGFRα** (`Kd = 4.2 nM`), plus **RIPK1** necroptosis blockade (`PMID:37115711`). Zero experimental `EPHX2` bioactivity across `1,405` ChEMBL records; docking `-11.332 kcal/mol` (`STABLE_BINDER`, `RMSD 0.927 Å`).
- **Safety Blockers**: Clinical trials document high rates of severe anti-angiogenic/multikinase toxicity—**Grade 3/4 hypertension (`40%` at `0.25 mg/kg/day` in `PMID:22078932`; `21%` in `PMID:24810181`)**, **fatigue (`24%` Grade 3/4)**, **palmar-plantar erythrodysesthesia (`15%` Grade 3/4)**, **proteinuria**, **Grade 3 ALT elevation** and **T-wave inversion** DLTs (`PMID:22382879`), and severe cytopenias in combination (`PMID:24807459`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `19` total oncology trials (`NCT00716534`, `NCT00707889`, `NCT00718380`, `NCT00517920`); `0` aging trials.
- **Conclusion**: Failed Phase 3 anti-angiogenic TKI with `21–40%` Grade 3/4 hypertension, PPE, hepatotoxicity, and cardiac T-wave inversion at `0.63–4 nM` off-target potency mandates `PK_SAFETY_BLOCK`.