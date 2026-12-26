# Primary Audit: OZ277 (Arterolane) Targeting Human 11β-HSD1 (`HSD11B1`)

## 1. Executive Summary & Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** *(short 3-day clinical dosing established; chronic daily dosing unvalidated and pharmacologically questionable due to reactive 1,2,4-trioxolane endoperoxide warhead and short half-life)*
- **Candidate:** **OZ277** (Arterolane / RBx11160; `CHEMBL404431`; PubChem CID `10475633`; CAS `664338-39-0`)
- **Target:** Human 11-beta-hydroxysteroid dehydrogenase 1 (`HSD11B1`, `11β-HSD1`, `CHEMBL4235`, UniProt `P28845` / `DHI1_HUMAN`, 292 aa)

OZ277 is a synthetic adamantane-spiro-1,2,4-trioxolane antimalarial with high structural novelty against `HSD11B1` (`max_tanimoto` = `0.1786`, zero PubMed hits linking OZ277 to 11β-HSD1 or aging) and strong in silico binding (`-10.712 kcal/mol` consensus; `STABLE_BINDER` in MD at `2.595 Å` RMSD and `-35.01 kcal/mol` interaction energy). Mechanistically, its **adamantane** moiety mimics classic 11β-HSD1 hydrophobic pharmacophores and contacts catalytic `SER170_A` and cofactor `NDP501_A`. However, wet-lab `HSD11B1` `IC50`/`Ki` data are completely absent, human unbound `Cmax` (`~5–11 nM`) and short `t1/2` (`2–4 h`) provide limited target coverage, and its endoperoxide bridge is engineered for Fe(II)-mediated free-radical generation (`PMID: 15318224`), precluding unverified chronic daily aging use.

---

## 2. Target Novelty & Structural Rationale
- **PubMed Novelty:** `0` publications linking OZ277 / arterolane to `HSD11B1` (`P28845`) or cellular senescence/aging (`pubmed_novelty: []`, confirmed via literature search).
- **Docking & MD Profile:**
  - Consensus affinity: **`-10.712 kcal/mol`** (`conf1`: `-10.401 kcal/mol`; `conf2`: `-11.024 kcal/mol`).
  - Binding site interactions (`14` contacts, `1` polar): engages catalytic triad `SER170_A`, NADPH cofactor `NDP501_A`, and hydrophobic pocket residues (`ALA172_A`, `ALA223_A`, `ALA226_A`, `ILE121_A`, `LEU126_A`, `LEU171_A`, `LEU215_A`, `LEU217_A`).
  - Molecular dynamics: **`STABLE_BINDER`**, mean RMSD `2.595 Å`, interaction energy `-35.01 kcal/mol`.
- **Physicochemical & Drug-Likeness:** MW `392.5 g/mol`, XLogP `2.4`, `4` rotatable bonds, QED `0.7178`, aqueous solubility `433,000 nM` (`433 µM`, `CHEMBL2362975`).

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Known Bioactivities (`12` nM records in ChEMBL37):**
  - **Primary Target (`CHEMBL364`, *Plasmodium falciparum*):** Potent nanomolar antiparasitic activity with `IC50` = `1.6–2.5 nM` (`pChEMBL` `8.60–8.80`) and `EC50` = `2.32–2.55 nM` (`pChEMBL` `8.59–8.63`).
  - **Unchecked Target Records (`CHEMBL612545`):** Weak micromolar activity (`IC50` = `7700.0 nM`, `pChEMBL` `5.11`; `Ki` = `7900.0 nM`, `pChEMBL` `5.10`).
  - **Human `HSD11B1` (`CHEMBL4235`):** No experimental `IC50` or `Ki` reported.
- **Mechanistic Liability:** The `1,2,4-trioxolane` (ozonide) pharmacophore undergoes heme/Fe(II)-dependent reductive cleavage to carbon-centered radicals (`PMID: 15318224`, `PMID: 19924861`). Whether the adamantane ring confers reversible non-covalent `HSD11B1` inhibition without peroxide degradation in human microsomes (where `HSD11B1` resides in the ER lumen) is untested.

