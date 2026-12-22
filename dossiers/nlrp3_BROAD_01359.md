## Tier 1 Primary Audit: `DCC-2618` (`nlrp3_BROAD_01359`) vs. Human NLRP3 (`CHEMBL1741208` / UniProt `Q96P20`)

### Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` geroprotective repurposing).

---

### 1. Critical Compound Identity & SMILES Mismatch Alert
Before evaluating pharmacology, this record contains a **structural identity discrepancy** between the compound label and the docked SMILES string:
- **Labeled Compound (`DCC-2618` / Ripretinib):** PubChem `CID 71584930`, CAS `1442472-39-0`, `CHEMBL4216467`, MW `510.4` g/mol, `XLogP 4.1`, rotatable bonds `5`, SMILES `CCN1C2=CC(=NC=C2C=C(C1=O)C3=CC(=C(C=C3Br)F)NC(=O)NC4=CC=CC=C4)NC`.
- **Actually Docked SMILES (`Cn1cc(-c2cc(Oc3cc(F)c(NC(=O)C4(C(=O)Nc5ccccc5)CC4)cc3F)ccn2)cn1`):** Resolves to **PubChem `CID 46208890`**, CAS `1225278-16-9`, `CHEMBL4303619` (synonyms: `c-Kit-IN-1`, `PDGFR inhibitor 1`), an unapproved preclinical cyclopropane-1,1-dicarboxamide probe (`QED 0.3597`, `max_tanimoto 0.2381`).

Consequently, the computational docking (`consensus_kcal = -9.841 kcal/mol`; `conf1 = -10.071`, `conf2 = -9.611 kcal/mol`) and MD simulation (`STABLE_BINDER`, mean RMSD `1.236 Å`, interaction energy `-38.29 kcal/mol`, `16` contacts / `4` polar contacts across `ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, PHE410_A, PHE575_A, PRO352_A, SER626_A`) were executed on `c-Kit-IN-1` (`CID 46208890`) rather than ripretinib (`CID 71584930`).

---

### 2. PubMed Novelty vs. NLRP3 (`Q96P20`)
- **Direct NLRP3 Novelty:** PubMed queries for `(ripretinib OR DCC-2618) AND NLRP3` returned **0 publications**, and literature search found no experimental evidence establishing either ripretinib or `c-Kit-IN-1` (`CAS 1225278-16-9`) as an NLRP3 inflammasome inhibitor. While computationally novel against NLRP3, this novelty is negated by severe clinical oncology toxicity and the SMILES mismatch.

---

### 3. ChEMBL Pharmacology & Off-Target Profile
- **Ripretinib (`CHEMBL4216467`):** FDA-approved "switch-control" multi-kinase inhibitor targeting `KIT` (`CHEMBL1936`) and `PDGFRA` (`CHEMBL2007`), evaluated across 5 registered GIST trials (`NCT03353753` INVICTUS Phase 3, `PMID:32511981`, `PMID:34661454`; `NCT04282980`; `NCT04530981`; `NCT03673501`; `NCT07618377`). In ChEMBL (`41` activity entries, e.g., `CHEMBL4196201` / `PMID:31085175`), ripretinib potently inhibits `KIT` (`GI50 = 4.0–205 nM`, including `4.0 nM`, `13.0 nM`, `31.0 nM`, `37.0 nM`) and off-target `VEGFR2` (`GI50 = 98.0 nM`).
- **Docked Probe `c-Kit-IN-1` (`CHEMBL4303619`):** `0` curated ChEMBL mechanisms of action and `6` screening entries showing negligible activity against SARS-CoV-2/replicase (`0.15–0.54%`) and `HDAC6` (`6.23–13.66%` inhibition). No human clinical data exist.

---

### 4. Human Pharmacokinetics, Oral `%F`, & Unbound Exposure vs. Affinity
Per the FDA prescribing information and clinical PK evaluations for Qinlock (ripretinib `150 mg` once daily):
- **Oral Bioavailability (`%F`):** Absolute human oral `%F` has not been formally determined due to formulation challenges.
- **Steady-State Total `Cmax` (150 mg QD):** `761 ng/mL` (`CV 32%`, equivalent to `~1.49 µM` at MW `510.4` g/mol) for parent ripretinib and `804 ng/mL` (`CV 46%`) for active metabolite `DP-5439`, reaching steady state in `14 days` (accumulation ratios `1.7` and `5.3`, respectively).
- **Plasma Protein Binding & Unbound `Cmax`:** Ripretinib is `>99%` protein-bound (`99.8%` to human serum albumin, `99.4%` to alpha-1-acid glycoprotein; `fu ≈ 0.002`), yielding a **free unbound `Cmax` of only `~3.0 nM`**.
- **Exposure–Affinity Gap:** Even if the docked score (`-9.841 kcal/mol`, implied `Kd ≈ 61 nM` at `298 K`) applied to ripretinib itself, unbound plasma `Cmax` (`~3.0 nM`) is ~20-fold below the predicted target affinity, whereas primary `KIT` (`GI50` down to `4.0 nM`) and `VEGFR2` (`98 nM`) inhibition drive systemic toxicity at clinical exposures.

---

### 5. Clinical Safety & Commercial/OTC Status
- **FDA Label Warnings & Precautions (Ripretinib):**
  - **New primary cutaneous malignancies** (squamous cell carcinoma, melanoma) requiring dermatologic evaluations at baseline and routinely during therapy.
  - **Cardiac dysfunction** (left ventricular ejection fraction decline requiring echocardiogram/MUGA monitoring).
  - **Hypertension**, **palmar-plantar erythrodysesthesia syndrome (PPES)**, **impaired wound healing**, **photosensitivity**, and **embryo-fetal toxicity**.
- **Adverse Events:** Serious adverse reactions occurred in **31%** of patients; adverse reactions in `≥20%` include alopecia, fatigue, nausea, abdominal pain, constipation, myalgia, diarrhea, decreased appetite, PPES, and vomiting; `≥10%` lab abnormalities include increased lipase, hypophosphatemia, and elevated bilirubin.
- **CAS Verification & Availability:**
  - `CAS 1442472-39-0` (Ripretinib / Qinlock): Prescription-only (Rx) oncology therapeutic; **not OTC**.
  - `CAS 1225278-16-9` (`c-Kit-IN-1`, docked SMILES): Preclinical research tool compound only; **not approved and not OTC**.

---

### 6. Audit Conclusion
`nlrp3_BROAD_01359` is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to (1) severe FDA-labeled oncology toxicities of ripretinib (cutaneous malignancies, LVEF cardiac dysfunction, hypertension, PPES, embryo-fetal toxicity), (2) extreme plasma protein binding (`99.8%` HSA, unbound `Cmax ~3.0 nM`) preventing safe NLRP3 target coverage without potent KIT/PDGFRA/VEGFR2 inhibition, and (3) a critical input SMILES mismatch where `c-Kit-IN-1` (`CID 46208890`, `CHEMBL4303619`) was docked under the `DCC-2618` label.