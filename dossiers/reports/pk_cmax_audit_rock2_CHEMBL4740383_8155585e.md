<!-- task_key=pk_cmax_audit:rock2_CHEMBL4740383 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Etrumadenant -> ROCK2 (`rock2_CHEMBL4740383`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Oral PK, and Plasma Exposure
- **Clinical Dosing Regimen**: Investigational oral dual adenosine `A2aR/A2bR` antagonist (`AB928`, `CHEMBL4740383`, `max_phase=2.0`, OpenFDA not found). Evaluated in Phase 1 healthy volunteers (`NCT` / `PMID:30569245`, `n=85`) at `10–200 mg` PO QD and `100 mg` PO BID, and in Phase 1b/2 oncology combinations (ARC-6 `NCT04381832`, ARC-9 `NCT04660812`) at chronic daily oral doses (`75–200 mg` range).
- **Human Plasma PK (`PMID:30569245` & ChEMBL `CHEMBL4699449`)**:
  - Linear, dose-proportional PK across `10–200 mg` QD (`Tmax = 2.0 h` SAD, `1.5 h` MAD; **`t1/2 = 20.0 h`**).
  - Human `75–200 mg` **`Cmax = 2,748.08 nM` (`2.75 µM` total)** in ChEMBL ADMET (`CHEMBL4699449`); plasma levels `≥1 µM` achieved `≥90%` adenosine-receptor pCREB inhibition (`PMID:30569245`). Postprandial state slowed absorption rate without altering extent (`AUC`).
- **PK & BBB Gaps**: Human absolute `%F`, `fu`/protein binding, and human CSF/brain PK were not printed in retrieved abstracts. High **`PSA = 139.42 Å²`** (`HBD 2`, `MW 426.48`, `ALogP 2.84`) disfavors passive BBB penetration, restricting exposure primarily to the periphery.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4740383`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 426.48`, `ALogP 2.84`, `PSA 139.42`, `0` Ro5 violations, `QED 0.50`.
- **Targets vs. ROCK2**: Potent **`A2aR` (`Ki = 0.851–1.5 nM`, `IC50 = 7.5 nM`)** and **`A2bR` (`Ki = 3.162 nM`, `IC50 = 31.4 nM`)** antagonist (`A1R IC50 = 87.3 nM`). Zero experimental `ROCK2` bioactivity in ChEMBL (`13` records); docking `-10.349 kcal/mol` (`md_verdict: null`).
- **Clinical Tolerability**: In `85` healthy volunteers (`PMID:30569245`), oral AB928 up to `200 mg QD` and `100 mg BID` was **well tolerated with no safety concern identified** and no perturbation of adenosine-sensitive physiologic parameters. In heavily pretreated oncology combinations (`PMID:41870279`, `PMID:43058188`), Gr ≥3 TEAEs (`82%` with FOLFOX/bev/zimberelimab; `6–57%` related in mCRPC) reflect cytotoxic/ICI co-therapies rather than monotherapy toxicity (`5%` discontinuation in ARC-9).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `22` oncology trials (`NCT04660812`, `NCT04381832`, `NCT05024097`, `NCT06048484`; `NCT05177770` terminated, `NCT04892875` withdrawn); `0` aging trials.
- **Conclusion**: Linear chronic oral dosing reaching `2.75 µM` total `Cmax` (`t1/2 = 20 h`) and clean healthy-volunteer tolerability support `PK_REACHABLE_CHRONIC` for peripheral exposure (noting unknown `fu`, `PSA 139.4 Å²` CNS restriction, and `0.85 nM` `A2aR` co-engagement).