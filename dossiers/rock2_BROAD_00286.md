## Executive Summary: Altanserin (`BROAD_00286`) vs. ROCK2 (`CHEMBL2973`)

Altanserin (`CHEMBL62919`, PubChem `CID:3033677`, CAS `76330-71-7`) achieved a strong consensus docking score of **-10.038 kcal/mol** (`conf1: -10.218`, `conf2: -9.859 kcal/mol`, `16` total contacts, `2` polar) against **Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`, UniProt `O75116`)**, with low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.2125`, `QED = 0.5126`). Despite plausible ATP-pocket docking and complete literature novelty for ROCK2, clinical repurposing is currently blocked by **missing biochemical ROCK2 potency (`IC50`/`Ki`)**, **absence of human oral bioavailability (`%F`) and systemic therapeutic `Cmax` data** (altanserin is used clinically only as an i.v. microdose PET radioligand, `[18F]altanserin`), and **extreme primary pharmacology (`Ki = 0.13–0.3 nM` at 5-HT2A)** that creates a severe off-target CNS/cardiovascular selectivity barrier.

---

## 1. Target & Structural Docking Assessment
- **Target Verification:** ROCK2 (`CHEMBL2973`, UniProt `O75116`, `ROCK2_HUMAN`; kinase domain `92–354`).
- **Binding Pocket Alignment:** Docked contact residues (`ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA119_A`, `LEU123_A`, `GLU170_A`, `ASP218_A`, `LEU221_A`, `ASP232_A`) map directly onto the canonical ROCK2 ATP-binding cleft in `O75116`, spanning the glycine-rich P-loop ATP-binding region (`98–106`), hydrophobic/hinge pocket (`ALA119`, `LEU123`, `GLU170`, `LEU221`), and DFG/catalytic vicinity (`ASP218`, `ASP232`, adjacent to active-site proton acceptor `ASP214`).
- **MD Status:** Not yet performed (`md_verdict: null`); ligand stability and key hinge hydrogen-bond persistence remain unverified.

---

## 2. PubMed Novelty & Repurposing Precedent
- **ROCK2 / Aging Novelty:** PubMed queries returned **0 publications** linking altanserin to `ROCK2`, Rho-associated kinases, cellular senescence, or fibrosis (`pubmed_novelty: []`).
- **Clinical Development Status:** Listed as `Phase 2` (`CHEMBL62919` `max_phase: 2.0`), driven by diagnostic PET neuroimaging trials (`NCT05942716` Phase 2 Tourette Disorder, `NCT01296802`, `NCT03970239`, `NCT01398189`, `NCT00581282`) rather than systemic therapeutic efficacy trials.

---

## 3. ChEMBL Pharmacology & Off-Target Selectivity Risk
Altanserin is a picomolar **5-HT2A receptor antagonist/inverse agonist** (`CHEMBL62919`):
- **5-HT2A (`CHEMBL224` human / `CHEMBL322` rat):** `Ki = 0.13–0.3 nM` (human), `0.13–0.74 nM` (rat); HCl salt `CHEMBL2355519` shows `IC50 = 1.51–5.27 nM`.
- **Other Nanomolar Off-Targets:** 5-HT2C (`CHEMBL225`, `Ki = 40.0 nM`), D2 dopamine receptor (`CHEMBL217`, `Ki = 62.0 nM`), RGS4 (`CHEMBL1795091`, `Potency = 75.2 nM`), 5-HT1A (`CHEMBL214`, `Ki = 1570.0 nM`).
- **Micromolar HTS / CYP Liabilities (`CHEMBL1201862`):** EHMT2 (`CHEMBL6032`, `2.51–8.91 uM`), CYP2D6 (`CHEMBL289`, `AC50 = 10.0 uM`), CYP3A4 (`CHEMBL340`, `AC50 = 12.6 uM`), CYP1A2 (`CHEMBL3356`, `AC50 = 15.8 uM`), ROR-gamma (`CHEMBL1293231`, `7.94–14.13 uM`), CYP2C9 (`CHEMBL3397`, `AC50 = 25.1 uM`).
- **ROCK2 Gap:** Zero measured ROCK2 (`CHEMBL2973`) `IC50`/`Ki` records exist in ChEMBL. Any micromolar—or even double-digit nanomolar—ROCK2 activity would occur at **100× to >10,000× above** the 5-HT2A `Ki` (`0.13 nM`), guaranteeing complete central 5-HT2A blockade plus 5-HT2C/D2 engagement.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Window
- **Physicochemical Profile:** MW `411.50` Da, XLogP `3.2` (PubChem) / ALogP `3.79` (ChEMBL), PSA `58.10` Å², HBA `5`, HBD `1`, 5 rotatable bonds, 0 Lipinski violations; brain-penetrant (`K(p,uu,brain)` studied in minipig, `PMID:37543065`).
- **Oral `%F` and Therapeutic `Cmax`:** **Not established / unreported in humans.** Clinically, altanserin is administered solely intravenously at microgram/nanogram tracer masses (~250 MBq `[18F]altanserin` PET studies, e.g., `PMID:42677352`, `PMID:39826488`, `PMID:32697408`, `PMID:31752848`). Following i.v. tracer dosing, hepatic metabolism reduces intact plasma parent fraction to ~50–60% within 50–90 min and generates brain-penetrant radiometabolites.
- **Exposure vs. Affinity:** Unbound plasma `Cmax` at safe oral therapeutic doses is unknown, preventing quantitative therapeutic-index calculation against predicted ROCK2 affinity.

---

## 5. Safety Profile, Regimen Fit & Commercial Status
- **Safety Assessment:** No FDA black-box warning, human DILI, or carcinogenicity signal is established—primarily because altanserin has not undergone chronic therapeutic oral dosing in humans. As a lipophilic basic-amine quinazolinedione/piperidine 5-HT2A antagonist (structurally related to ketanserin), class risks include **QTc/hERG channel liability**, orthostatic hypotension, sedation, and **D2/5-HT2C CNS neuropsychiatric/extrapyramidal toxicity** if dosed to high systemic levels. Dedicated hERG `IC50` and cytotoxicity assays are missing.
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** *(strictly provisional; unsuitable for **`CHRONIC_DAILY_CANDIDATE`** due to `0.13 nM` 5-HT2A / `40 nM` 5-HT2C / `62 nM` D2 saturation and uncharacterized chronic oral/cardiac safety, and at high risk of moving to **`REJECTED_CLINICAL_SAFETY`** unless sub-nanomolar ROCK2 selectivity and clean hERG margins are demonstrated)*.
- **CAS & Commercial Availability:** CAS **`76330-71-7`** (verified). Available only as a **research chemical / PET radioligand precursor** (freebase, HCl `CHEMBL2355519`, tartrate `CHEMBL2448611`); **not** an approved oral drug or OTC supplement.

---

## 6. Recommended Tier 2 Verification Gates
1. Measure biochemical human ROCK2 (`CHEMBL2973`) `IC50`/`Ki` alongside ROCK1 selectivity.
2. Run 100 ns MD simulation on the ROCK2 ATP-pocket pose (`O75116`).
3. Profile hERG `IC50`, hepatocyte stability, and Caco-2/oral `%F` before any in vivo aging/fibrosis testing.