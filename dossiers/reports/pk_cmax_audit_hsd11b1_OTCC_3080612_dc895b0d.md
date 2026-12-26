<!-- task_key=pk_cmax_audit:hsd11b1_OTCC_3080612 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK & Cmax Audit: 12-Ketolithocholic acid (`hsd11b1_OTCC_3080612`)

## 1. Candidate Identity & Target Context
- **Compound:** 12-Ketolithocholic acid (12-KLCA; 12-oxolithocholic acid; 3α-hydroxy-12-oxo-5β-cholan-24-oic acid)
- **Identifiers:** PubChem CID `3080612` | CAS `5130-29-0` | ChEMBL `CHEMBL1254076` | InChIKey `CVNYHSDFZXHMMJ-VPUMZWJWSA-N`
- **Physicochemical Profile:** MW `390.6` g/mol, XLogP `4.6`, TPSA `74.6` Å², HBD `2`, HBA `4`, Rotatable Bonds `4`
- **Target & Computational Prior:** 11β-hydroxysteroid dehydrogenase 1 (`hsd11b1`), Consensus Docking `-10.7` kcal/mol, MD Verdict `MARGINAL_BINDER`

---

## 2. Human Dosing, Oral Bioavailability (%F), and Pharmacokinetics
12-Ketolithocholic acid is an **endogenous gut microbiota-derived secondary oxo-bile acid** formed from deoxycholic acid (DCA) by bacterial 12α-hydroxysteroid dehydrogenases (12α-HSDH) and further reduced to epiDCA by 12β-HSDH (PMIDs `29549099`, `33938389`, `38062857`). It is **not** an FDA/EMA-approved drug or standardized clinical OTC supplement.

| PK Parameter | Verified Human Evidence / Estimate | Notes & Evidence Basis |
| :--- | :--- | :--- |
| **Human Oral Dosing Regimen** | **None established** | No approved or standardized clinical/OTC oral dose in humans; preclinical studies (e.g., colitis models, PMID `38062857`) use animal dosing only. |
| **Oral Bioavailability (`%F`)** | **Uncharacterized (expected low/variable systemic `%F`)** | No human `%F` study exists. As an unconjugated hydrophobic bile acid (`XLogP 4.6`), luminal 12-KLCA undergoes enterohepatic cycling, high hepatic first-pass extraction/conjugation, and gut microbial back-conversion to DCA/epiDCA (PMID `33938389`). |
| **Human Plasma `Cmax` (Total)** | **No exogenous `Cmax`; endogenous ~10–50 nM** | Targeted LC-MS/MS bile acid profiling in healthy humans shows trace endogenous serum/plasma concentrations of ~10–50 nM (mean ~20–30 nM / 0.02–0.03 µM); elevated in non-obese NAFLD (PMID `42495514`) and female cholelithiasis-risk NAFLD cohorts (PMID `40499663`). |
| **Plasma Protein Binding (`fu`)** | **Not directly measured (`fu` est. ≤ 0.01–0.05)** | Unconjugated hydrophobic monohydroxy/oxo-bile acids (`XLogP 4.6`) bind extensively to serum albumin (>95–99%). |
| **Estimated Unbound `Cmax`** | **~0.1–2.5 nM (endogenous baseline)** | Derived conservatively from 10–50 nM total endogenous plasma levels × `fu` 0.01–0.05. Exogenous oral unbound `Cmax` is unknown. |
| **Elimination Half-Life (`t1/2`)** | **Not established in humans** | Governed by enterohepatic recycling and hepatic conjugation/clearance rather than classic single-compartment elimination. |
| **BBB Penetration** | **Minimal / unverified** | No human CSF PK data. Anionic carboxylate + TPSA `74.6` Å² + high albumin binding restrict passive brain entry. Peripheral serum 12-KLCA inversely tracked white-matter fractional anisotropy in an ADNI early-AD cohort (PMID `41242346`), reflecting peripheral gut-liver axis associations rather than CNS target exposure. |

---

## 3. Target Potency Comparison (11β-HSD1) & ClinicalTrials.gov Audit
- **Target Potency Gap:** ChEMBL (`CHEMBL1254076`) contains **zero** recorded bioactivity entries against human 11β-HSD1 (`HSD11B1`). The few archived HTS entries show only weak micromolar activity on unrelated targets (12.6–89.1 µM), and reported literature signaling (e.g., PXR agonism EC50 ~31.3 µM; VDR/FXR modulation in colonic ILC3s, PMIDs `38062857`, `43153901`) also operates in the **micromolar** range. Unlike C7-oxo bile acids (e.g., 7-oxolithocholic acid), which directly interact with mammalian 11β-HSD1, C12-oxo bile acids are primarily substrates for microbial 12α/12β-HSDH. Combined with its `MARGINAL_BINDER` MD verdict, any plausible 11β-HSD1 inhibition would require micromolar unbound concentrations—**3 to 4 orders of magnitude above** endogenous unbound plasma levels (~0.1–2.5 nM).
- **ClinicalTrials.gov Audit:** Zero trials test 12-ketolithocholic acid. Note that the single API match `NCT07650123` (*"7-Ketolithocholic Acid in Prediabetes"*, status `RECRUITING`, supplement `7-KLCA`) evaluates the **C7-keto positional isomer (7-KLCA)**, not 12-KLCA.

---

## 4. Verdict
**`PK_LOW_EXPOSURE`** — 12-Ketolithocholic acid has no established human oral dosing regimen, no measured `%F`, and no exogenous human PK/Cmax data. Endogenous human plasma concentrations are trace (~10–50 nM total; estimated unbound ~0.1–2.5 nM), far below plausible micromolar potency thresholds for a `MARGINAL_BINDER` lacking documented 11β-HSD1 activity.