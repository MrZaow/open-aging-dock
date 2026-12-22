# Primary Scientific Audit: Risdiplam (`BROAD_03762`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`)
- **Candidate:** Risdiplam (`CHEMBL4297528`, PubChem `CID:118513932`, CAS `1825352-65-5`, MW `401.5`, XLogP `0.5`, QED `0.5532`)
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(pending experimental ROCK2 potency and selectivity validation)*

Risdiplam is an FDA-approved, orally bioavailable `SMN2` pre-mRNA splicing modifier (Phase 4, Evrysdi) that shows strong predicted docking affinity to ROCK2 (`-10.469 kcal/mol` consensus) with low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.1852`). However, zero experimental ROCK2 kinase inhibition data exist, molecular dynamics validation is absent (`md_verdict = null`), and risdiplam exhibits potent on-target splicing activity (`EC50 = 67.0 nM`) alongside known off-target splicing of cell-cycle/apoptosis genes (`FOXM1`, `MADD`) and reproductive toxicities.

---

## 2. PubMed Novelty & Docking Assessment
- **PubMed Literature Novelty:** Targeted PubMed search (`risdiplam AND (ROCK2 OR Rho-associated OR aging OR senescence)`) returned **0 publications**, confirming that ROCK2 modulation / geroprotective repurposing of risdiplam is completely unexplored in peer-reviewed literature.
- **In Silico Binding Metrics:**
  - Consensus score: **`-10.469 kcal/mol`** (`conf1 = -10.23 kcal/mol`, `conf2 = -10.707 kcal/mol`)
  - Interaction footprint: **16 contacts** (`3` polar contacts) engaging `ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LYS121_A`, `GLU170_A`, `LEU221_A`, `ALA231_A`, and `ASP232_A` (spanning the P-loop, catalytic lysine `LYS121`, and DFG motif `ASP232` region of ROCK2).
  - Structural novelty: `max_tanimoto = 0.1852` vs. known `CHEMBL2973` ligands.
  - Validation gap: `md_verdict = null` (`md_rmsd_mean_A = null`, `md_interaction_kcal = null`).

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Pharmacology (`CHEMBL4297528`):** Small-molecule `SMN2` pre-mRNA splicing modifier promoting exon 7 inclusion, with ChEMBL functional potency `EC50 = 67.0 nM` (`IC50 = 113.0–155.0 nM` in `CHEMBL612545` splicing/cellular assays).
- **Kinome / ROCK2 Evidence:** No confirmed `IC50` or `Ki` against `ROCK2` (`CHEMBL2973`) or other kinases in ChEMBL.
- **Known Off-Targets:**
  - **Transcriptomic splicing off-targets:** Modulates splicing of `FOXM1` (cell-cycle regulator) and `MADD` (apoptosis signaling), driving proliferative-tissue toxicities at high preclinical exposures.
  - **Cardiac ion channel (`CHEMBL240`, KCNH2/hERG):** `IC20 = 5.0 uM` (5,000 nM), indicating low clinical hERG risk relative to therapeutic plasma exposures.

---

## 4. Human Oral Pharmacokinetics & Free Cmax vs. Predicted Affinity
- **Oral Bioavailability (`%F`):** High human oral bioavailability (~**81%**, >80%; non-P-gp limited; bioequivalent between oral solution and `5 mg` tablet, fed or fasted).
- **Metabolism & Half-Life:** Primarily metabolized by hepatic `FMO3` (~75%) and `FMO1`, with minor `CYP1A1`/`2J2`/`3A4`/`3A7` contribution to inactive *N*-hydroxy metabolite M1; long human elimination half-life `t1/2 ≈ 50 hours`, reaching steady state in 7–14 days with ~3-fold accumulation.
- **Exposure vs. Target Engagement Margin:**
  - Adult clinical dose: **`5 mg` once daily** (`NCT05808764`, `NCT05115110`, `PMID:43188042`).
  - Clinical steady-state total `Cmax`: **`~100–200 ng/mL`** (`0.249–0.498 uM` at MW `401.5`).
  - Plasma protein binding: **`89%` bound to serum albumin (`fu = 0.11` / 11% unbound)** per FDA label and ChEMBL ADMET (`CHEMBL612558`).
  - **Unbound plasma `Cmax,u`:** **`~27–55 nM`**.
  - **Interpretation:** Free plasma exposure (`27–55 nM`) sits near the nominal thermodynamic translation of `-10.469 kcal/mol` (~20 nM) only if docking affinity holds without the typical 10–100x docking overestimation, and directly overlaps risdiplam's potent `SMN2` splicing `EC50` (`67.0 nM`). Empirical ROCK2 `IC50`/`Ki` is required to determine whether `27–55 nM` free drug achieves meaningful ROCK2 inhibition.

---

## 5. Clinical Safety, Commercial Status & Regimen Fit
- **Regulatory & Real-World Safety:** FDA-approved prescription drug (Evrysdi, max phase 4), supported by multi-year clinical trials (`NCT05115110`, `NCT05808764`, `NCT07403214`; `PMID:42385757`, `PMID:43158895`, `PMID:43188042`) without a boxed warning, severe clinical DILI signal, or clinically significant hERG liability (`IC20 = 5.0 uM` vs. `Cmax,u` `27–55 nM`).
- **Key Safety Warnings (FDA Label):**
  - **Embryo-fetal toxicity:** Teratogenic/embryolethal in animal studies; requires pregnancy testing and contraception (1 month post-dose for females).
  - **Male fertility impairment:** Reversible germ-cell/fertility toxicity in animals; males must use contraception and avoid sperm donation for 4 months post-dose.
  - **Preclinical epithelial/retinal/bone marrow findings:** Linked to off-target `FOXM1`/`MADD` splicing in rapidly dividing tissues at supratherapeutic exposures.
- **CAS & Commercial Availability:** Verified CAS **`1825352-65-5`** (`CID:118513932`). Available strictly as a **prescription-only** specialty pharmaceutical (Evrysdi `5 mg` tablets / oral solution); **not OTC**.
- **Regimen Fit (`INTERMITTENT_PULSE_ONLY`):** Chronic daily geroprotective dosing (`CHRONIC_DAILY_CANDIDATE`) is currently inappropriate for an unvalidated target due to continuous `SMN2` and off-target `FOXM1`/`MADD` splicing activity, reproductive/teratogenic precautions, and a ~50 h half-life. Only an intermittent/pulse regimen could be considered *if* biochemical ROCK2 `IC50` (<50 nM) and MD stability are experimentally confirmed first.

---

## 6. Recommended Next Steps
1. Run 100 ns molecular dynamics (`md_verdict`) on the docked ROCK2 (`CHEMBL2973`) complex to assess pose stability.
2. Perform a biochemical `ROCK2` enzymatic `IC50`/`Ki` assay (plus kinome panel) at 10 nM–10 uM to test whether inhibition occurs within the `27–55 nM` unbound clinical window.
3. Evaluate whether ROCK2-relevant senescence/SASP modulation can be separated from `FOXM1`/`MADD` splicing effects.