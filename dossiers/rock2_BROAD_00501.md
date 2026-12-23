# Tier 1 Primary Audit: Axitinib (`rock2_BROAD_00501`) vs ROCK2 (`CHEMBL2973`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)

---

## 1. Compound & Target Identification
* **Candidate:** Axitinib (`BROAD_00501` / `CHEMBL1289926`, PubChem `CID 6450551`, CAS `319460-85-0`, alt CAS `1528729-60-3`)
* **Physicochemical Properties:** MW `386.5 g/mol`, XLogP `4.2`, Rotatable Bonds `5`, QED `0.5242`
* **Target:** Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`, UniProt `O75116`)
* **In Silico Docking Summary:** Consensus `-10.14 kcal/mol` (`conf1: -9.976 kcal/mol`, `conf2: -10.303 kcal/mol`), `max_tanimoto = 0.2048`, 19 contacts (3 polar), key residues: `ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `GLU105_A`, `ALA119_A`, `LEU122_A`, `GLU170_A`, `ASP232_A`.

---

## 2. PubMed & ChEMBL Target Novelty / Experimental Refutation
* **Direct Experimental Refutation on ROCK2 (`CHEMBL2973` / `O75116`):** Although axitinib has not been published specifically as a ROCK2 aging modulator (`pubmed_novelty: []`), it **has already been directly tested against human ROCK2** in two landmark kinome-wide profiling studies and shown to be **inactive**:
  * **Davis et al. Kinome Panel (`PMID:22037378`, `CHEMBL1908390`, Assay `CHEMBL1908666`):** Binding constant for the ROCK2 kinase domain was `Kd > 10,000 nM` (`> 10 uM`).
  * **Klaeger et al. Kinobeads Profiling (`PMID:29191878`, `CHEMBL3991601`, Assay `CHEMBL3991871`):** Apparent affinity in cell lysate was `Kd > 30,000 nM` (`> 30 uM`), explicitly annotated as `Inactive`.
* **True Potent Kinome Targets (Severe Off-Target Dominance):** Axitinib is an ultra-potent type-I/II VEGFR/PDGFR/c-Kit/Aurora TKI:
  * **VEGFR2 (`CHEMBL279`):** `IC50 = 0.25 nM` (`PMID:20869793`, `CHEMBL1287660`); `Kd = 5.9 nM` (`PMID:22037378`)
  * **PDGFR-beta (`CHEMBL1913`):** `Kd = 0.57 nM` (`PMID:22037378`)
  * **c-Kit (`CHEMBL1936`):** `Kd = 0.49–3.5 nM` (`PMID:22037378`)
  * **Aurora kinase C (`CHEMBL3935`) & Aurora B (`CHEMBL2185`):** `Kd = 1.3 nM` and `11.0 nM`, respectively (`PMID:22037378`)
  * **VEGFR1 (`CHEMBL1868`):** `Kd = 5.8 nM` (`PMID:22037378`)
* **Conclusion:** The `-10.14 kcal/mol` docking score is an **experimental false positive**.

---

## 3. Oral Bioavailability, Human PK & Dose Realism
* **Oral Absorption (`%F`) & Delivery:** Mean absolute oral bioavailability is **58%** (median `Tmax = 2.5–4.1 h`; minimal food effect with `-10%` to `+19%` AUC variation), so specialized liposomal/sublingual delivery is not needed for systemic exposure.
* **First-Pass & Hepatic Metabolism:** Primarily metabolized via **CYP3A4/5**, with minor contributions from CYP1A2, CYP2C19, and **UGT1A1** glucuronidation. Subject to major drug-drug interactions with strong CYP3A4/5 inhibitors/inducers; moderate hepatic impairment doubles exposure.
* **Unbound Plasma `Cmax` vs Target Affinity:**
  * At the standard clinical starting dose (**5 mg orally twice daily**), fed geometric mean total plasma `Cmax` is **27.8 ng/mL** (`~71.9 nM` at MW `386.5 g/mol`; therapeutic drug monitoring reviewed in `PMID:43147029`).
  * Axitinib is **`>99%` plasma protein-bound** (preferentially to albumin and alpha1-acid glycoprotein), yielding an **unbound `Cmax < 0.72 nM`** (`< 1 nM`).
  * **PK Gap:** Unbound human `Cmax` (`< 0.72 nM`) is **>13,800-fold to >41,600-fold lower** than the experimental ROCK2 `Kd` (`> 10,000 nM` to `> 30,000 nM`), while fully saturating VEGFR1/2, PDGFR-beta, c-Kit, and Aurora C. Achieving ROCK2 engagement in humans is pharmacologically impossible without lethal systemic VEGFR/Aurora toxicity.

---

## 4. Clinical Safety & Regimen Classification
* **Regimen Classification:** `REJECTED_CLINICAL_SAFETY`
* **FDA Label & Clinical Toxicity Profile:** Launched oncology TKI (Inlyta; multiple Phase II/clinical studies including `NCT05249569`, `NCT00094094`, `NCT02187302`, `PMID:43194823`, `PMID:43191766`) carrying severe, potentially fatal class and compound toxicities:
  * **Cardiovascular / Vascular:** Severe hypertension and hypertensive crisis; fatal arterial thromboembolic events (stroke, MI, TIA, retinal artery occlusion) and venous thromboembolism (PE, DVT); cardiac failure.
  * **Hemorrhagic & GI:** Severe/fatal hemorrhage (contraindicated in active GI bleeding or untreated brain metastases); GI perforation and fistula formation; impaired wound healing.
  * **Hepatotoxicity (DILI):** Severe and fatal liver injury requiring baseline and periodic ALT, AST, and bilirubin monitoring.
  * **Endocrine & Reproductive:** Hypothyroidism/hyperthyroidism; **embryo-fetal toxicity** (teratogenic in mice below human clinical exposure; strict contraception required).
  * **Cell-Cycle / Off-Target Liability:** Low-nanomolar **Aurora B/C inhibition** (`Kd = 1.3–11 nM`) adds mitotic/aneugenic cytotoxicity risk alongside potent pan-VEGFR blockade.

---

## 5. Commercial & Lab Access
* **CAS Number:** `319460-85-0` (verified in PubChem).
* **Availability:** Commercially available from chemical vendors for research and as an FDA-approved **prescription-only generic** oncology medication (Inlyta / generic axitinib). **Not available OTC** and strictly contraindicated for non-oncology aging/longevity repurposing.