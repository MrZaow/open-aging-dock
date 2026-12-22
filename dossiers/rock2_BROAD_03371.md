# Tier 1 Primary Audit: PF-477736 (`rock2_BROAD_03371`)

## Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)

---

## 1. Compound Identity & Commercial / CAS Verification
- **Compound Name:** PF-477736 (`PF-00477736`, `BROAD_03371`, `CHEMBL3545137`, PubChem `CID 135565545`)
- **CAS Numbers:** `952021-60-2` (free base) and `1071848-28-6`
- **Physicochemical Profile:** MW `419.5 Da`, XLogP `1.5`, Rotatable Bonds `4`, QED `0.5174`, `max_tanimoto = 0.2278`
- **Commercial / OTC Availability:** **Research chemical only** (available from preclinical vendors such as Sigma-Aldrich, MedChemExpress, Selleckchem, APExBIO). It is **not** an approved drug, **not** available OTC, and clinical development by Pfizer was discontinued.

---

## 2. Target Novelty (PubMed / Literature vs. ROCK2 & Aging)
- **Target Under Audit:** Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`), with predicted consensus docking score `-10.165 kcal/mol` (`conf1: -10.64 kcal/mol`, `conf2: -9.69 kcal/mol`; 14 contacts, 5 polar, including `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `GLU105_A`, `LEU122_A`, `ASP218_A`, `ASP232_A`).
- **PubMed Novelty Check:** Pre-fetched `pubmed_novelty` returned `[]`. Targeted searches across PubMed/EuropePMC confirm **no published experimental or clinical evidence** linking PF-477736 to ROCK2 inhibition, lifespan extension, or geroprotection. Literature on PF-477736 focuses on oncology DNA-damage-response (DDR) chemosensitization (`PMID:18676851`, `PMID:31362335`, `PMID:39994186`) and CHK1/p53-mediated vascular smooth muscle cell phenotypic transition (`PMID:39689385`).

---

## 3. Pharmacology & Off-Target Liability (`CHEMBL3545137`)
- **Primary Mechanism:** PF-477736 is a potent, ATP-competitive **Checkpoint Kinase 1 (CHK1)** inhibitor (`Ki = 0.49 nM`, `IC50 ~ 0.49 nM`; `PMID:18676851`) with ~100-fold selectivity over **CHK2** (`Ki = 47 nM`).
- **High-Potency Off-Targets:** Cell-free kinase profiling demonstrates single- to double-digit nanomolar inhibition of multiple essential kinases:
  - **VEGFR2:** `~8 nM`
  - **Fms (CSF1R):** `~10 nM`
  - **Yes:** `~14 nM`
  - **Aurora-A:** `~23 nM`
  - **FGFR3:** `~23 nM`
  - **Flt3:** `~25 nM`
  - **Ret:** `~39 nM`
- **Selectivity Hazard:** Note that live ChEMBL REST queries for `CHEMBL3545137` timed out / returned HTTP 500 during audit verification, so `CHEMBL2973` (ROCK2) assay records in ChEMBL could not be directly confirmed. Regardless, even if ROCK2 binding occurs at sub-micromolar concentrations consistent with `-10.165 kcal/mol` docking, systemic exposure would overwhelmingly saturate **CHK1 (`0.49 nM`)**, **VEGFR2 (`8 nM`)**, **Fms (`10 nM`)**, and **Aurora-A (`23 nM`)** long before selective ROCK2 engagement could be achieved.

---

## 4. Human Pharmacokinetics, Oral Bioavailability (%F), & Exposure vs. Affinity
- **Route & Human Oral %F:** **No human oral formulation or oral bioavailability (%F) data exist.** In its sole clinical trial (`NCT00437203`), PF-00477736 was administered strictly **intravenously (IV)** as a 3-hour or 24-hour infusion (50–340 mg/dose) on Days 1 & 8 or Days 2 & 9 of 14- or 21-day cycles.
- **Unbound Plasma `Cmax` vs. Predicted Affinity:** Although `NCT00437203` listed PK endpoints (`Cmax`, `Cmin`, `AUC`, `t1/2`), numeric PK measurements were **not populated** in the ClinicalTrials.gov results record prior to study closure, and no oral OTC/clinical `Cmax` exists. Consequently, no realistic oral dosing window can reach ROCK2-relevant unbound concentrations without inducing severe IV-equivalent CHK1/multi-kinase toxicity.

---

## 5. Clinical Safety Assessment (`NCT00437203` & Class Liabilities)
- **Trial Status:** `NCT00437203` (Phase 1, PF-00477736 IV + gemcitabine 750–1000 mg/m² in advanced solid tumors, `N = 43` enrolled across 10 cohorts; MTD = `270 mg` with 750 mg/m² gemcitabine) was **terminated** prematurely (closed to enrollment May 2010 due to sponsor business reasons).
- **Observed Serious Adverse Events (`NCT00437203`):** Across the 10 cohorts (confounded by co-administered gemcitabine), `18/43` participants experienced serious adverse events (22 SAE terms total) and `41/43` experienced non-serious AEs. Reported SAEs included **sudden death** (`1`), **coronary artery disease** (`1`), **pulmonary embolism** (`1`), **deep vein thrombosis** (`1`), **venoocclusive disease** (`1`), **pancreatitis / acute pancreatitis** (`2`), **myoclonus** (`1`), **hypersensitivity** (`1`), **blood creatinine increased** (`1`), and **pyrexia** (`7`).
- **Intrinsic Mechanism-Based Toxicity:** Potent `CHK1` inhibition (`Ki = 0.49 nM`) abrogates S-phase and G2/M DNA damage checkpoints, forcing DNA-damaged cells into premature mitotic catastrophe (`PMID:18676851`) and causing genomic instability, myelosuppression (neutropenia/thrombocytopenia), and GI toxicity in proliferating normal tissues. Combined with nanomolar `VEGFR2` (`8 nM`) and `Aurora-A` (`23 nM`) inhibition, PF-477736 carries unacceptable genotoxic, mitotic, and vascular/thrombotic risk for chronic or intermittent aging use.