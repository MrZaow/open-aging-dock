# Primary Audit: Metesind (`CHEMBL9440`) vs. ROCK2 (`CHEMBL2973`)

## Executive Summary & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)
- **Rationale:** Although Metesind has no prior literature linking it to ROCK2 and exhibits a strong docking score (`-10.283 kcal/mol`; conf1 `-10.121`, conf2 `-10.444`, 10 binding-site contacts), it is a discontinued, intravenously administered cytotoxic antifolate and potent thymidylate synthase (TS) inhibitor (`Ki = 2.0 nM`). Clinical development was halted in Phase I due to dose-limiting hepatotoxicity (transaminitis and Grade 4 hyperbilirubinemia), rendering it clinically unsafe for geroprotective repurposing.

---

## 1. Target Novelty & Structural Docking Profile
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`)
- **PubMed Novelty:** `0` publications link Metesind (`AG-331`, CAS `138384-68-6`) to `ROCK2`.
- **Docking & Physicochemical Profile:**
  - Consensus affinity: `-10.283 kcal/mol` (`conf1 = -10.121 kcal/mol`, `conf2 = -10.444 kcal/mol`)
  - Binding contacts: `10` total (`1` polar), interacting with `ILE98_A`, `VAL106_A`, `ALA119_A`, `VAL153_A`, `MET169_A`, `GLU170_A`, `LEU221_A`, `ALA231_A`, `ASP232_A`, and `PHE384_A`.
  - Properties (PubChem CID `3047716` / ChEMBL `CHEMBL9440`): MW `436.54 Da`, `XLogP = 2.2` (`ALogP = 3.25`), `PSA = 85.73 Å²`, `HBD = 2`, `HBA = 5`, `QED = 0.6414`, `0` Lipinski violations, `max_tanimoto = 0.2`.

---

## 2. ChEMBL Pharmacology & Off-Target Cytotoxicity
Metesind (`AG-331`) is a lipophilic, non-classical, non-polyglutamatable antifolate engineered via structure-based design by Agouron to inhibit **thymidylate synthase (TS)** independently of the reduced folate carrier (`PMID:9816165`, `PMID:9668195`):
- **Primary Potency on Thymidylate Synthase:**
  - `CHEMBL1952` (Thymidylate synthase): `Ki = 2.0 nM` (`pChEMBL = 8.70`) and `Ki = 15.0 nM` (`pChEMBL = 7.82`)
  - `CHEMBL6137` (Thymidylate synthase): `Ki = 5400.0 nM` (`pChEMBL = 5.27`)
- **Cellular Cytotoxicity:**
  - `CHEMBL386` (L1210 leukemia): `IC50 = 300.0 nM` (`pChEMBL = 6.52`) and `490.0 nM` (`pChEMBL = 6.31`)
  - `CHEMBL382` (CCRF-CEM human leukemia): `IC50 = 460.0 nM` (`pChEMBL = 6.34`)
  - `CHEMBL614157` (GC3/MTK- colon carcinoma): `IC50 = 900.0 nM` (`pChEMBL = 6.05`)
- **Mechanistic Genotoxicity Liability:** TS blockade depletes dTTP and elevates dUTP, driving uracil misincorporation into DNA, uracil-DNA glycosylase-mediated strand breaks, and thymine-less apoptosis (`PMID:10847455`). Moreover, exogenous thymidine only partially rescues cells at high `AG-331` concentrations, indicating a secondary cytotoxic off-target mechanism (`PMID:9220499`), and mutant `ABCG2` confers cross-resistance (`PMID:16612649`).

---

## 3. Human PK, Oral Bioavailability & Exposure Margin
- **Route & Formulation:** Developed clinically only as a parenteral IV lyophilized powder for injection using its water-soluble glucuronate salt (`PMID:15193714`, `PMID:9816117`, `PMID:10321509`), unlike oral/IV analog AG337 (nolatrexed) (`PMID:9816165`).
- **Oral Bioavailability (`%F`) & Realistic Oral Cmax:** No human oral `%F` or oral `Cmax` data exist; chronic oral/OTC dosing is unestablished and non-viable given IV-only oncology development.
- **Clinical IV Pharmacokinetics:**
  - In a 5-day continuous IV infusion Phase I trial (`25–1000 mg/m²/day` q3w, `n = 29`; `PMID:9816117`), total clearance was `11.6–30.0 L/h/m²`, steady-state volume of distribution (`Vss`) was `279.5–758.7 L/m²`, harmonic mean terminal `t1/2` was `20.2 h`, and `<5%` was excreted unchanged in urine. Plasma deoxyuridine rose `1.8–3.8-fold` at `100–1000 mg/m²`, confirming on-target TS inhibition in humans.
  - In a single vs. 5-day IV bolus/infusion Phase I trial (`12.5–225 mg/m²` single; `50–800 mg/m²/day x 5d`; `PMID:10321509`), clearance dropped from `81.7 L/h` (single) to `30.4 L/h` (multiple dose) and `t1/2` prolonged from `6.8 h` to `9.9 h`, demonstrating schedule-dependent nonlinear accumulation.

---

## 4. Clinical Safety, Regulatory & Commercial Status
- **Dose-Limiting Hepatotoxicity (DILI):**
  - `PMID:9816117` reported acute reversible elevations of bilirubin, AST, ALT, and GGT at `>=400 mg/m²/day`, occurring in 100% of patients at `>=600 mg/m²/day`, and **Grade 4 reversible hyperbilirubinemia** in 2/2 patients at `1000 mg/m²/day` (DLT), alongside fatigue, nausea, vomiting, diarrhea, and fever.
  - `PMID:10321509` observed transaminase elevations starting at `200 mg/m²/day x 5d`, plus fever and malaise (without significant myelosuppression).
  - Both trials explicitly concluded that the dose-related hepatotoxicity profile precluded further clinical development (`PMID:9816117`, `PMID:10321509`).
- **Regulatory & Commercial Verification:**
  - **CAS:** `138384-68-6` (verified via PubChem CID `3047716`).
  - **Approval / OTC Status:** Unapproved experimental drug (`CHEMBL9440`: `max_phase = 2.0` in ChEMBL, `first_approval = null`, `dosed_ingredient = false`, `black_box_warning = 0`, `ClinicalTrials.gov` count = `0`). Available solely as a research chemical reagent, not an approved medicine or OTC supplement.

---

## 5. Final Audit Conclusion
Despite clean ROCK2 novelty and strong predicted binding (`-10.283 kcal/mol`), Metesind (`CHEMBL9440`) is a **discontinued cytotoxic TS inhibitor (`Ki = 2.0 nM`)** lacking oral bioavailability data and carrying **clinically established dose-limiting hepatotoxicity (Grade 4 hyperbilirubinemia and transaminitis)** plus DNA-damaging antifolate activity. It is **rejected** (`REJECTED_CLINICAL_SAFETY`) for aging intervention.