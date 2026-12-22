# Tier 1 Primary Audit: AMG-517 (`BROAD_00318` / `CHEMBL229430`) vs. ROCK2 (`CHEMBL2973`)

## Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** `REJECTED_CLINICAL_SAFETY`
- **Target Audited:** Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`)
- **Compound:** AMG-517 (`BROAD_00318`, `CHEMBL229430`, PubChem CID `16007367`, CAS `659730-32-2`)
- **SMILES:** `CC(=O)Nc1nc2c(Oc3cc(-c4ccc(C(F)(F)F)cc4)ncn3)cccc2s1`
- **Clinical Status:** Discontinued **Phase 1** analgesic candidate (Amgen); not an approved drug or OTC compound.

AMG-517 is a sub-nanomolar **TRPV1** antagonist whose clinical development was halted in Phase 1 after eliciting severe, concentration-dependent **hyperthermia (>40 °C / 104 °F)** in humans (`PMID:18337008`). Even though docking predicts plausible binding to ROCK2 (`-10.713 kcal/mol`) with zero prior PubMed novelty linking AMG-517 to ROCK2, systemic exposure required to test or engage ROCK2 would inevitably saturate TRPV1 (`IC50` 0.5–0.76 nM) and trigger unacceptable clinical hyperthermia.

---

## 1. PubMed Novelty & Computational Docking Assessment
- **PubMed Novelty vs. ROCK2:** **0 publications** (`pubmed_novelty: []`) and no reported ROCK2 biochemical assays linking AMG-517 to `CHEMBL2973`.
- **Structural Novelty:** Max Tanimoto similarity of **0.2469** to known ROCK2 ligands indicates a distinct benzothiazole-pyrimidine scaffold (`MW = 430.4 Da`, `XLogP = 4.6`, `4` rotatable bonds, `QED = 0.4612`).
- **In Silico Docking (Unvalidated):**
  - Consensus affinity: **-10.713 kcal/mol** (`conf1`: -10.866 kcal/mol; `conf2`: -10.561 kcal/mol).
  - Binding-site interactions: **16** total contacts, **3** polar contacts across `ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, ILE98_A, LEU123_A`.
  - Molecular Dynamics: **Not performed** (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).

---

## 2. ChEMBL Pharmacology & Known Off-Target Liability
- **Primary Potency (`CHEMBL229430`):** Potent, competitive, selective **TRPV1** antagonist:
  - Human TRPV1 `IC50` ≈ **0.5–0.76 nM** (capsaicin-induced), **0.62 nM** (proton/pH 5.0), **1.3 nM** (heat 45 °C); human `Kb` ≈ **6.2 nM** (rat `IC50` ≈ **0.9 nM**, `Kb` ≈ **4.2 nM**).
  - TRP channel selectivity: `IC50 > 20 uM` against TRPV2, TRPV3, TRPV4, TRPA1, and TRPM8.
- **Target-Engagement Mismatch:** No experimental `IC50` or `Ki` exists for AMG-517 on ROCK2 (`CHEMBL2973`). Because TRPV1 inhibition occurs at sub-nanomolar concentrations (`<1 nM`), TRPV1 blockade dominates systemic pharmacology well below typical kinase off-target thresholds.

---

## 3. Pharmacokinetics, Bioavailability (%F) & Exposure vs. Affinity
- **Physicochemical & Formulation Bottlenecks:** Extremely low thermodynamic aqueous solubility (`<1 ug/mL` in PBS and acidic media) and high lipophilicity (`XLogP = 4.6`) yield dissolution-rate-limited oral absorption in crystalline form. Preclinical PK work focused on cocrystals (`PMID:20665842`, `PMID:21287556`), amorphous solid dispersions (HPMCAS/HPMC), and S-SEDDS formulations, alongside rodent DBS microsampling (`PMID:21784595`, `PMID:22011182`, `PMID:25331858`).
- **Preclinical & Human Exposure:**
  - Preclinical minimally effective analgesic dose: **0.3 mg/kg**, producing plasma concentrations of **90–100 ng/mL** (~209–232 nM total at MW 430.4 Da).
  - Phase 1 human studies (`PMID:18337008`) evaluated single and multiple ascending oral doses up to **10 mg**; quantitative human oral `%F` and unbound plasma fraction (`fu_p` / unbound `Cmax`) are not reported in the retrieved abstracts, and `clinical_trials_count` on ClinicalTrials.gov is `0`.
  - **PK/PD Conclusion:** Even without exact unbound human `Cmax`, Phase 1 human plasma concentrations were sufficient to cause acute, exposure-dependent TRPV1-mediated hyperthermia.

---

## 4. Clinical Safety & Regulatory / Commercial Status
- **Human Clinical Safety Failure (`PMID:18337008`):** In Gavva et al. (*Pain* 2008), AMG-517 caused marked, reversible, plasma-concentration-dependent **hyperthermia** in healthy volunteers and exaggerated, prolonged hyperthermia exceeding **40 °C (104 °F)** in patients undergoing molar extraction (inflammatory/surgical stress). Although partial tachyphylaxis occurred with repeat 10 mg dosing, the severity and unpredictability of febrile spikes under inflammatory stress caused termination of systemic clinical development.
- **Commercial Availability:** Not approved for human use and **not available OTC**. Supplied strictly as a research chemical (`CAS 659730-32-2`) by MedChemExpress (`HY-10634`), Selleckchem (`S7115`), and Sigma-Aldrich.
- **Final Classification:** **`REJECTED_CLINICAL_SAFETY`** — unsuitable for either chronic daily or intermittent pulse systemic repurposing in aging due to mechanism-based human hyperthermia (>40 °C) at sub-nanomolar TRPV1-engaging exposures.