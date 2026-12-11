## Target & Candidate Overview
- **Target**: `nlrp3` (NACHT, LRR and PYD domains-containing protein 3, `CHEMBL1741208`).
- **Candidate**: `BROAD_03332` — **Pexmetinib (ARRY-614)**, `CHEMBL3991932`, PubChem CID `24765037`, CAS `945614-12-0`, Phase 1/2.
- **Docking Summary**: Ensemble Vina `-10.291 kcal/mol`, 10 pocket contacts (`ARG578_A`, `ASP662_A`, `GLU629_A`).

## Verified ChEMBL Pharmacology & Clinical PK/Safety
- **Primary Mechanisms**: Dual **`p38alpha MAPK` (`CHEMBL260`)** and **`TIE-2` (`CHEMBL4128`)** inhibitor (`ABL1 Kd = 211 nM`, `ABL2 Kd = 351 nM`, `DDR1 Kd = 363 nM`). `0 / 605` active PubChem assays; `0` PubMed NLRP3 hits; `PAINS = 0`.
- **Clinical Safety & PK**: Oral Phase 1 MDS/AML trials showed predominantly Grade 1–2 rash, diarrhea, dry skin, fatigue, and anorexia (`300 mg BID` intolerable; up to `1,200 mg QD` tested without a formal RP2D) and **high interpatient PK variability** with unestablished steady-state `Cmax,u`.

## Regimen Classification & Verdict
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY`** -> **`UNCERTAIN_NEEDS_DATA`**. Advance to OpenMM MD and test NLRP3 ATPase IC50 vs `p38alpha`/`TIE-2` (`CAS 945614-12-0`).