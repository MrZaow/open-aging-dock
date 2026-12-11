## Target & Candidate Overview
- **Target**: `nlrp3` (NACHT, LRR and PYD domains-containing protein 3, `CHEMBL1741208`).
- **Candidate**: `BROAD_00206` — **Adavivint / Lorecivivint (SM04690)**, `CHEMBL4297639`, PubChem CID `135565709`, CAS `1467093-03-3`, Phase 1–3 OA.
- **Docking Summary**: Ensemble Vina `-10.611 kcal/mol` (`conf1=-10.594`, `conf2=-10.628`), `max_tanimoto=0.2045`, QED `0.244` (low QED / 5-ring hinge binder), 17 contacts / 2 polar contacts.

## Verified ChEMBL Pharmacology & Off-Target Profile
- **Primary Mechanisms**: Dual **DYRK1A** (`CHEMBL2292`) and **CLK2** (`CHEMBL4225`) kinase inhibitor.
- **ChEMBL Potencies (27/41 activities < 100 nM)**: `DYRK1A EC50 = 5.0 nM` (`Kd = 19.95 nM`), `CLK1 Kd = 5.89 nM`, `CLK2 EC50 = 6.0 nM` (`IC50 = 7.8 nM`), `CLK4 IC50 = 21.0 nM`. PubChem assays: `0 / 65` active. Direct NLRP3 hits: **0**.

## PubMed Novelty & Clinical PK Realism
- **PubMed Novelty**: `"adavivint" AND NLRP3` returned **0 hits**. Clinical OA literature: PMIDs `38381849`, `41519310`.
- **PK Gap**: Lorecivivint is administered strictly via **intra-articular (IA) knee injection** to limit systemic exposure; plasma `Cmax` after IA injection is minimal and oral human systemic PK/tolerability for 5–8 nM pan-CLK/DYRK1A Wnt modulation is unestablished.

## Regimen Classification & Verdict
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY` (local IA context only)** — requires (1) OpenMM MD check, (2) direct NLRP3 ATPase / IL-1beta biochemical IC50 vs `5–8 nM` DYRK1A/CLK2 activity, and (3) systemic PK/tox evaluation before any systemic aging claim. Commercially available under CAS `1467093-03-3`.