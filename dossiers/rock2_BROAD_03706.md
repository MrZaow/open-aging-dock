# Primary Scientific Audit: Regorafenib (`BROAD_03706` / `CHEMBL1946170`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict & Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**  
*(Disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging interventions due to FDA Boxed Warning hepatotoxicity/DILI, severe on-target anti-angiogenic toxicities, and experimentally confirmed lack of ROCK2 activity.)*

---

## 1. Compound & Target Identification
- **Candidate Molecule:** Regorafenib (`BROAD_03706`, BAY 73-4506, Stivarga)
- **Identifiers:** ChEMBL `CHEMBL1946170` | PubChem CID `11167602` | CAS `755037-03-7` | MW `482.8 g/mol` | XLogP `4.2` | QED `0.4074`
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, ChEMBL `CHEMBL2973`, UniProt `O75116`)
- **In Silico Docking / MD Input:** Consensus docking `-9.982 kcal/mol` (`conf1: -10.447`, `conf2: -9.518`), 16 contacts (3 polar; `LYS121_A`, `ASP232_A`, `GLU170_A`, `ARG100_A`, `ILE98_A`, `ALA102_A`, `ALA119_A`, `ALA231_A`, `GLY101_A`, `LEU221_A`), MD `STABLE_BINDER` (mean RMSD `2.917 Å`, interaction `-26.08 kcal/mol`), `max_tanimoto = 0.2174`.

---

## 2. PubMed Novelty & Experimental Target Validation (ChEMBL)
- **PubMed Novelty:** Querying PubMed returned **zero** publications (`pubmed_novelty: []`) establishing regorafenib as a validated ROCK2 inhibitor or aging modulator.
- **Experimental Target Falsification:** Contrary to the in silico docking/MD prediction, large-scale quantitative chemical proteomics (kinobeads profiling of clinical kinase drugs; Klaeger et al., `PMID:29191878`, ChEMBL document `CHEMBL3991601`) directly assayed regorafenib (`CHEMBL1946170`) against human `ROCK2` (`CHEMBL2973`) and recorded **`Kd > 30000.0 nM` (`>30 µM`)** — confirming **no meaningful biochemical affinity** for ROCK2.
- **True Primary Pharmacology (Potent Off-Targets):** Regorafenib is a nanomolar multi-kinase inhibitor (`PMID:21170960`) with verified ChEMBL potencies against:
  - `EPHX2` (`CHEMBL2409`, soluble epoxide hydrolase): `IC50 = 0.5 nM`
  - `KDR` / VEGFR2 (`CHEMBL279`): `IC50 = 4.2–5.0 nM` (cellular `GI50 = 114.0 nM`)
  - `BRAF` (`CHEMBL5145`): `IC50 = 19.0–28.0 nM`
  - `ABL1` (`CHEMBL1862`): `Kd = 753.0 nM`
  - Plus VEGFR1/3, PDGFR-β, KIT, RET, and RAF1 (`IC50 ~ 2.5 nM` in biochemical literature).

---

## 3. Human Oral Bioavailability, PK & Dose Realism
- **Clinical Dose & Regimen:** 160 mg orally once daily (days 1–21 of 28-day oncology cycles), taken after a low-fat meal (`NCT01002378`).
- **Oral Absorption (`%F`) & Metabolism:** Relative oral bioavailability vs. oral solution is **69–83%** (`60–100 mg` doses); undergoes extensive CYP3A4 oxidation and UGT1A9 glucuronidation with **enterohepatic recirculation** (`PMID:43153797`), generating active circulating metabolites M-2 and M-5. No specialized liposomal/phytosomal delivery is required for absorption, though low-fat food is required for consistent exposure.
- **Unbound Plasma `Cmax` vs. ROCK2 Affinity:**
  - Single 160 mg dose total `Cmax` ≈ `2.5 µg/mL` (`~5.18 µM`); steady-state 160 mg/day total `Cmax` ≈ `3.9 µg/mL` (`~8.08 µM`).
  - Human plasma protein binding is **~99.5%** (M-2: `99.8%`, M-5: `99.95%`).
  - Estimated **unbound steady-state plasma `Cmax` ≈ `40 nM` (`0.040 µM`)** (`~26 nM` after a single dose).
  - **PK/Target Mismatch:** Unbound clinical `Cmax` (`~40 nM`) saturates toxic angiogenic/oncogenic kinases (`KDR` `IC50 = 4.2 nM`, `BRAF` `19–28 nM`), but is **>750-fold lower** than the experimentally measured `ROCK2` `Kd > 30,000 nM`.

---

## 4. Clinical Safety & Regulatory Warnings
- **FDA Boxed Warning (Hepatotoxicity / DILI):** Severe and sometimes fatal drug-induced liver injury (hepatocellular necrosis, severe transaminase/bilirubin elevations) requires baseline and periodic LFT monitoring, dose interruption, or permanent discontinuation (`PMID:36980652`).
- **Additional Severe Class/On-Target Toxicities:** Severe palmar-plantar erythrodysesthesia (hand-foot skin reaction), Grade 3–4 hypertension, major hemorrhage, GI perforation/fistula, myocardial ischemia/infarction, and impaired wound healing.
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** — Unacceptable risk-benefit ratio for chronic daily or intermittent pulse geroprotection, compounded by verified experimental inactivity on `ROCK2`.

---

## 5. Lab & Commercial / OTC Access
- **CAS:** `755037-03-7`
- **Availability:** Prescription-only oncology therapeutic (Stivarga; Phase Launched; multiple clinical trials e.g., `NCT01002378`, `NCT00960258`, `NCT04718909`). **Not available OTC**, not a cheap generic supplement, and restricted to specialist oncology prescribing; research-grade material is available from standard chemical vendors (e.g., Cayman, MedChemExpress) strictly for preclinical work.