## Tier 1 Primary Audit: Mocetinostat (`BROAD_02861`) for ROCK2 (`CHEMBL2973`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` longevity repurposing)

---

### 1. Target, Structure & In Silico Binding Summary
- **Target:** Rho-associated protein kinase 2 (ROCK2) — `CHEMBL2973` / `UniProt:O75116`
- **Candidate:** Mocetinostat (MGCD0103; `BROAD_02861`; `CHEMBL272980`; PubChem `CID:9865515`; CAS `726169-73-9`)
- **Physicochemical Properties:** MW `396.4 g/mol`, XLogP `2.8`, Rotatable Bonds `6`, QED `0.4257`
- **Docking & MD:** Consensus docking score `-10.432 kcal/mol` (`conf1: -10.483`, `conf2: -10.381 kcal/mol`), `16` total contacts (`2` polar) involving `ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LEU123_A`, `GLU170_A`, `ASP218_A`, `LEU221_A`, and `ASP232_A`. MD classified as `STABLE_BINDER` (`md_rmsd_mean_A = 2.453 Å`, `md_interaction_kcal = -42.52 kcal/mol`). Max Tanimoto similarity to known ROCK2 ligands is `0.2872`.

---

### 2. PubMed Novelty & ChEMBL Pharmacology / Off-Target Analysis
- **PubMed Novelty:** `0` PubMed hits link mocetinostat to direct ROCK2 inhibition. Pre-fetched PubMed literature evaluates mocetinostat exclusively as an epigenetic oncology/cardiac HDAC modulator (e.g., `PMID:36890020`, `PMID:37907154`, `PMID:41356304`, `PMID:42204129`).
- **Primary ChEMBL Pharmacology (`CHEMBL272980`):** Mocetinostat is a potent, isotype-selective **Class I/IV histone deacetylase (HDAC) inhibitor** with nanomolar potency on its primary targets and tumor lines:
  - **HDAC1 (`CHEMBL325`):** `IC50 = 820.0 nM` (`CHEMBL1142268`; ~`150 nM` / `0.15 µM` in biochemical literature)
  - **HDAC2 (`CHEMBL1937`):** `IC50 = 290.0 nM` (`CHEMBL1155041`)
  - **HDAC3 (`CHEMBL1829`):** `IC50 = 620.0 nM` (`CHEMBL1142268`)
  - **HDAC11 (`CHEMBL3310`):** `IC50 = 590.0 nM` (`CHEMBL1155041`)
  - **Selectivity:** Inactive against Class IIa/IIb HDAC4/5/6/7 and HDAC8 (`IC50 > 10,000–30,000 nM`).
  - **Cytotoxicity:** Potent antiproliferative activity in cancer cells — HCT-116 `IC50 = 290.0 nM` (`EC50 = 450.0 nM`), DU-145 `IC50 = 670.0 nM`, A549 `IC50 = 900.0 nM`, T-24 `EC50 = 1380.0 nM` (`CHEMBL1155041`).
- **Off-Target Liability:** Even if in silico ROCK2 binding (`-10.432 kcal/mol`) translated to weak-to-moderate biochemical engagement, systemic exposure would be dominated by potent Class I HDAC inhibition and broad transcriptional/cytotoxic perturbation.

---

### 3. Human Oral Bioavailability, PK & Dose Realism
- **Clinical Oral Dosing:** Orally bioavailable in humans, typically dosed in Phase I/II oncology trials at **90 mg fixed oral dose** (range ~70–110 mg) **three times weekly (TIW)**, 2 weeks on / 1 week off. Dissolution variability was addressed clinically by co-administration with acidic/carbonated beverages.
- **Human PK:** Rapid absorption (`Tmax` ~0.5–1.5 h), terminal half-life `t1/2` ~7.7–11.3 h, roughly dose-proportional `Cmax` and `AUC0-24`.
- **Cmax vs. Target/Off-Target Potency:** Reported mean human plasma `Cmax` is ~`119 ± 73 ng/mL` (~`300 nM` total plasma concentration at MW `396.4`). Unbound `Cmax` is strictly lower than `300 nM`. At oncology doses achieving PBMC histone hyperacetylation, systemic exposure directly overlaps the `150–820 nM` Class I/IV HDAC inhibition window, leaving zero therapeutic window for safe ROCK2-selective geroprotective dosing.

---

### 4. Clinical Safety & Trial History
- **Pericardial Toxicity & 2008 Clinical Hold:** Phase 2 trials (including `NCT00358982` in relapsed/refractory Hodgkin lymphoma [`TERMINATED`] and `NCT00666497` in AML/MDS [`TERMINATED`]) revealed unexpected **pericardial effusions and pericarditis** (Grade ≥3 pericardial effusion reported in ~6% of Hodgkin lymphoma patients), prompting a temporary **FDA clinical hold in 2008**. Although lifted in 2009 after protocol revisions excluding pre-existing cardiac abnormalities (no significant QTc prolongation was observed), pericardial toxicity remains a severe safety liability.
- **Systemic & Hematological Toxicities:** Frequent Grade 3/4 **fatigue, nausea, diarrhea, anorexia, and vomiting**, plus dose-limiting **myelosuppression (thrombocytopenia, neutropenia, anemia)**.
- **Development Status:** Remains an investigational salvage-oncology agent (`NCT02429375`, `NCT03220477`, `NCT04299113`; `PMID:36890020`).

---

### 5. Lab & Commercial Access
- **CAS Number:** `726169-73-9` (verified).
- **Availability:** Sold exclusively as a preclinical research reagent (e.g., Sigma-Aldrich, MedChemExpress); **not FDA-approved, not OTC, and not an accessible generic**.