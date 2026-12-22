## Executive Summary & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (excludes both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)
- **Identity:** BAY-87-2243 (`CHEMBL4303384`, PubChem `CID 67377767`, `CAS 1227158-85-1`; MW `525.5 Da`, XLogP `4.7`, 7 rotatable bonds, QED `0.348`).

Although BAY-87-2243 exhibits strong *in silico* docking (`consensus_kcal = -9.989 kcal/mol`; `conf1 = -10.335 kcal/mol`, `conf2 = -9.642 kcal/mol`) and stable MD binding (`STABLE_BINDER`, `md_rmsd_mean_A = 1.555 A`, `md_interaction_kcal = -46.45 kcal/mol`, 15 contacts / 3 polar interactions including `ALA227_A`, `ALA228_A`, `ARG351_A`, `ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `ILE574_A`, `MET661_A`) to NLRP3 (`CHEMBL1741208`) with high scaffold novelty (`max_tanimoto = 0.1802`), it is **disqualified for aging/NLRP3 repurposing** due to potent (`IC50 = 10.0 nM`) systemic mitochondrial Complex I poisoning and terminated Phase 1 oncology clinical development (`NCT01297530`).

---

## 1. PubMed Novelty vs. NLRP3 (`CHEMBL1741208`)
- **Direct NLRP3 Novelty:** PubMed queries for `BAY-87-2243` / `BAY 87-2243` combined with `NLRP3` returned **0 publications** (consistent with pre-fetched `pubmed_novelty: []`). No experimental evidence establishes direct binding or inhibition of the NLRP3 NACHT domain by BAY-87-2243.
- **Indirect Pathway Overlap:** Literature references BAY-87-2243 strictly as a pharmacological tool to inhibit mitochondrial Complex I and suppress HIF-1alpha/glycolytic signaling in inflammation and tumor models (`PMID:24403227`, `PMID:41660626`, `PMID:40669249`, `PMID:37995933`). Critically, mitochondrial Complex I blockade induces mitochondrial distress and ROS surges—canonical **triggers** of NLRP3 inflammasome activation rather than safe anti-inflammatory suppression.

---

## 2. ChEMBL Pharmacology & Off-Target Liability (`CHEMBL4303384`)
- **Primary Potent Off-Target (Mitochondrial Complex I):** BAY-87-2243 is a nanomolar inhibitor of mitochondrial NADH:ubiquinone oxidoreductase (Complex I), suppressing hypoxia-induced HIF-1alpha/HIF-2alpha activation (`IC50 = 10.0 nM`, `EC50 = 3.0 nM` in `Homo sapiens` / `CHEMBL372` and `CHEMBL612545`; `PMID:24403227`, `PMID:25381339`, `PMID:36349549`).
- **Cytotoxicity & Growth Suppression:** ChEMBL bioactivity records show antiproliferative/cytotoxic activity in melanoma lines (`SK-MEL-28`, `CHEMBL614919`, `IC50 = 2400 nM`; `G-361`, `CHEMBL614036`, `IC50 = 4800 nM`) as well as growth-rate suppression in non-tumorigenic/immortalized lines (`HEK-293T`, `CHEMBL3706568`; `Fibroblast`, `CHEMBL5314315`).
- **Selectivity:** Inactive against `HDAC6` (`CHEMBL1865`, `-24.11%` to `-4.46%` inhibition) and `SARS-CoV-2` replicase targets (`CHEMBL4303835`, `CHEMBL4523582`). Its liability is overwhelmingly driven by on-mechanism OXPHOS Complex I blockade (`10 nM`).

---

## 3. Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Oral Bioavailability (`%F`) & Formulation:** Preclinically orally active in mouse xenografts (`ED50 ~ 2 mg/kg` p.o.) when dosed in specialized co-solvent vehicles (ethanol/solutol/water) due to high lipophilicity (`XLogP = 4.7`) and borderline drug-likeness (`QED = 0.348`, `MW = 525.5`).
- **Human PK (`%F`, `Cmax`, First-Pass Metabolism):** Quantitative human oral `%F` and unbound plasma `Cmax` from the Phase 1 study (`NCT01297530`) were never publicly released following early termination. Hepatic microsomal metabolism has been documented in preclinical/equine liver microsome studies (`PMID:35853151`).
- **Exposure vs. Target Affinity:** Any systemic unbound exposure sufficient to engage NLRP3 (even at low-nanomolar predicted affinity corresponding to `-9.989 kcal/mol`) will completely saturate mitochondrial Complex I (`IC50 = 10.0 nM`), eliminating any plausible therapeutic window.

---

## 4. Clinical Safety, Trial Status & Commercial Availability
- **Clinical Trial Termination:** Evaluated in a Bayer-sponsored Phase 1 dose-escalation study in advanced malignancies (`NCT01297530` / EudraCT `2010-023403-10`), which is officially **`TERMINATED`**. Systemic mitochondrial Complex I inhibitors (e.g., BAY-87-2243, IACS-010759) suffer from severe dose-limiting toxicities, ATP depletion, ROS-driven necroptosis/ferroptosis, and narrow therapeutic indices in humans.
- **Aging-Specific Safety Risk:** Chronic or even intermittent systemic Complex I blockade poses unacceptable risks of bioenergetic failure, lactic acidosis, neurotoxicity, and cardiotoxicity in aging populations.
- **CAS & Commercial/OTC Status:** `CAS 1227158-85-1` is verified. BAY-87-2243 is **not** an approved drug or OTC supplement; it is sold exclusively as a laboratory research chemical (Cayman Chemical, Sigma-Aldrich, Selleckchem, APExBIO).