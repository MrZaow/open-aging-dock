## Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (Discontinued Phase 1 cytotoxic oncology PARP1/2 inhibitor; unsuitable for either chronic daily or intermittent pulse anti-aging repurposing against ROCK2).
- **Target Evaluated:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, `UniProt:O75116`).
- **Compound:** AZD2461 (`BROAD_00527`, `CHEMBL4098253`, PubChem `CID:44199317`, `CAS:1174043-16-3` / `1342899-73-3`).

---

## 1. Computational Docking & PubMed Novelty
- **Docking & Physicochemical Profile:** Consensus binding score `-10.361 kcal/mol` (`conf1 = -10.34`, `conf2 = -10.382 kcal/mol`) with 15 contacts (2 polar) across `ROCK2` residues (`ALA102_A, ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU170_A, GLY101_A, ILE98_A, LEU123_A, LEU221_A`). Scaffold novelty vs. known ROCK2 ligands is high (`max_tanimoto = 0.25`), with drug-like properties (`QED = 0.7371`, `MW = 395.4 g/mol`, `XLogP = 2.6`, `4` rotatable bonds). No molecular dynamics validation has been performed (`md_verdict = null`).
- **Literature Novelty (`AZD2461 × ROCK2`):** Zero PubMed hits (`0` results for `AZD2461 AND (ROCK2 OR ROCK1 OR "Rho kinase")`; pre-fetched `pubmed_novelty = []`). There is no biochemical or cellular evidence supporting `ROCK2` engagement by AZD2461.

---

## 2. Pharmacology & Off-Target Liability (`CHEMBL4098253` / PubChem BioAssays)
AZD2461 is an AstraZeneca follow-on **PARP1/PARP2 inhibitor** engineered to evade P-glycoprotein (`ABCB1`) efflux (`PMID:27550455`), although `ABCB1` still attenuates its brain penetration (`PMID:30252484`):
- **Primary Potency (PARP1/2):**
  - **PARP1:** `IC50 = 1.7 nM` (`0.0017 uM`, `[125I]-KX1` displacement in human OVCAR8 cells, PubChem `AID 1350577`); `2.0 nM` (`AID 1993745`); `2.8 nM` (`AID 1849657`); `5.0 nM` (HeLa PARP inhibition, `AID 1557960` / `AID 1949553`).
  - **PARP2:** `IC50 ~ 2 nM` (literature benchmark).
  - **PARP3:** `IC50 ~ 200 nM` — markedly weaker PARP3 inhibition relative to olaparib (`PMID:27550455`, `PMID:32342268`).
- **Secondary qHTS Off-Targets & Cytotoxicity (PubChem):**
  - **CYP450 inhibition:** `CYP3A7` (`5.01 uM`, `AID 1963596`), `CYP3A4` (`8.49 uM`, `AID 1645841`), `CYP2C9` (`23.92 uM`, `AID 1645842`).
  - **Epigenetic / viability hits:** `NSD2` (`8.33 uM` WT / `13.20 uM` p.E1099K, `AID 1645877`/`1645876`); cytotoxicity in MV4-11 AML cells (`14.81–18.64 uM`, `AID 1963823`/`1963824`) and NCI SR leukemia growth inhibition (`AID 2202672`).

---

## 3. Pharmacokinetics, Oral Bioavailability (%F) & Exposure Margin
- **Preclinical PK:** In rats (`10 mg/kg` PO), AZD2461 shows oral bioavailability `F ~ 65%` with `Cmax ~ 3.1 ug/mL` (`~7.8 uM` at `MW 395.4`, `Tmax ~ 1.2 h`), and IV (`2 mg/kg`) `Cmax = 8.3 ug/mL`; oral disposition and `ABCB1`-restricted CNS penetration were also characterized in `PMID:30252484`.
- **Human Clinical PK Gap:** The sole clinical study, Phase 1 dose-escalation `NCT01247168` (*An Open-Label, Dose-Escalation Study of AZD2461* in advanced solid tumors; `COMPLETED`), posted **no study results** (`hasResults = false`), and AstraZeneca never published human `Cmax`, `%F`, `AUC`, or MTD data following deprioritization.
- **Selectivity Hazard:** Because `PARP1/PARP2` inhibition occurs at `1.7–5 nM` while `ROCK2` (`CHEMBL2973`) affinity is purely hypothetical, any systemic concentration capable of engaging an unvalidated off-target would massively saturate `PARP1/2` (e.g., preclinical `Cmax ~ 7.8 uM` exceeds PARP1 `IC50` by `>1,500x`).

---

## 4. Clinical Safety, Translational Toxicity & Availability
- **Genotoxicity & Myelosuppression Risk:** Potent `PARP1/2` inhibition impairs base-excision / single-strand break DNA repair, driving replication-fork collapse, chromosomal instability, and class-wide hematologic toxicity (cytopenias, myelodysplasia risk). Critically, `PMID:27550455` demonstrated that AZD2461's lower PARP3 potency conferred apparent bone-marrow sparing in mice *only* because mouse bone marrow expresses high PARP3, whereas rat and human bone marrow express low PARP3—eliminating the tolerability advantage in rats and undermining clinical differentiation.
- **CAS & Commercial/OTC Status:** Verified `CAS:1174043-16-3` (also indexed as `1342899-73-3`, UNII `3K288XF5XJ`). AZD2461 is **not FDA/EMA-approved** and has **no OTC or supplement availability**; it is supplied strictly as a research reagent by chemical vendors (e.g., Selleckchem, MedChemExpress, InvivoChem).

---

## 5. Audit Conclusion
Despite clean docking (`-10.361 kcal/mol`) and novelty vs. `ROCK2` (`O75116`), AZD2461 (`CHEMBL4098253`) is a discontinued Phase 1 oncology cytotoxic/DNA-repair inhibitor with `1.7–5 nM` `PARP1/2` potency, non-translatable rodent bone-marrow sparing (`PMID:27550455`), CYP3A4/2C9 inhibition, and undisclosed human Phase 1 PK/DLTs (`NCT01247168`). **Regimen decision: `REJECTED_CLINICAL_SAFETY`.**