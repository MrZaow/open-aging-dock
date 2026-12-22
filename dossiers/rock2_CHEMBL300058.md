# Tier 1 Primary Audit: BREQUINAR SODIUM (`CHEMBL300058`) vs. ROCK2 (`CHEMBL2973`)

## Executive Decision & Regimen Fit
- **Verdict**: `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity repurposing).
- **Rationale**: Although brequinar sodium shows a favorable docking score against ROCK2 (`-10.043 kcal/mol`) and structural novelty (`max_tanimoto = 0.2278`), it is an unapproved, cytotoxic **dihydroorotate dehydrogenase (DHODH)** antimetabolite (`Ki = 12.0 nM`, `IC50 = 3.0–8.0 nM` on `CHEMBL1966`) with nonlinear clearance accumulation and severe clinical dose-limiting toxicities—including thrombocytopenia, leukopenia, severe mucositis, and desquamative skin rash (`PMID:2369734`, `PMID:8499153`).

---

## 1. Compound Identity & Commercial / Regulatory Status
- **Name**: Brequinar sodium (`CHEMBL300058`; parent acid `CHEMBL38434`)
- **CAS Number**: `96201-88-6` (verified via PubChem; CID `23663964`)
- **Physicochemical Properties**: MW `397.3 g/mol`, rotatable bonds `3`, QED `0.5298`
- **Clinical & Commercial Availability**: Investigational **Phase 2** small molecule (`NCT04575038`, `NCT04425252` completed in COVID-19; `NCT05166876` and `NCT03760666` terminated). **Not FDA-approved** and **not available OTC**; restricted to clinical research / chemical reagent supply.

---

## 2. Target Novelty & In Silico Docking Assessment
- **PubMed Novelty**: **Novel / Unvalidated**. Literature searches (`brequinar + ROCK2`) returned 0 hits, and `pubmed_novelty` is empty. While ROCK2 signaling is implicated in cellular senescence and fibrosis (`PMID:41839244`), no published experimental evidence links brequinar to ROCK2 inhibition.
- **ChEMBL Target Check**: **0 recorded activities** for `CHEMBL300058` or parent `CHEMBL38434` against human ROCK2 (`CHEMBL2973`).
- **Docking Summary**:
  - Consensus affinity: **`-10.043 kcal/mol`** (`conf1 = -9.953`, `conf2 = -10.134 kcal/mol`)
  - Structural novelty: `max_tanimoto = 0.2278`
  - Interactions: `10` contacts (`3` polar) at `ALA119_A, ARG100_A, GLU170_A, ILE98_A, LEU221_A, MET169_A, MET172_A, PHE384_A, VAL106_A, VAL153_A` (hinge/ATP-pocket residues).
  - Molecular Dynamics: Not executed (`md_verdict = null`).

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Brequinar has potent, well-established on-target pharmacology that acts as a dominant safety liability for longevity repurposing:
- **Primary Target — DHODH (`CHEMBL1966`)**:
  - `CHEMBL300058`: `Ki = 12.0 nM` (`pChEMBL = 7.92`)
  - Parent `CHEMBL38434`: `IC50 = 3.0–8.0 nM` and `Ki = 12.0 nM`
  - Blocks *de novo* pyrimidine nucleotide biosynthesis (`PMID:2369734`, `PMID:8499153`).
- **ADMET / Cellular Cytotoxicity**:
  - `CHEMBL612558` (ADMET): `IC50 = 15.0 nM` (`pChEMBL = 7.82`)
  - Broad antiproliferative/cytotoxic activity across NCI-60 cancer lines (e.g., `ACHN` `CHEMBL614519` `GI50 = 152.76 nM`; `DU-145` `CHEMBL613508` `GI50 = 262.42 nM`; `SF-539` `CHEMBL614860` `GI50 = 345.94 nM`; `HL-60` `CHEMBL383` `GI50 = 478.63 nM`).

---

## 4. Human Pharmacokinetics & Exposure vs. Predicted Affinity
- **Oral Exposure & Bioavailability**: Evaluated orally as single ascending doses (`0.5–4 mg/kg`) in stable renal, hepatic, and cardiac allograft recipients (`PMID:9506007`), yielding oral clearance (`CL/F`) of `12–19 mL/min` and terminal `t1/2` of `13–18 h` (vs. `~30 mL/min` IV clearance in oncology cohorts). Quantitative absolute oral bioavailability (`%F`) in humans was not explicitly reported in the retrieved clinical abstracts, though oral dosing achieves systemic exposure (also used in COVID-19 trials `NCT04575038`, `NCT04425252`).
- **Nonlinear Accumulation**: In Phase I IV studies (`36–300 mg/m2` daily × 5 days q4w, `PMID:2369734`; `2–350 mg/m2` daily × 5 days q4w, `PMID:8499153`), brequinar displayed saturable Michaelis-Menten elimination (`Vmax = 45 (ug/mL)/h` on day 1 falling to `30 (ug/mL)/h` on day 5; `Km = 123 ug`), causing a `47%` increase in AUC and `133%` increase in beta `t1/2` (`1.5–8.2 h`) upon repeat dosing.
- **Unbound Fraction (`fu`) vs. Target Window**: Clinical PK data indicate extensive human plasma protein binding (`>98%`), leaving `<2%` free drug. Reaching sufficient unbound plasma `Cmax` to engage an unverified off-target kinase (`ROCK2`) would simultaneously saturate DHODH (`Ki = 12.0 nM`), producing systemic pyrimidine starvation before any selective ROCK2 modulation could occur.

---

## 5. Clinical Safety & Disqualification Summary
- **Dose-Limiting Toxicities (DLTs)**: Phase I oncology trials established **myelosuppression (predominantly thrombocytopenia and leukopenia)**, **severe mucositis/stomatitis**, and **diffuse desquamative skin rash** as major DLTs directly correlated with plasma AUC and peak `Cmax` (`PMID:2369734`, `PMID:8499153`). Additional toxicities include nausea, vomiting, malaise, and transient transaminase elevations.
- **Why Rejected**:
  1. Potent nanomolar DHODH inhibition (`Ki = 12.0 nM`) drives unavoidable hematologic, mucosal, and immunosuppressive toxicity.
  2. Nonlinear clearance reduction during multi-day dosing precludes safe chronic daily administration (`CHRONIC_DAILY_CANDIDATE` ruled out).
  3. Zero biochemical proof of ROCK2 activity and unfavorable unbound-exposure safety margin rule out `INTERMITTENT_PULSE_ONLY` repurposing.