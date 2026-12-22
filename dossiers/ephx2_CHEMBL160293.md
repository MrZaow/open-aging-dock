# Primary Audit Dossier: Amesergide (`CHEMBL160293`) on Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable as a `CHRONIC_DAILY_CANDIDATE` or OTC geroprotector; cannot be cleared for `INTERMITTENT_PULSE_ONLY` without experimental EPHX2 `IC50`/`Ki`, MD stability confirmation, and human PK margin data).
- **Rationale:** Amesergide (`LY237733`, CAS `121588-75-8`) is an unapproved, discontinued Phase 2 ergoline 5-HT2A/2C antagonist that docks strongly into the human sEH (`EPHX2`, `UniProt:P34913`) active site (`-11.662 kcal/mol`) with high structural novelty (`max_tanimoto = 0.2676`, `0` prior PubMed links to EPHX2). However, it lacks any empirical EPHX2 bioactivity (`0` ChEMBL nM records), lacks MD validation (`md_verdict: null`), lacks published human `%F` and unbound `Cmax`, and carries potent sub-nanomolar off-target 5-HT2 antagonism (`-Log KB = 9.67`, ~`0.21 nM`) plus preclinical maternal toxicity and a clinical rhabdomyolysis report.

---

## 2. Target Validation & Docking Novelty
- **Aging Target (`EPHX2` / `CHEMBL2409` / `UniProt:P34913`):** Bifunctional soluble epoxide hydrolase has robust aging/inflammaging literature (`131` PubMed hits for EPHX2/epoxide hydrolase and aging/longevity/senescence, including cardiovascular and Alzheimer's disease progression studies such as `PMID:43101376` and `PMID:43078836`).
- **In Silico Pose & Novelty:**
  - Consensus affinity: **`-11.662 kcal/mol`** (`conf1: -11.769 kcal/mol`, `conf2: -11.556 kcal/mol`), `11` total contacts / `2` polar contacts.
  - Pocket engagement: Interacts with key EPHX2 active-site residues (`ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU417_A`, `LEU499_A`, `MET419_A`, `PHE267_A`, `PHE497_A`, `TRP336_A`, `TRP525_A`), including catalytic triad/hydrolase-pocket residues `ASP335` and `TRP336`.
  - Structural novelty: `max_tanimoto = 0.2676` vs. known ChEMBL sEH ligands; `0` ChEMBL activity records on `CHEMBL2409`; `0` PubMed co-publications linking amesergide to EPHX2.
  - Physicochemical profile (`PubChem CID:9821951`): MW `393.6` g/mol, `XLogP = 4.1`, `3` rotatable bonds, `QED = 0.8254`.
  - Molecular dynamics status: Not yet run (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).

---

## 3. Pharmacology & Off-Target Liability
- **Primary Mechanism (ChEMBL & Literature):** Amesergide is a selective **5-HT2 / 5-HT2A / 5-HT2C receptor antagonist** (`CHEMBL1124822`: rat `CHEMBL2093870` 5-HT2 `-Log KB = 9.67`, corresponding to `KB ≈ 0.21 nM`; `PMID:1731051`).
- **Additional Serotonergic & Functional Off-Targets:**
  - **5-HT7 / vascular receptors:** Competitive antagonism in canine coronary artery (`-log KB = 6.7`, `KB ≈ 200 nM`; `PMID:8667223`).
  - **Neuroendocrine axis (Humans):** Oral amesergide completely blocked `0.5 mg/kg` PO d-fenfluramine-induced prolactin release in healthy male volunteers (`PMID:8853213`).
  - **Platelet function:** Fully inhibits serotonin-amplified human platelet aggregation (`PMID:2125095`).
  - **Active metabolite:** Major metabolite **4-hydroxyamesergide** exhibits equal or ~3-fold greater in vivo vascular 5-HT2 potency and prolongs duration of action after oral dosing (`PMID:8027933`).
- **Selectivity Risk:** Because 5-HT2 blockade occurs at sub-nanomolar concentrations (`~0.21 nM`) and is amplified by 4-hydroxyamesergide, achieving systemic free concentrations needed for an unverified EPHX2 off-target effect without profound central/peripheral 5-HT2 antagonism is pharmacologically unfavorable.

---

## 4. Human Pharmacokinetics, Dose, & Exposure Gap
- **Oral Activity & Metabolism:** Confirmed orally active in humans (`PMID:8853213`, `PMID:15377745`) and rodents (`PMID:8027933`), consistent with `XLogP = 4.1` and BBB penetration. Undergoes hepatic biotransformation to active 4-hydroxyamesergide (`PMID:8027933`) and was evaluated with the dextromethorphan probe test (`PMID:7981017`) for CYP2D6 metabolic interaction.
- **Missing PK Parameters:** Because Eli Lilly discontinued development at Phase 2 (`max_phase = 2.0`, `first_approval = null`, `clinical_trials_count = 0` on ClinicalTrials.gov), exact **human absolute oral bioavailability (`%F`), clinical mg dose, and unbound plasma `Cmax`** are not published in open-access sources. Thus, an unbound `Cmax` vs. predicted EPHX2 affinity margin cannot be verified.

---

## 5. Clinical Safety, Regulatory & Commercial Availability
- **Regulatory Status:** Investigational Phase 2 drug (`CHEMBL160293`), discontinued prior to Phase 3/NDA (`first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`).
- **Observed Safety Signals:**
  - **Clinical adverse event:** Case report of **rhabdomyolysis** after moderate alcohol intake and physical training during amesergide treatment (`PMID:7817348`).
  - **Developmental/maternal toxicity:** In pregnant rabbits (`PMID:8529820`), maternal NOEL was very low at **`0.2 mg/kg/day`** (reduced food intake at `2` and `15 mg/kg`; depressed weight gain at `15 mg/kg`, developmental NOEL `15 mg/kg`). In CD rats (`PMID:8529820`, `PMID:8118111`), maternal toxicity and reduced fetal weight occurred at `30 mg/kg` (NOEL `10 mg/kg`).
  - **Hematologic/endocrine class effects:** 5-HT2A/2C-mediated prolactin blunting (`PMID:8853213`) and antiplatelet modulation (`PMID:2125095`).
- **CAS & Commercial Availability:** Verified **CAS `121588-75-8`**. **Not OTC** and not commercially marketed as a medicine; available only as a laboratory research chemical.

---

## 6. Next-Step Recommendations
1. **Do not advance** to chronic human repurposing; **Tier 2 prioritization** requires first running **MD simulation** (`100 ns` on `UniProt:P34913`) to test pose stability of the ergoline core in the sEH hydrolase pocket.
2. If MD holds, measure direct **recombinant human EPHX2 `IC50`/`Ki`** and assess **4-hydroxyamesergide** cross-reactivity, noting that sub-nanomolar 5-HT2 antagonism (`~0.21 nM`) will likely dominate any in vivo regimen unless structure-activity optimization removes serotonergic affinity.