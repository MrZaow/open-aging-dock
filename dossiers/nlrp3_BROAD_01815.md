# Tier 1 Primary Audit: Flibanserin (`BROAD_01815`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or intermittent pulse aging repurposing due to FDA Boxed Warning, severe CYP3A4/alcohol hypotension-syncope risk, mouse carcinogenicity signals, and overwhelming nanomolar CNS monoaminergic off-target activity).

---

## 1. Structural & Docking Summary
- **Candidate:** Flibanserin (`BROAD_01815`; ChEMBL: `CHEMBL231068`; PubChem CID: `6918248`; CAS: `167933-07-5`; MW: `390.4 Da`; XLogP: `3.3`; QED: `0.7444`).
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3; `CHEMBL1741208`; UniProt: `Q96P20`).
- **Docking & Novelty:** Predicted consensus binding affinity is `-9.507 kcal/mol` (`conf1: -9.424 kcal/mol`, `conf2: -9.59 kcal/mol`) with `16` contacts (`5` polar) across `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLU629_A, GLY229_A, ILE411_A, LEU413_A, LEU628_A, MET408_A`. Maximum Tanimoto similarity to known NLRP3 ligands is low (`0.2065`), indicating a novel computational scaffold. Molecular dynamics (`md_verdict`) has not yet been executed (`null`).

## 2. PubMed Novelty & Known Pharmacology
- **Target Novelty:** PubMed queries returned **0 publications** linking flibanserin to `NLRP3` or the `inflammasome`. One preclinical mouse study (`PMID:39117265`, *Eur J Pharmacol* 2024) reported secondary modulation of HPA-axis and maladaptive neuroinflammation in murine depressive pseudodementia via serotonergic/adrenergic circuitry, without direct NLRP3 binding or inflammasome assay evidence.
- **Primary Pharmacology (Off-Target Liability):** Flibanserin (`CHEMBL231068`, FDA-approved `Phase 4` / Addyi for HSDD; e.g., `NCT00491829`, `NCT00360555`) is a high-affinity CNS serotonergic/dopaminergic agent:
  - **5-HT1A receptor agonist** (`CHEMBL214` / `CHEMBL273`): ChEMBL `Ki = 11.75–11.8 nM`, `EC50 = 630.96 nM` (literature human recombinant `Ki ~ 1 nM`).
  - **5-HT2A receptor antagonist:** `Ki ~ 15–49 nM`.
  - **Dopamine D4 partial agonist/antagonist:** `Ki ~ 4–24 nM`; **5-HT2B / 5-HT2C antagonist:** `Ki ~ 88–89 nM`.
  - Repurposing flibanserin for peripheral/systemic NLRP3 inhibition would inevitably saturate central 5-HT1A/5-HT2A/D4 receptors at therapeutic exposures.

## 3. Human Oral Bioavailability, PK & Dose Realism
- **Oral Absorption & First-Pass Metabolism:** Per the FDA Addyi label (`NCT01188603`, `NCT01134965`), human absolute oral bioavailability (`%F`) is **~33%**, limited by extensive hepatic first-pass metabolism primarily via **CYP3A4** (and minor CYP2C19), with terminal `t1/2 ~ 11 h`. Preclinical delivery work has investigated nanocrystal sublingual (`PMID:34176378`), spanlastics (`PMID:36559120`), and nasal lipid carriers (`PMID:32801690`) to bypass first-pass clearance.
- **Clinical Plasma Cmax (Unbound) vs. Predicted Affinity:** At the standard clinical dose (`100 mg PO` at bedtime), total mean plasma `Cmax` is `419 ng/mL` (`~1.07 uM` / `1073 nM`, `Tmax ~ 0.75 h`). However, flibanserin is **~98% plasma protein bound** (primarily albumin), yielding a realistic **unbound `Cmax` of only ~21.5 nM (`8.4 ng/mL`)**.
- **PK/Affinity Mismatch:** A `-9.507 kcal/mol` docking score corresponds nominally to `Kd ~ 100–200 nM` (`298–310 K`), ~5–10-fold above unbound human `Cmax` (~`21.5 nM`), and unoptimized docking hits typically exhibit `uM`-range experimental `IC50`s. Dose escalation to reach `uM` free NLRP3 coverage is clinically impossible due to acute hypotension, syncope, and CNS depression.

## 4. Clinical Safety & Regulatory Fit (`REJECTED_CLINICAL_SAFETY`)
- **FDA Boxed Warning:** Severe **hypotension and syncope** when co-administered with **alcohol**, **moderate/strong CYP3A4 inhibitors** (strictly contraindicated), or in **hepatic impairment** (strictly contraindicated). Real-world FAERS safety evidence has been tracked over a decade (`PMID:42402429`).
- **CNS & Carcinogenicity Signals:** Mandatory bedtime dosing due to CNS depression/somnolence. In 2-year mouse carcinogenicity bioassays (FDA label), statistically significant, dose-related increases in **malignant mammary tumors** (adenoacanthomas/adenocarcinomas) occurred in female mice at `3x` and `10x` human clinical AUC, alongside hepatocellular adenomas/carcinomas at higher exposures.

## 5. Commercial & OTC Access
- **CAS:** `167933-07-5` (research chemical available from standard vendors).
- **Clinical Supply:** Prescription-only branded drug (Addyi, 100 mg); **not OTC** and **no FDA-approved US generic** exists (US patent exclusivity extends to May 2028; regional generics exist outside the US, e.g., `NCT04494191`). Given the boxed warning, narrow therapeutic window, and `21.5 nM` unbound `Cmax`, flibanserin is rejected for aging/NLRP3 repurposing.