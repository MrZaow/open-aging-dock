## Executive Summary & Verdict

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY`  

Bifeprunox (`CHEMBL218166`, development code DU-127090; PubChem CID `208951`; CAS `350992-10-8`) is an unapproved, discontinued investigational atypical antipsychotic that shows a novel *in silico* binding pose against 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `CHEMBL1293255`) with consensus docking energy `-10.965 kcal/mol` and stable MD binding (`1.151 Å` mean RMSD, `-46 kcal/mol` interaction energy). However, it is **disqualified for aging/geroprotective repurposing** on clinical safety and target-selectivity grounds: (1) FDA issued a non-approvable letter in August 2007 and Solvay/Wyeth permanently terminated all clinical development in June 2009 following efficacy failures and severe safety flags—including a fatal case of acute hepatorenal failure in a clinical trial participant; (2) bifeprunox is a picomolar-to-low-nanomolar partial agonist at dopamine D2 (`Ki = 0.04–2.3 nM`) and serotonin 5-HT1A (`Ki = 9.3–64.57 nM`) receptors, causing dose-limiting CNS/GI adverse effects (nausea, vomiting, akathisia, dizziness, somnolence); and (3) >99% plasma protein binding restricts unbound human plasma concentrations at maximally tolerated oral doses (`20–40 mg/day`) to the sub-/low-nanomolar range.

---

## 1. Computational Binding & PubMed Novelty vs. `15-PGDH`

* **In Silico Profile (`CHEMBL1293255`):** Consensus docking score `-10.965 kcal/mol` (`Conf1 = -11.104`, `Conf2 = -10.827 kcal/mol`), QED `0.5744`, 15 protein-ligand contacts (2 polar) across `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A` (adjacent to the `NAD302_A` cofactor), and MD verdict `STABLE_BINDER` (`RMSD_mean = 1.151 Å`, `E_int = -46 kcal/mol`).
* **Structural & Literature Novelty:** Low structural similarity to known `15-PGDH` ligands (`max_tanimoto = 0.2143`). PubMed queries (`pubmed_novelty = 0` hits) and literature searches confirm **no published experimental evidence** linking bifeprunox to `15-PGDH` (`HPGD`) inhibition or prostaglandin metabolism.

---

## 2. ChEMBL Pharmacology & Off-Target Liability

Bifeprunox (`CHEMBL218166`) exhibits extreme potency at central monoaminergic GPCRs (`14` ChEMBL nM activity records; `PMID:21816144`, `PMID:24164194`):
* **Dopamine D2 Receptor (`CHEMBL217`, `CHEMBL339`):** Potent partial agonist with `Ki = 0.04 nM` (`pChEMBL 10.40`), `0.1 nM` (`10.00`), `0.6 nM` (`9.22`), `1.549 nM` (`8.81`), `2.2 nM` (`8.66`), `2.291–2.3 nM` (`8.64`), and `IC50 = 2.9 nM` (`8.54`).
* **Serotonin 5-HT1A Receptor (`CHEMBL214`, `CHEMBL273`):** High-affinity agonist/partial agonist with `Ki = 9.3 nM` (`pChEMBL 8.03`), `64.57 nM` (`7.19`), and `EC50 = 323.59 nM` (`6.49`).
* **Serotonin 5-HT2A Receptor (`CHEMBL322`):** Weak affinity (`Ki = 3311.31 nM`, `pChEMBL 5.48`).

Any systemic exposure intended to engage an unvalidated `15-PGDH` binding site would fully saturate central D2 and 5-HT1A receptors, guaranteeing profound neuropsychiatric and autonomic side effects.

---

## 3. Oral Bioavailability, PK & Clinical Dose Realism

* **Absorption & Metabolism:** Rapid oral absorption (`Tmax ≈ 2 h`) with estimated relative oral bioavailability `%F ≈ 54%`, terminal half-life `t1/2 ≈ 14.4 h`, and extensive hepatic clearance primarily via **CYP2C9** and **CYP3A4** (minor **CYP2D6**).
* **Plasma Exposure vs. Free Concentration:** In clinical schizophrenia trials (`PMID:18597078`; target doses `20–40 mg/day` reached via slow titration), mean steady-state `AUC_0-24h` is `~381.5 ng·h/mL` (20 mg/day) and `~825.1 ng·h/mL` (40 mg/day), corresponding to average total plasma concentrations of `~16–34 ng/mL` (`~41–89 nM`; MW `385.5 g/mol`, XLogP `4.2`). Because human plasma protein binding exceeds **99%** (`fu < 0.01`), **unbound plasma concentration** is restricted to roughly `<0.4–1.5 nM`—sufficient to occupy `0.04–2.2 nM` D2 receptors, but unsuited for safe systemic `15-PGDH` inhibition without severe CNS toxicity.

---

## 4. Clinical Safety, Regulatory Status & Commercial Access

* **Regulatory Rejection & Discontinuation:** Evaluated in multiple Phase 2/3 trials (`NCT00230828`, `NCT00134459`, `NCT00139906`), including two terminated Phase 3 studies (`NCT00366327`, `NCT00861497`). The FDA issued a **non-approvable letter in August 2007** citing insufficient efficacy and serious safety concerns, notably a **fatal case of acute hepatorenal failure** (liver and kidney failure progressing to coma and death). Global development was permanently discontinued in June 2009 (`PMID:18973393`).
* **Adverse Event Profile:** Dose-limiting nausea, vomiting, akathisia, dizziness, somnolence, GI distress, and antipsychotic class-level cardiovascular/QTc-monitoring liabilities preclude both chronic daily dosing and intermittent pulse dosing in healthy aging populations.
* **Lab & OTC Access:** **Not approved, not OTC, and not available as a generic.** Verified CAS numbers are `350992-10-8` (free base) and `350992-13-1` (mesylate salt), sold solely as a laboratory research chemical (e.g., Cayman Chemical, MedChemExpress).