# Primary Scientific Audit: GDC-0994 (Ravoxertinib) vs. ROCK2 (`rock2_BROAD_01935`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (Unsuitable for either chronic daily or intermittent pulse geroprotection)

---

## 1. Compound & Target Identity
- **Candidate:** GDC-0994 (Ravoxertinib) | `BROAD_01935` | `CHEMBL3544964` | PubChem `CID 71727581` | DrugBank `DB15281` | PDB Ligand `6QB`
- **CAS Number:** `1453848-26-4` (verified via PubChem; InChIKey `RZUOCXOYPYGSKL-GOSISDBHSA-N`)
- **Structure / Physicochemicals:** `SMILES: Cn1nccc1Nc1nccc(-c2ccn([C@@H](CO)c3ccc(Cl)c(F)c3)c(=O)c2)n1` | MW `440.9` g/mol | XLogP `2` | Rotatable Bonds `6` | QED `0.4777`
- **Proposed Aging Target:** Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`)
- **Commercial / OTC Availability:** Investigational Phase 1 oncology small molecule (never FDA/EMA-approved); **not available OTC** and restricted to research-grade chemical supply.

---

## 2. Docking Evidence & Novelty Assessment
- **In Silico Docking:** Consensus score `-10.014 kcal/mol` (`conf1`: `-10.001 kcal/mol`, `conf2`: `-10.026 kcal/mol`), `14` total contacts (`4` polar) involving `ALA102_A, ALA119_A, ARG100_A, ASP232_A, GLU105_A, GLY101_A, GLY104_A, ILE98_A, LEU122_A, LEU123_A`.
- **MD Stability Status:** Unverified (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).
- **Structural & Literature Novelty:** Low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.1905`) and `0` prior PubMed hits linking GDC-0994 to ROCK2 or aging/longevity (`pubmed_novelty: []`). However, this apparent novelty reflects an **in silico docking artifact / target mismatch** rather than a viable therapeutic hypothesis.

---

## 3. Pharmacology, Selectivity & Target-Engagement Mismatch
- **Primary Mechanism (`CHEMBL3544964`):** GDC-0994 is a potent, reversible, ATP-competitive **ERK1/2 (MAPK3/MAPK1)** inhibitor with reported biochemical potency of `IC50 ~0.3–3.1 nM` (ERK2) and `IC50 ~1.1–6.1 nM` (ERK1), developed for *BRAF*- and *KRAS*-mutant solid tumors (`PMID:38728872`, `PMID:31848189`).
- **ROCK2 Off-Target Reality:** Broad kinome selectivity profiling demonstrates `>50–100×` to `>1000×` selectivity for ERK1/2 over unrelated kinases, with off-target kinase `IC50` values (including ROCK2) typically **`>30 µM`**.
- **Translational Consequence:** Even if docking scores `-10.014 kcal/mol`, biochemical ROCK2 inhibition (`>30 µM`) is >4 orders of magnitude weaker than primary ERK1/2 blockade (`0.3–6.1 nM`). Any systemic exposure capable of engaging ROCK2 would cause profound, continuous MAPK/ERK pathway ablation.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Clinical Dosing & Oral PK (`PMID:31848189`, `NCT01875705`):** In a first-in-human Phase 1 dose-escalation study in advanced solid tumors (n = 47; `50–800 mg` orally once daily on a 21-day on / 7-day off schedule), GDC-0994 demonstrated oral bioavailability with dose-proportional increases in `Cmax` and `AUC` and a long mean terminal half-life of **`~23 hours`**, supporting QD dosing and yielding `19%–51%` MAPK pathway inhibition in paired tumor biopsies. Exact human absolute `%F` and unbound plasma `Cmax` values were not disclosed in the published abstract.
- **Metabolic Liability (`PMID:32234735`):** In vitro and rat metabolism studies revealed biotransformation into two homodimer metabolites via **CYP3A4/5-catalyzed radical coupling** (N–H hydrogen abstraction by P450 iron-oxo species), creating potential CYP3A-mediated drug–drug interaction and reactive metabolite concerns.
- **PK/PD Margin:** Because primary ERK1/2 inhibition occurs in the single-digit nanomolar range while ROCK2 off-target `IC50` exceeds `30 µM`, clinically achievable unbound plasma `Cmax` at tolerated human doses (`<600 mg` QD) has **zero selective window** for ROCK2 over ERK1/2.

---

## 5. Clinical Safety & Geroprotection Risk Assessment
- **Monotherapy Toxicities (`PMID:31848189`, `NCT01875705`):** Frequent drug-related adverse events across oncology cohorts included **diarrhea, rash, nausea, fatigue, and vomiting**, with a **Grade 3 rash dose-limiting toxicity (DLT) at `600 mg`**.
- **Combination Toxicities (`PMID:32311798`, `NCT02457793`):** In Phase 1b combination with the MEK inhibitor cobimetinib (n = 24), overlapping cumulative MAPK pathway toxicities were **intolerable on both 28-day schedules**, including **Grade 3 DLTs of myocardial infarction and rash**, leading to discontinuation of combination development.
- **Conclusion:** As an unapproved, non-OTC cytotoxic oncology ERK1/2 inhibitor (`IC50 0.3–6.1 nM`) carrying dermatologic DLTs, GI toxicity, cardiovascular DLT risk in MAPK combination (`PMID:32311798`), CYP3A radical-coupling metabolite formation (`PMID:32234735`), and `>1000×` off-target selectivity against ROCK2 (`>30 µM`), GDC-0994 is **rejected for clinical safety** (`REJECTED_CLINICAL_SAFETY`) for aging/ROCK2 repurposing.