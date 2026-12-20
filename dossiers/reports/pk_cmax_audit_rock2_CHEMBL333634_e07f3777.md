<!-- task_key=pk_cmax_audit:rock2_CHEMBL333634 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Floxacrine -> ROCK2 (`rock2_CHEMBL333634`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Solubility, and PK Gaps
- **Clinical Development & Failure**: Legacy 1970s/1990s acridinedione antimalarial (`CHEMBL333634`, `max_phase=2.0` metadata, OpenFDA not found, `CT.gov = 0`). `PMID:21630666` documents that floxacrine and its analogs **"failed just prior to clinical development because of suboptimal activity, poor solubility, and rapid induction of parasite resistance."**
- **Zero Human PK**: **Human clinical dose, `%F`, `Cmax`, `t1/2`, `fu`, and CSF/BBB PK are completely absent** from EuropePMC and ClinicalTrials.gov. `PMID:37367621` notes poor solubility, low mitochondrial accumulation, and low tissue bioavailability for parent floxacrine (`MW 407.77`, `ALogP 4.82`, `PSA 59.30 Å²`, `HBD 1`).

## 2. ChEMBL Properties, Mechanism, and Safety Blockers
- **ChEMBL (`CHEMBL333634`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 407.77`, `ALogP 4.82`, `PSA 59.30`, `0` Ro5 violations, `QED 0.59`.
- **Targets vs. ROCK2**: Only *Plasmodium falciparum* phenotypic activity (`EC50 = 270–478 nM`) in ChEMBL (`2` records). Zero experimental `ROCK2` bioactivity; docking `-10.091 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**:
  1. **Mitochondrial Complex III Inhibition**: Acts as a **cytochrome *bc*1 complex inhibitor** (`PMID:37367621`), raising mitochondrial respiration/ROS liability.
  2. **Primate Hemorrhagic Syndrome**: In rhesus monkeys (`PMID:117747`), daily `40.0 mg/kg` (the maximum tolerated dose) was **productive of a hemorrhagic syndrome in some subjects**.
  3. **Structural Alert**: Bears an endocyclic `N`-hydroxy (`N-OH`) acridinedione group (`PMID:25466924`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials (`ct_all=0`, `ct_aging=0`); zero human efficacy/safety or `ROCK2` studies.
- **Conclusion**: Preclinical failure for poor solubility/bioavailability, zero human PK, mitochondrial Complex III inhibition, and primate hemorrhagic syndrome at MTD enforce `PK_SAFETY_BLOCK`.