# Tier 1 Primary Audit: Belvarafenib (`CHEMBL3977543`) on sEH / EPHX2 (`CHEMBL2409`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity use)*
- **Candidate:** **Belvarafenib** (HM95573 / GDC-5573 / RG6185; `CHEMBL3977543`; PubChem `CID:89655386`; `CAS:1446113-23-0`)
- **Aging Target:** Soluble epoxide hydrolase (**sEH / EPHX2**, `CHEMBL2409`, `UniProt:P34913` / `HYES_HUMAN`)

Despite favorable in silico docking (`-11.295 kcal/mol`) and structural novelty (`max_tanimoto = 0.191`), belvarafenib is an unapproved **Phase 2 oncology type II pan-RAF dimer inhibitor** with single-digit nanomolar activity against wild-type/mutant **CRAF, BRAF, and CSF1R** (5–10 nM) and **DDR1/DDR2** (23–44 nM). Systemic MAPK/pan-RAF blockade in humans causes dose-limiting cutaneous and gastrointestinal toxicities (acneiform dermatitis/rash, Grade 3 diarrhea/colitis, CPK elevations), rendering it clinically unsafe for chronic or intermittent anti-aging repurposing against EPHX2.

---

## 2. Target Novelty & Structural Docking Assessment
- **PubMed & ChEMBL Novelty:** Zero published literature (`pubmed_novelty = 0`) and zero ChEMBL bioactivity records (`0/11` records) link belvarafenib to `EPHX2` (`CHEMBL2409` / `UniProt:P34913`).
- **Docking Pose & Binding Site:**
  - Consensus docking score: **`-11.295 kcal/mol`** (`conf1 = -11.349 kcal/mol`, `conf2 = -11.241 kcal/mol`).
  - Contacts: **12 total** (**6 polar**) involving `ASP335_A, ASP496_A, GLN384_A, LEU408_A, LEU417_A, LEU499_A, MET339_A, MET419_A, PHE381_A, TRP336_A`.
  - Notably, `ASP335_A` corresponds to the catalytic nucleophile **Asp335** of human EPHX2 (`UniProt:P34913`).
  - **MD Status:** Not performed (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).
- **Drug-Likeness & Physicochemical Profile:**
  - Formula `C23H16ClFN6OS`, MW `478.94` (`478.9` PubChem), `XLogP = 4.9` (`ALogP = 5.92`, 1 Ro5 violation), `PSA = 105.82 Å²`, `HBD = 3`, `HBA = 7`, rotatable bonds `4`, low `QED = 0.2959`.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
All 11 nanomolar ChEMBL bioactivity records for `CHEMBL3977543` demonstrate potent multi-kinase inhibition rather than sEH engagement:

| Target | ChEMBL ID | Assay | Potency (`IC50`) | `pChEMBL` |
| :--- | :--- | :--- | :--- | :--- |
| **RAF1 (CRAF)** | `CHEMBL1906` | `IC50` | **5.0 – 23.0 nM** | 7.64 – 8.30 |
| **BRAF** | `CHEMBL5145` | `IC50` | **7.0 – 116.0 nM** | 6.94 – 8.15 |
| **CSF1R** | `CHEMBL1844` | `IC50` | **10.0 nM** (×2) | 8.00 |
| **DDR1** | `CHEMBL5319` | `IC50` | **23.0 nM** | 7.64 |
| **DDR2** | `CHEMBL5122` | `IC50` | **44.0 nM** | 7.36 |
| **ARAF** | `CHEMBL1169596` | `IC50` | **152.0 nM** | 6.82 |

*Risk Implication:* Any systemic exposure high enough to test hypothetical sub-micromolar EPHX2 off-target binding would completely suppress physiological RAF/MAPK signaling and CSF1R macrophage homeostasis.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Clinical Exposure
- **Route & Clinical Dosing:** Administered **orally** in oncology trials (`NCT03284502`, `NCT04589845`, `NCT04835805`, `NCT07449754`, `NCT07688356`). Monotherapy RP2D is **450 mg BID** (`PMID:38470950`; MTD **650 mg BID**), while combination regimens with cobimetinib use **100–300 mg BID** (`NCT03284502` / `NCT04835805`).
- **Bioavailability (%F) & Unbound Cmax:** Quantitative human absolute oral `%F`, plasma protein binding (`fu`), and numerical human `Cmax` are not disclosed in open peer-reviewed abstracts (ChEMBL marks `oral: false` only because `first_approval` is `null`). However, Phase 1 PK shows dose-dependent oral systemic exposure (`Cmax` and `AUC`) sufficient to drive clinical MAPK pathway suppression in tumors and normal tissues (`PMID:42810411`, `PMID:39199684`).
- **Exposure vs. Off-Target Margin:** Clinical unbound concentrations achieve pharmacodynamic inhibition of RAF dimers (`IC50` 5–152 nM) and `CSF1R` (`IC50` 10 nM), leaving zero therapeutic window for safe EPHX2 modulation.

---

## 5. Clinical Safety, Toxicity & Commercial Availability
- **On-Target Normal-Tissue Toxicity:** Unlike BRAF-V600-selective inhibitors, pan-RAF dimer inhibition suppresses wild-type MAPK signaling in healthy tissues (`PMID:42810411`).
- **Clinical Adverse Events & DLTs:**
  - Frequent TEAEs (≥20–50%): **rash**, **dermatitis acneiform** (DLT at 800 mg BID), **diarrhea**, **constipation**, **nausea**, fatigue, and **elevated blood creatine phosphokinase (CPK)**.
  - Severe DLTs in escalation/combination studies: **Grade 3 diarrhea**, **Grade 3 colitis**, and **Grade 3 nausea**, frequently requiring dose reductions or interruptions (`PMID:42810411`, `PMID:38470950`).
  - Resistance biology: `ARAF` mutations confer acquired resistance in melanoma (`PMID:33953400`).
- **Approval & OTC Status:** `CAS:1446113-23-0` is an **investigational Phase 2 oncology agent** (`max_phase = 2.0`, `first_approval = null`). It is **not approved** by FDA/EMA, **not OTC**, and available only through oncology clinical trials/EAPs or as a chemical research reagent.

---

## 6. Final Determination
**Verdict: `REJECTED_CLINICAL_SAFETY`** — Belvarafenib (`CHEMBL3977543`) has zero experimental validation on EPHX2 (`CHEMBL2409`, `UniProt:P34913`), poor drug-likeness (`QED = 0.2959`, `ALogP = 5.92`), and potent nanomolar pan-RAF/CSF1R/DDR inhibition (5–44 nM `IC50`) causing Grade 3 GI and cutaneous toxicities at clinical oral doses (450 mg BID). Neither chronic daily nor intermittent pulse dosing is justifiable for an aging/sEH indication.