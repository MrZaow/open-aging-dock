# Primary Audit: JNJ-38877605 (`rock2_BROAD_02339`) for ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is viable; clinical development was permanently halted due to human nephrotoxicity at subtherapeutic doses, and alternative dosing schedules failed to prevent renal crystal formation).

## 2. Compound Identity & In Silico Docking Summary
- **Name / ID:** JNJ-38877605 (`BROAD_02339`, PubChem `CID:46911863`)
- **CAS Numbers:** `943540-75-8`, `1072116-03-0`
- **Physicochemical Properties (PubChem):** MW `377.3` g/mol, `XLogP` `2.1`, `3` rotatable bonds, `QED` `0.4827`
- **Predicted ROCK2 (`CHEMBL2973`) Docking:** Consensus `-10.398 kcal/mol` (`conf1: -10.049`, `conf2: -10.746 kcal/mol`), `max_tanimoto` `0.1818` vs known ROCK2 ligands, `12` binding-site contacts (`3` polar) across `ALA102_A, ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, ILE98_A`.

## 3. Target Novelty & Pharmacology (PubMed / EuropePMC / Kinase Profile)
- **Known Primary Pharmacology:** JNJ-38877605 is a potent, orally administered ATP-competitive **c-Met (MET)** receptor tyrosine kinase inhibitor with an *in vitro* `IC50` of ~`4–4.7 nM` and ~600-fold selectivity over a broad panel of tyrosine and serine/threonine kinases (`PMID:25745036`).
- **ROCK2 & Aging Novelty:** Out of `156` EuropePMC publications referencing `JNJ-38877605`, only `2` co-mention `ROCK2` (`PMID:40071447`, `PMID:38468074`—unrelated pathway/NQO2 and HCC analyses) and `11` co-mention `aging` (primarily oncology/neurobiology studies). There is **no published experimental validation** of JNJ-38877605 inhibiting ROCK2 (`CHEMBL2973`) or extending lifespan/healthspan.

## 4. Human Pharmacokinetics, Bioavailability (%F) & Exposure
- **Clinical Dosing & Absorption (`NCT00651365`, `PMID:25745036`):** Administered orally in a Phase 1 `3+3` dose-escalation trial in advanced solid tumors at an initial starting dose of **`60 mg` once daily (OD)**, showing rapid oral absorption with `Tmax` at **1.5–4 hours** post-dose.
- **Bioavailability (`%F`) & Unbound `Cmax`:** Quantitative human absolute oral `%F` and therapeutic unbound plasma `Cmax` were **not established** because dose escalation was halted at the initial subtherapeutic `60 mg` OD cohort due to early dose-limiting toxicity and extensive **aldehyde oxidase** metabolism of its quinoline moiety (`PMID:25745036`).

## 5. Clinical Safety & Regulatory / Commercial Status
- **Terminated Phase 1 Trial (`NCT00651365`):** *"A Safety and Dose-finding Study of JNJ-38877605 in Patients With Advanced or Refractory Solid Tumors"* (`PHASE1`) was **`TERMINATED`**.
- **Mechanism of Human Nephrotoxicity (`PMID:25745036`):** Even at subtherapeutic doses, mild-to-recurrent **renal toxicity** occurred in virtually all dosed patients. Human (and rabbit, unlike rat/dog) **aldehyde oxidase** converts JNJ-38877605 into poorly soluble oxidative metabolites (`M1/3` and `M5/6`, plus `M10`), which precipitate as **renal crystals**, causing tubular degeneration and inflammatory kidney injury. Alternative dosing schedules and concomitant probenecid failed to prevent renal crystallization at pharmacologically active exposures, precluding further clinical development.
- **Commercial / OTC Availability:** Research-use-only chemical (`CAS 943540-75-8` / `1072116-03-0`, supplied by MedChemExpress, Selleckchem, Cayman Chemical). **Not FDA/EMA-approved and not available OTC or as a supplement.**