---

## 4. Human Pharmacokinetics & Unbound Exposure vs. Affinity
- **Clinical Dose & Commercial Status:** **Prescription-only** (not OTC). Approved in India and select African countries (e.g., Nigeria) as **Synriam** (fixed-dose combination of **arterolane maleate 150 mg** + piperaquine phosphate 750 mg once daily for 3 days; Phase 2/3 trials `NCT00362050`, `NCT03452475`; `NCT02461186` withdrawn). Not FDA or EMA approved. CAS `664338-39-0` verified via PubChem (`CID 10475633`).
- **Oral Bioavailability (`%F`) & First-Pass Metabolism:** Quantitative human absolute `%F` is not published in clinical summaries. Oral absorption shows `Tmax` ~`2–3 h` (with a secondary peak ~`5 h`, or `4.5–5.25 h` in FDC), greater-than-dose-proportional exposure increases indicative of saturable first-pass hepatic metabolism/clearance, and >33% higher exposure with food (`PMID: 24242999`, `PMID: 24506317`). Co-administration with piperaquine boosts arterolane `Cmax` by `1.88–2.27`-fold and AUC by `1.57–1.97`-fold.
- **Plasma `Cmax`, Protein Binding & Unbound Exposure:**
  - Reported mean total human `Cmax` at the standard `150 mg` clinical dose (in FDC): **`60.26 ng/mL`** (`~153.5 nM` at MW `392.5 g/mol`; monotherapy `150 mg` `Cmax` would be ~`68–82 nM`).
  - Human plasma protein binding: **`~93%`** (`fu ≈ 0.07`, `PMID: 24506317`, `PMID: 25221689`).
  - **Estimated Unbound `Cmax,u`:** `153.5 nM × 0.07` ≈ **`10.7 nM`** (FDC) or **`~4.8–5.7 nM`** (monotherapy), with a short terminal `t1/2` of **`2–4 hours`** (`PMID: 24242999`).
- **PK/PD Margin:** Even if true `HSD11B1` `Ki`/`IC50` matches the ~14 nM theoretical equivalent of `-10.712 kcal/mol`, a transient `~5–11 nM` unbound peak with a `2–4 h` `t1/2` cannot sustain meaningful 24-hour 11β-HSD1 inhibition in adipose/liver/brain without higher or multi-daily dosing.

---

## 5. Clinical Safety & Chronic Regimen Feasibility
- **Short-Course Human Safety:** In healthy volunteer SAD/MAD trials (`PMID: 24242999`, time-invariant PK over short multi-day dosing in young and elderly subjects) and Phase 3 malaria studies (`PMID: 22586253`), arterolane + piperaquine showed acceptable 3-day tolerability (mainly mild vomiting, headache, dizziness). Transient QTc prolongations observed in clinical trials are largely attributable to piperaquine and fever resolution rather than direct arterolane hERG toxicity.
- **DILI, Reproductive & Chronic Toxicity:** Severe DILI is uncommon in 3-day malaria courses, and preclinical rat fertility/embryo-fetal studies of arterolane monotherapy established a NOEL/NOAEL of `25 mg/kg/day`. However, **no chronic (>7–28 day) human or long-term carcinogenicity/endocrine safety data** exist, and lifelong daily exposure to a redox-active `1,2,4-trioxolane` peroxide raises cumulative oxidative stress concerns.

---

## 6. Recommended Next Steps
1. **Experimental Biochemical Assay:** Run a human recombinant `HSD11B1` (`P28845`, `CHEMBL4235`) enzymatic `IC50`/`Ki` assay (cortisone-to-cortisol conversion) for OZ277 (`CAS 664338-39-0`), plus a non-peroxide adamantane analog control to determine if the endoperoxide is dispensable.
2. **Microsomal Stability:** Test OZ277 stability in human liver microsomes with NADPH/Fe(II) to verify whether ER-lumen `HSD11B1` catalysis is compatible with intact ozonide retention.