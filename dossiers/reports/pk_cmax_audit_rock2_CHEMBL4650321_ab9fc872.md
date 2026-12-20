<!-- task_key=pk_cmax_audit:rock2_CHEMBL4650321 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Orelabrutinib -> ROCK2 (`rock2_CHEMBL4650321`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Plasma Protein Binding, and BBB Penetration
- **Dosing & Trial Landscape**: Investigational/ex-US BTK inhibitor (`ICP-022`, `Innobruka`; `127` ClinicalTrials.gov trials, `114` PK/Phase 1/safety-filtered; OpenFDA `not_found_or_404`), dosed orally at **`150 mg QD`** in lymphomas (`NCT06656221`, `NCT06566807`, `NCT05926427`, `NCT06290817` `PMID:42979656`) and **`50 mg QD`** in ITP/AHA (`NCT07400250`, `PMID:43017086`, pediatric `1.5 mg/kg/day` max `50 mg` `PMID:43167536`).
- **Protein Binding & Unbound CSF Exposure (`PMC13273950` / `PMID:42310786`, `PMC13730837` / `PMID:42979656`)**:
  - Plasma protein binding is **`93.5%` (`fu = 0.065`)**.
  - On Cycle 3 Day 1 in `12/13` PCNS-LBCL patients (`PMID:42310786`), mean CSF concentrations across DL1–3 were **`16.4 ng/mL` (`38.4 nM`), `36.2 ng/mL` (`84.7 nM`), and `54.8 ng/mL` (`128.2 nM` at `MW 427.50`)**, yielding protein-binding-corrected **unbound CSF/plasma ratios of `51.5%` (DL1), `53.8%` (DL2), and `65.5%` (DL3)** (median CSF `28.7 ng/mL` = `67.1 nM` and unbound CSF/plasma `59.8%` cited in `PMID:42979656`; validated plasma/CSF UHPLC-MS/MS `5–1,000 ng/mL` in `PMID:42453028`).
  - Quantitative human oral `%F` and standalone plasma `Cmax`/`t1/2` were not printed in retrieved abstracts (`ALogP 4.53`, `PSA 85.52 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4650321`)**: `max_phase=3.0` (`NCT06378138`), `black_box_warning=0`, `withdrawn_flag=false`, `MW 427.50`, `ALogP 4.53`, `PSA 85.52`, `0` Ro5 violations, `QED 0.59`.
- **On-Target Potency vs. ROCK2**: Irreversible covalent **BTK (`CHEMBL5251`) inhibitor (`IC50 = 1.6 nM`, `pChEMBL = 8.80`)**, **Tec (`CHEMBL4246`, `IC50 = 37.2 nM`)**, and **EGFR (`CHEMBL203`, `IC50 = 5,900 nM`)**. Zero experimental `ROCK2` bioactivity in ChEMBL (`18` records; docking `-10.11 kcal/mol`).
- **Safety Blockers**:
  1. **Severe Cytopenias & Infections**: In Phase II R-CDOP combo (`NCT06290817`, `PMID:42979656`), `67.6%` had Grade 3–4 TRAEs—**neutropenia (`59.5%`), anemia (`24.3%`), thrombocytopenia (`16.2%`)**; real-world RBTL (`PMID:42910270`) saw `92.5%` TEAEs, `7.5%` discontinuations, and **1 treatment-related death from severe thrombocytopenia**. Pediatric CRITP monotherapy (`PMID:43167536`) showed **`50%` infections and `50%` rash**.
  2. **Hepatotoxicity & BTKi Bleeding**: DL2/DL3 PCNS-LBCL had Grade 3 lung infection and Grade 3 ALT/AST elevation (`PMID:42310786`); BTKi class carries platelet-dysfunction bleeding and late-stage hepatotoxicity liabilities (`PMID:42518914`, `PMID:42999879`).

## 3. Audit Conclusion
- Despite high CNS penetration (`51.5–65.5%` unbound CSF/plasma), irreversible `1.6 nM` BTK blockade causing immunosuppression, infections, severe thrombocytopenia/neutropenia, and transaminitis mandates `PK_SAFETY_BLOCK`.