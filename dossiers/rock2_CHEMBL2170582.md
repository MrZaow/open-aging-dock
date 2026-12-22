# Tier 1 Primary Audit: R-343 (`CHEMBL2170582`) vs. ROCK2 (`CHEMBL2973` / `UniProt:O75116`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(tentative/conditional: not viable as a `CHRONIC_DAILY_CANDIDATE` due to lack of oral bioavailability, missing human plasma PK, unvalidated ROCK2 potency, and potent picomolar/nanomolar immunosuppressive kinase off-targets if dosed systemically)*

R-343 (`CHEMBL2170582`, R940343) is a Phase 2 discontinued **inhaled** SYK kinase inhibitor (`CHEMBL2599`) developed by Rigel Pharmaceuticals for allergic asthma (`NCT01591044`). Although structurally novel relative to known ROCK2 ligands (`max_tanimoto = 0.2083`) and scoring favorably in consensus docking (`-10.19 kcal/mol`), critical translational gaps—most notably non-oral inhaled design (`oral: False` in ChEMBL), absence of human oral `%F` and unbound plasma `Cmax`, lack of experimental ROCK2 `IC50`/`Ki` or MD validation (`md_verdict: null`), and potent multi-kinase off-targets (`SYK IC50 = 0.45 nM`, `EGFR Ki = 35.0 nM`, `JAK2 Ki = 130.0 nM`)—preclude advancing it as a systemic geroprotector without new data.

---

## 2. Target & Structural Novelty (ROCK2 / `UniProt:O75116`)
- **PubMed & ChEMBL Novelty:** Zero PubMed records link R-343, R343, R940343, or `CAS 575484-78-5` to `ROCK2` (`CHEMBL2973`, `UniProt:O75116`) or aging/longevity pathways. None of the 8 nM bioactivity records for `CHEMBL2170582` in ChEMBL test `CHEMBL2973`.
- **Docking Profile:** Consensus docking score `-10.19 kcal/mol` (`conf1 = -10.47 kcal/mol`, `conf2 = -9.909 kcal/mol`) with `13` total contacts and `5` polar contacts across ATP-pocket/hinge residues (`ALA102_A`, `ARG100_A`, `ASP232_A`, `GLY101_A`, `GLY99_A`, `ILE98_A`, `LEU123_A`, `LEU221_A`, `LYS121_A`, `PHE103_A`).
- **Validation Gap:** `md_verdict = null` (no molecular dynamics stability or MM/PBSA interaction energy yet), and no biochemical `ROCK2` `Ki`/`IC50` exists to confirm whether docking reflects true sub-micromolar binding.

---

## 3. ChEMBL Pharmacology & Off-Target Polypharmacology
R-343 is annotated in ChEMBL solely as a `Tyrosine-protein kinase SYK inhibitor` (`CHEMBL2599`). Known verified nM activities for `CHEMBL2170582` show broad tyrosine-kinase potency:
- **SYK (`CHEMBL2599`):** `IC50 = 0.45 nM` (`pChEMBL 9.35`), `Ki = 1.8 nM` (`pChEMBL 8.74`), `EC50 = 27.0 nM` (`pChEMBL 7.57`)
- **Lyn (`CHEMBL3905`):** `Ki = 30.0 nM` (`pChEMBL 7.52`)
- **EGFR (`CHEMBL203`):** `Ki = 35.0 nM` (`pChEMBL 7.46`)
- **Lck (`CHEMBL258`):** `Ki = 116.0 nM` (`pChEMBL 6.94`)
- **JAK2 (`CHEMBL2971`):** `Ki = 130.0 nM` (`pChEMBL 6.89`)
- **FGFR4 (`CHEMBL3973`):** `Ki = 217.0 nM` (`pChEMBL 6.66`)

**Implication:** Even if R-343 binds ROCK2 in the nanomolar range, systemic concentrations sufficient to engage ROCK2 would maximally inhibit SYK (`0.45 nM`) and substantially inhibit Lyn (`30 nM`), EGFR (`35 nM`), Lck (`116 nM`), and JAK2 (`130 nM`), introducing strong immunosuppressive and epithelial/hematologic off-target liabilities incompatible with unmonitored chronic daily dosing.

---

## 4. Pharmacokinetics, Bioavailability & Human Exposure vs. Affinity
- **Route & Oral Bioavailability (`%F`):** ChEMBL classifies `CHEMBL2170582` as `oral: False`, `parenteral: False`, `topical: False` (`max_phase = 2.0`). Per patent/literature evaluation (`PMID:19552507`, WO-2009031011; `PMID:35130124`), R-343 (developed as a xinafoate salt) was deliberately engineered for **inhaled intrapulmonary delivery** to restrict systemic exposure rather than oral systemic therapy.
- **Physicochemical Profile (PubChem `CID 10344820`):** `MW = 474.4 g/mol`, `XLogP = 3.1`, `RotatableBondCount = 7`, `QED = 0.4115`.
- **Plasma `Cmax` vs. Predicted Affinity:** No human oral `%F`, oral `Cmax`, or unbound plasma `Cmax` values are published in PubMed or `NCT01591044` results. Because inhaled dosing (`1 mg` or `2 mg` BID) minimizes systemic plasma exposure and oral bioavailability is negligible/unestablished, systemic unbound `Cmax` cannot be verified to cover putative ROCK2 affinity.

---

## 5. Clinical Safety & Commercial Status
- **Clinical Trial Safety (`NCT01591044`):** In Rigel's completed Phase 2 SITAR trial (*Safety and Efficacy Study of Inhaled R940343 in Patients With Mild to Moderate Asthma*, `N = 301`, 8-week inhaled dosing at `1 mg` 1 puff BID and `2 mg` 2 puffs BID vs. placebo), inhaled R-343 was well-tolerated:
  - **Serious Adverse Events (SAEs):** `0/101` (2 mg BID), `0/100` (1 mg BID), `0/100` (Placebo).
  - **Other Adverse Events:** `36/101` (2 mg BID), `26/100` (1 mg BID), `48/100` (Placebo).
  - **Outcome:** Failed primary endpoint (`Change in FEV1`) and secondary endpoints; clinical development was discontinued for lack of efficacy rather than toxicity.
- **Safety Data Gaps:** No oral/systemic chronic toxicology, hERG, DILI, or carcinogenicity datasets are indexed in PubMed (`pubmed_pk_safety = []`). No black-box warning exists because the compound is unapproved.
- **CAS & Commercial Availability:** Verified as `CAS 575484-78-5` (`CID 10344820`). Listed by specialty chemical vendors for research use only; **not** FDA/EMA-approved and **not** available OTC.

---

## 6. Required Next Experiments
1. Biochemical `ROCK2` (`UniProt:O75116`) `IC50`/`Ki` assay and kinome selectivity panel vs. `SYK` (`CHEMBL2599`).
2. MD simulation stability check (`md_verdict`) of the `CHEMBL2170582`–ROCK2 complex.
3. Mouse/rat oral `%F` and hepatocyte first-pass clearance (`CLint`) + plasma protein binding (`fu,p`) before considering any systemic `INTERMITTENT_PULSE_ONLY` repurposing.