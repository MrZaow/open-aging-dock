# Tier 1 Primary Audit: LERZEPARIB (`CHEMBL5314526`) vs. Monoamine Oxidase B (`CHEMBL2039` / `UniProt:P27338`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)*

---

## 1. Compound Identity, Structure & Commercial Status
- **Preferred Name / Codes:** Lerzeparib (INN; developmental code **TQB3823**; Chia Tai Tianqing Pharmaceutical Group / Sino Biopharm)
- **Verified Identifiers:** `CHEMBL5314526` | `PubChem CID:155033943` | `CAS:2459693-01-5` | `DrugBank:DB21650` | `NCI-C203224` | `CHEBI:759229` | `UNII:FA3YB8W7X9`
- **IUPAC / Scaffold:** 8-Fluoro-1,3-dihydro-2-[4-[(2R)-2-methyl-2-pyrrolidinyl]phenyl]pyrrolo[4,3,2-ef][3,2]benzoxazepin-6(5H)-one (`C20H18FN3O2` / MW `365.4` g/mol, `XLogP = 2.5`, `RotatableBondCount = 2`, `QED = 0.648`)
- **SMILES:** `C[C@]1(c2ccc(-c3[nH]c4cc(F)cc5c4c3CONC5=O)cc2)CCCN1`
- **Commercial / OTC Availability:** **None.** Lerzeparib (`CAS:2459693-01-5`) is an unapproved, investigational oncology small molecule (`max_phase = 2.0` in ChEMBL). It is neither commercially marketed nor available OTC.

---

## 2. Target Rationale & PubMed Novelty
- **Aging Target:** Human Monoamine Oxidase B (**MAO-B**, `CHEMBL2039`, `UniProt:P27338`). MAO-B catalyzes oxidative deamination of monoamine neurotransmitters (generating H2O2 and reactive oxygen species) and exhibits age-related upregulation contributing to dopaminergic neurodegeneration and Parkinson's disease pathology (e.g., `PMID:42943266`, `PMID:42586021`, `PMID:41725537`).
- **PubMed Novelty:** **0** PubMed hits (`0` records for `lerzeparib OR TQB3823 OR 2459693-01-5`). There is no published evidence linking lerzeparib to MAO-B inhibition, neuroprotection, or aging biology.
- **In Silico Docking Profile (Unvalidated):** Strong predicted binding score (`consensus = -12.431 kcal/mol`; `conf1 = -12.784 kcal/mol`, `conf2 = -12.079 kcal/mol`) with low structural similarity to known MAO-B ligands (`max_tanimoto = 0.1806`). Predicted binding involves `15` contacts (`2` polar) spanning key active-site and cofactor residues (`FAD600_A`, `CYS172_A`, `ILE199_A`, `GLN206_A`, `PHE343_A`, `LEU171_A`, `LEU164_A`, `PHE168_A`, `ILE316_A`, `PRO102_A`). Molecular dynamics (`md_verdict = null`) has not yet been performed.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **ChEMBL Bioactivity:** `0` quantitative bioactivity (`nM` `IC50`/`Ki`) records exist for `CHEMBL5314526` in ChEMBL37 (`mechanisms = []`), meaning neither MAO-B potency (`IC50`/`Ki` in `nM` or `uM`) nor MAO-A/MAO-B selectivity has been experimentally measured.
- **Primary Mechanism (Oncology Off-Target Driver):** Despite the empty ChEMBL mechanism table, ClinicalTrials.gov (`NCT05021367`, `NCT05405439`) and NCI Thesaurus (`NCI-C203224`) confirm lerzeparib (`TQB3823`) is an **antineoplastic PARP1/2 (poly [ADP-ribose] polymerase 1/2) inhibitor** engineered to block single-strand DNA break repair and induce synthetic lethality/cell death in homologous-recombination-deficient tumors (e.g., *BRCA1/2*-mutated cancers). Numerical PARP1/2 `IC50` values remain undisclosed in public databases.
- **Clinical Trial Status (`ClinicalTrials.gov`):**
  - `NCT05021367` (Phase 1, `UNKNOWN` status): `TQB3823 tablets` monotherapy in Chinese adult patients with advanced malignant solid tumors.
  - `NCT05405439` (Phase 1/2, `TERMINATED` — *"The sponsor voluntarily terminated the study"*): `TQB3823 tablets` + abiraterone acetate + prednisone acetate in metastatic castration-resistant prostate cancer (mCRPC).

---

## 4. Human Oral Bioavailability, Cmax & PK-Affinity Gap
- **Oral Formulation vs. Missing PK:** Although ChEMBL metadata lists `oral: false`, both clinical trials (`NCT05021367`, `NCT05405439`) administer `TQB3823 tablets` orally, consistent with its oral drug-like properties (`MW = 365.4`, `XLogP = 2.5`, `2` rotatable bonds).
- **Undisclosed Human PK:** Human oral bioavailability (`%F`), first-pass metabolism, clinical MTD/recommended dose, unbound plasma `Cmax`, and CNS penetration (`Kp,uu`) are **not publicly disclosed** (`0` PubMed PK papers; no posted ClinicalTrials.gov results). Consequently, whether realistic clinical unbound `Cmax` reaches the `nM`–`uM` range required for MAO-B (`CHEMBL2039`) engagement cannot be verified.

---

## 5. Clinical Safety & Regimen Classification
- **Disqualifying Safety Liability (`REJECTED_CLINICAL_SAFETY`):** As a systemic **PARP1/2 DNA-repair inhibitor**, lerzeparib carries severe class-wide oncology toxicities—including **cytotoxicity/genotoxicity**, **myelosuppression** (anemia, neutropenia, thrombocytopenia), **constitutional/GI toxicity** (fatigue, nausea), **embryo-fetal toxicity**, and the PARP-inhibitor class risk of **secondary myeloid malignancies (MDS/AML)**—all driven by its primary antineoplastic mechanism.
- **Translational Assessment:** MAO-B inhibition for healthy aging or neurodegeneration requires a clean, non-genotoxic safety profile compatible with long-term CNS exposure. Repurposing an unapproved, cytotoxic PARP1/2 inhibitor with undisclosed human PK (`%F`, `Cmax`), zero experimental MAO-B `IC50`/`Ki` data, and a voluntarily terminated Phase 1/2 trial (`NCT05405439`) is clinically untenable for either chronic daily or intermittent pulse aging regimens.