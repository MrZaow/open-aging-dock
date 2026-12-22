# Primary Audit Dossier: E-2212 (`CHEMBL2151205`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional only — insufficient data for `CHRONIC_DAILY_CANDIDATE`; not `REJECTED_CLINICAL_SAFETY`)*
- **Summary:** **E-2212** (`CHEMBL2151205`, PubChem `CID 46854987`, CAS `1123193-82-7`) is an investigational Eisai second-generation non-carboxylic acid γ-secretase modulator (GSM) that stalled after Phase 1 single-ascending-dose (SAD) testing (`NCT01221259`). Although E-2212 scores strongly in ROCK2 (`CHEMBL2973`) docking (`-9.971 kcal/mol`) with high structural novelty (`max_tanimoto = 0.1456`), there is **no experimental ROCK2 biochemical data (`IC50`/`Ki`) or MD validation**, **human oral bioavailability (`%F`) and unbound plasma `Cmax` are undisclosed**, **multi-dose human safety is absent**, and E-2212 is already a potent **7–17 nM** γ-secretase modulator creating substantial off-target/primary-pathway confounding.

---

## 2. Compound Identity, CAS Verification & Commercial Availability
- **Identifiers:** `CHEMBL2151205` | PubChem `CID 46854987` | CAS `1123193-82-7` | UNII `V9KGF25853`
- **SMILES:** `COc1nc(/C=C/c2nc3n(n2)CCC[C@H]3c2ccccc2C(F)(F)F)ccc1-n1cnc(C)c1`
- **Physicochemical Profile (PubChem `CID 46854987` / Input):** MW `480.5` g/mol, `XLogP = 4.8`, rotatable bonds `5`, `QED = 0.3882`.
- **Commercial / OTC Status:** **Not FDA/EMA-approved and not available OTC.** CAS `1123193-82-7` is verified on PubChem (`CID 46854987`), where E-2212 is listed exclusively as a research chemical via chemical vendors (`Chemical Vendors` section). Clinical development did not advance beyond Phase 1.

---

## 3. Target Novelty & In Silico Docking Assessment (`ROCK2` / `CHEMBL2973`)
- **Literature Novelty:** Searching EuropePMC/PubMed for `("E2212" OR "E-2212" OR "1123193-82-7") AND ("ROCK2" OR "ROCK-2" OR "Rho-associated")` yielded **0 relevant publications** (the sole text match, `PMID:31060342`, is an unrelated thyroid carcinoma RNA-seq study containing an incidental `"E2212"` string). No prior experimental or computational link to ROCK2 exists.
- **Docking & MD Status:** Consensus docking score `-9.971 kcal/mol` (`conf1 = -10.159 kcal/mol`, `conf2 = -9.782 kcal/mol`), `max_tanimoto = 0.1456`, `17` total contacts (`3` polar) engaging `ILE98_A, GLY99_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, LEU123_A, LEU221_A, ALA231_A, ASP232_A`. However, **`md_verdict`, `md_rmsd_mean_A`, and `md_interaction_kcal` are all `null`**, leaving binding stability unconfirmed, and high lipophilicity (`XLogP = 4.8`) increases non-specific docking risk.

---

## 4. Known Pharmacology & Off-Target Liability
*(Note: Direct ChEMBL API requests returned HTTP 500/timeout during audit; verified ChEMBL-derived bioassays were retrieved via PubChem BioAssay for `CID 46854987`.)*
- **Primary Target Activity (Human γ-Secretase Complex; UniProt `P49768`, `P49810`, `Q8WW43`, `Q92542`, `Q96BI3`, `Q9NZ42`):**
  - `AID 2077820` (`PMID:38848667`): `IC50 = 0.007 uM` (**7 nM**), modulation of human γ-secretase assessed as plasma Aβ42 reduction.
  - `AID 1590262` (`PMID:31122869`): `IC50 = 0.011 uM` (**11 nM**), Aβ42 reduction in mouse Neuro2a cells.
  - `AID 692103` (`PMID:21141968`): `IC50 = 0.017 uM` (**17 nM**), Aβ42 reduction.
  - `AID 1631517` (`PMID:27007185`): `EC50 = 0.017 uM` (**17 nM**), human γ-secretase modulation.
- **Selectivity Risk:** No ROCK2 `IC50`/`Ki` or broad kinome selectivity screen exists in public records. At `7–17 nM` potency on γ-secretase, any off-target ROCK2 engagement requiring higher concentrations would trigger near-complete γ-secretase Aβ42 modulation in vivo.

---

## 5. Human Oral PK, Bioavailability (%F), and Exposure vs. Affinity
- **Clinical Trial Data (`NCT01221259`, `PMID:24343761`):** Eisai evaluated single ascending oral doses (`10–250 mg`, randomized, double-blind, placebo-controlled, `n = 60` healthy subjects; `NCT01221259` completed with `hasResults = false` on ClinicalTrials.gov; `NCT02031536` in the automated feed is an unrelated terminated Everolimus trial).
- **PK Parameters (`PMID:24343761`):**
  - Rapid oral absorption: median `tmax = 0.5–1.0 h`.
  - Biphasic disposition with long terminal `t1/2 = 12.5–19.0 h`.
  - Elimination: renal excretion is a minor pathway (pointing toward hepatic/metabolic clearance).
  - PD proof of systemic oral exposure (`PMID:24343761`; `AID 1631521`, `AID 1631522`, `PMID:27007185`): dose-dependent plasma `Aβ(x-42)` lowering, peaking at `250 mg` (`ΔAUAC0-24h = 44.1%`, `Amax = 53.6%`).
- **Critical PK Gaps:** Exact **human oral bioavailability (`%F`)**, **total and unbound plasma `Cmax`** (`nM`), **first-pass hepatic extraction**, and **plasma protein binding (`fu`)** are **not disclosed** in `PMID:24343761` or `NCT01221259`. Because `ROCK2` `IC50`/`Ki` and unbound `Cmax` are unknown, the `unbound Cmax / ROCK2 Ki` margin cannot be calculated.

---

## 6. Clinical Safety & Regimen Fit Assessment
- **Observed Single-Dose Safety (`NCT01221259`, `PMID:24343761`):** Well tolerated across `10–250 mg` single oral doses; MTD was not reached up to `250 mg`. Adverse events were mild-to-moderate without a clear dose-dependent pattern, and no clinically significant abnormalities were seen in physical/ophthalmologic exams, vital signs, clinical labs, ECGs, or C-SSRS assessments.
- **Unresolved Safety Gaps:** No multi-dose (MAD) human tolerability, no published `hERG` `IC50`, no chronic DILI/hepatotoxicity, and no carcinogenicity or reproductive/endocrine safety data exist; clinical development was deprioritized/stalled after Phase 1.
- **Regimen Fit Justification:** Cannot be classified as `CHRONIC_DAILY_CANDIDATE` due to absence of multi-dose human safety, missing `%F`/unbound `Cmax`, unverified ROCK2 `IC50`/`Ki`, and potent (`7–17 nM`) γ-secretase modulation liability (long `t1/2` of `12.5–19.0 h` would accumulate on daily dosing). Classified provisionally as `INTERMITTENT_PULSE_ONLY` pending (1) MD stability verification, (2) recombinant ROCK2 (`CHEMBL2973`) `IC50`/`Ki` + kinome profiling, and (3) unbound human `Cmax` / `%F` and repeat-dose toxicology data.