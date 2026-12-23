# Tier 1 Primary Audit: NORGESTREL (`CHEMBL2107797`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (profound endocrine toxicity / steroid hormone off-target saturation, hepatic/breast-cancer contraindications, and FDA Boxed Warning on combination formulations).
- **Summary:** Although racemic norgestrel exhibits a favorable rigid docking score against Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`) of `-10.136 kcal/mol` with high scaffold novelty (`max_tanimoto = 0.1277`) and zero prior PubMed evidence linking it to ROCK2 inhibition, it is a potent synthetic progestin and androgen receptor ligand (`CHEMBL3072`, `IC50 = 18.62 nM`) with picomolar-to-low-nanomolar SHBG affinity (`CHEMBL3305`, `Kd = 1.23 nM`). Achievable unbound plasma concentrations at realistic clinical or OTC doses (`0.075 mg/day`) are sub-nanomolar to low-nanomolar and cannot safely engage ROCK2 without overwhelming endocrine toxicity.

---

## 2. Structural & Docking Profile
- **Compound:** Norgestrel (`CHEMBL2107797`, PubChem `CID: 4542`, CAS `6533-00-2`), MW `312.4 g/mol`, `XLogP = 3.3`, `QED = 0.7461`, rotatable bonds `2`.
- **SMILES:** `C#CC1(O)CC[C@H]2[C@@H]3CCC4=CC(=O)CC[C@@H]4[C@H]3CC[C@@]21CC`
- **Docking Scores:** Consensus `-10.136 kcal/mol` (`conf1 = -10.426 kcal/mol`, `conf2 = -9.845 kcal/mol`); MD refinement not yet performed (`md_verdict: null`).
- **Binding Pocket Contacts:** `11` total contacts (`3` polar) across ROCK2 active-site/hinge residues: `ALA119_A, ARG100_A, ASP218_A, ASP232_A, GLU170_A, ILE98_A, LEU221_A, MET169_A, MET172_A, PHE384_A`.
- **Chemical Novelty:** `max_tanimoto = 0.1277` relative to known ROCK2 inhibitors.

---

## 3. PubMed Novelty & Target Pharmacology
- **PubMed Novelty (`ROCK2`):** **Novel computational hit** (`pubmed_novelty: []`). Literature review confirms no published experimental studies linking norgestrel or its active D-(-)-enantiomer levonorgestrel to ROCK1 or ROCK2 enzymatic inhibition (`PMID:42904430`, `PMID:42778304`).
- **ChEMBL Known Pharmacology (`41` nM activity records):**
  - **Sex hormone-binding globulin (`CHEMBL3305`):** `Kd = 1.23 nM` (`pChEMBL = 8.91`)
  - **Androgen receptor (`CHEMBL3072`):** `IC50 = 18.62 nM` (`pChEMBL = 7.73`)
  - **Progesterone receptor (UniProt `P06401`):** Primary clinical target (potent synthetic progestin agonist).
  - **Weak micromolar assay hits:** DNA polymerase iota (`CHEMBL5391`, `Potency = 631.0 nM`), Prelamin-A/C (`CHEMBL1293235`, `2818.4 nM`, `pChEMBL = 5.55`), ATAD5 (`CHEMBL1741209`, `5802.4 nM`), EHMT2 (`CHEMBL6032`, `10000.0 nM`), and NRF2 (`CHEMBL1075094`, `16360.1 nM`).

---

## 4. Oral Bioavailability, PK & Dose Realism
- **Oral Bioavailability (%F):** Racemic norgestrel (50:50 D-levonorgestrel / L-dextronorgestrel) is rapidly and nearly completely absorbed orally, with **`85%–100%` oral bioavailability** for active levonorgestrel, minimal first-pass gut/hepatic metabolism, and `Tmax` of `1.5–2 h` (`PMID:42873096`). No specialized liposomal/phytosome formulation is required for oral absorption.
- **Plasma Protein Binding & Unbound `Cmax`:** Extensively bound (**`90%–99%`**) to SHBG (`Kd = 1.23 nM`) and serum albumin. At the OTC progestin-only contraceptive dose (`0.075 mg/day`, Opill; `PMID:42107816`), steady-state concentrations remain very low (`sub-nM` unbound). Even at `10–20×` higher acute levonorgestrel emergency-contraception doses (`0.75–1.5 mg`), total `Cmax` reaches `~10–19 ng/mL` (`~32–61 nM` total), translating to only **sub-nanomolar to low-nanomolar unbound `Cmax`** (`~0.3–6 nM`).
- **PK vs. Affinity Gap:** Any systemic exposure sufficient to test putative ROCK2 inhibition (`~37 nM` nominal free IC50/Kd equivalent from `-10.136 kcal/mol`) would require extreme supratherapeutic dosing far above endocrine saturation thresholds.

---

## 5. Clinical Safety & Regulatory Warnings
- **Severe Endocrine Toxicity:** Chronic systemic use for an aging/ROCK2 indication in general adult/elderly or male populations would cause unacceptable progestogenic and androgenic endocrine disruption (gonadotropin suppression, menstrual/bleeding disturbances, androgenic effects via `CHEMBL3072` `IC50 = 18.62 nM`).
- **FDA Boxed Warning & Contraindications:** Combination norgestrel/estrogen oral contraceptives carry an **FDA Boxed Warning** for serious cardiovascular events (DVT, PE, stroke, MI) in women >35 years who smoke. Norgestrel-only products (Opill) omit the estrogen boxed warning but are **contraindicated** in known/suspected breast cancer, pregnancy, undiagnosed abnormal genital bleeding, and benign/malignant liver tumors or acute/severe hepatic impairment (`NCT04676776`, `NCT03301207`, `NCT00662454`).

---

## 6. Lab & OTC Access
- **CAS:** `6533-00-2`
- **Availability:** Widely available as a cheap generic research chemical and **FDA-approved OTC contraceptive** (`Opill`, `0.075 mg` tablet) as well as prescription combination tablets; however, clinical repurposing is disqualified by endocrine toxicity.