# Tier 1 Primary Audit: AMG-208 against ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)*

AMG-208 (`CHEMBL496102`, CAS `1002304-34-8`) is an unapproved, discontinued/stalled Phase 1 oncology MET/VEGFR2 kinase inhibitor. Although docking suggests strong predicted binding to Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`), human Phase 1 clinical trial data (`PMID:26155941`) demonstrate serious cardiovascular, hematologic, and hepatic dose-limiting toxicities (DLTs), a prolonged 21.4–68.7 h plasma half-life, and potent nanomolar on-target c-Met/VEGFR2 engagement at even the lowest tested clinical dose.

---

## 2. Compound Identity & Regulatory/Commercial Status
- **Name / IDs:** AMG-208 (`BROAD_00315`, `CHEMBL496102`, `DB08079`, `CHEBI:90626`, `CID:24864821`, UNII `Y2SR66P7VM`)
- **CAS Number:** `1002304-34-8` (verified via PubChem `CID:24864821`)
- **InChIKey:** `HEAIZQNMNCHNFD-UHFFFAOYSA-N`
- **Physicochemical Properties:** MW `383.4` g/mol, XLogP `3.1`, Rotatable Bonds `5`, QED `0.4578`, Max Tanimoto `0.2135`
- **Clinical & Commercial Availability:** Investigational small-molecule oncology agent only (`NCT00813384` Phase 1 completed; `NCT02420587` Phase 2 in mCRPC withdrawn). **Not FDA-approved and not available OTC**; sold strictly as a research-grade reagent (e.g., MedChemExpress, Selleckchem, Cayman Chemical).

---

## 3. PubMed Novelty & Computational Docking Profile
- **PubMed Novelty:** **0** PubMed articles link AMG-208 (`1002304-34-8`) to `ROCK2`, `ROCK`, `aging`, or `senescence` (only 2 PubMed records mention AMG-208 overall: `PMID:26155941` and `PMID:31694696`). Thus, ROCK2 repurposing is computationally novel but lacks any experimental validation.
- **ROCK2 (`CHEMBL2973`) Docking:** Consensus score `-10.301 kcal/mol` (`conf1 = -10.442 kcal/mol`, `conf2 = -10.16 kcal/mol`), `15` binding contacts (`1` polar contact) involving `ALA102_A, ALA231_A, ARG100_A, ASP232_A, GLU105_A, GLY101_A, GLY104_A, GLY99_A, ILE98_A, LEU123_A`. Molecular dynamics validation has not yet been performed (`md_verdict: null`).

---

## 4. ChEMBL Pharmacology & Off-Target Profile
No experimental `IC50` or `Ki` for AMG-208 against ROCK2 (`CHEMBL2973`) was found in PubChem BioAssay or literature. Instead, AMG-208 is a potent nanomolar multikinase inhibitor:
- **c-Met (Primary Target):** Biochemical `IC50 = 4.4–9.3 nM` (PubChem AID 2236453 `4.4 nM`; AID 408230 `9 nM`; wild-type MET `IC50 = 5.2 nM` in `PMID:26155941`); cellular HGF-mediated c-Met autophosphorylation `IC50 = 46 nM` (AID 408231); Kinobeads `Kd = 2 nM` (`0.002 uM`, AID 1425125) and `28 nM` (`0.028 uM`, AID 1425076).
- **VEGFR2 & RON:** Inhibits VEGFR2 with `IC50 = 112 nM` (`PMID:26155941`) and also targets RON kinase.
- **CYP450 DDI Liability:** Time-dependent inhibitor of human CYP3A4 (`IC50 = 4.1 uM`, AID 444460 / 2236452) and antagonist in CYP3A4/CYP2C9 assays (`0.756 uM`, AID 1645841 / 1645842).

---

## 5. Human Oral Bioavailability, PK & Exposure vs. Affinity
In the first-in-human Phase 1 study (`PMID:26155941`, `PMCID:PMC4621921`, `NCT00813384`; N = 54 advanced solid tumor patients dosed orally at 25–400 mg QD):
- **Oral Bioavailability (%F) & Absorption:** Preclinical rat oral `%F` is ~43%, and oral administration in humans produced dose-linear exposure increases (10- to 12-fold across 25–400 mg), confirming substantial oral systemic absorption.
- **Plasma PK & Accumulation:** Mean elimination `t1/2 = 21.4–68.7 hours`, yielding 1.81- to 3.43-fold accumulation by Day 28. At 400 mg QD (Day 28), mean total `Cmax = 18.4 ug/mL` (~`48.0 uM`) and `AUC0-24h = 245 ug·h/mL`.
- **Unbound Exposure vs. Targets:** Day 28 mean **unbound trough concentrations ranged from `12.3 nM` (at 25 mg) to `199 nM` (at 400 mg)**. Thus, even at the lowest clinical dose (25 mg), unbound trough exposure already exceeds wild-type c-Met `IC50` (`5.2 nM`), and at 300–400 mg exceeds VEGFR2 `IC50` (`112 nM`). Without sub-nanomolar ROCK2 potency (unverified), selective ROCK2 engagement without potent c-Met/VEGFR2 inhibition is pharmacologically impossible.

---

## 6. Clinical Safety Assessment (`PMID:26155941`)
Although formal MTD was not reached up to 400 mg QD, AMG-208 caused severe multikinase-class toxicities in `PMID:26155941`:
- **Six Dose-Limiting Toxicities (DLTs, 200–400 mg):**
  - Grade 4 acute myocardial infarction (300 mg)
  - Grade 3 prolonged QT interval (300 mg)
  - Grade 3 hypertension (2 cases at 400 mg, consistent with VEGFR2 blockade)
  - Grade 3 increased AST (200 mg; hepatotoxicity/DILI signal)
  - Grade 3 thrombocytopenia (200 mg)
- **Grade >= 3 Treatment-Related AEs (13/54 patients, 24.1%):** Anemia (5.6%, n = 3), hypertension (3.7%, n = 2), prolonged QT (3.7%, n = 2), and thrombocytopenia (3.7%, n = 2). Most common any-grade AEs were fatigue (44.4%) and nausea (33.3%).
- **Why Intermittent Pulsing Fails:** With a human plasma `t1/2` of 21.4–68.7 hours, CYP3A4 time-dependent inhibition (`IC50 = 4.1 uM`), and unbound trough exposure exceeding c-Met `IC50` (`5.2 nM`) even at 25 mg, intermittent pulse dosing would still expose healthy aging patients to prolonged multikinase inhibition, QTc prolongation, cardiovascular ischemic events, hypertension, cytopenias, and transaminitis.