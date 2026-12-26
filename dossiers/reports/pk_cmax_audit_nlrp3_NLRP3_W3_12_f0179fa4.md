<!-- task_key=pk_cmax_audit:nlrp3_NLRP3_W3_12 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `NLRP3_W3_12` (`nlrp3_NLRP3_W3_12`)

## 1. Candidate Profile & Public Registry Verification
- **Candidate:** `NLRP3_W3_12` (furo-tetrazole chromane-amide; `2-methyl-N-(2,2-dimethylchroman-6-yl)-5-(1H-tetrazol-5-yl)furan-3-carboxamide`)
- **SMILES:** `Cc1oc(-c2nn[nH]n2)cc1C(=O)Nc1ccc2c(c1)CCC(C)(C)O2`
- **Calculated Stoichiometry & MW:** C18H19N5O3 (~353.38 g/mol)
- **Discovery Stage:** AI De Novo (`consensus_kcal = -9.16`, `md_verdict = STABLE_EXPLICIT`)
- **Registry Verification:**
  - **PubChem Exact Lookup:** Not found (`CID [0]` / `HTTP 404 PUGREST.NotFound`).
  - **ChEMBL Similarity (>=70%):** 0 matching molecules.
  - **PubMed (`pubmed_novelty`, `pubmed_pk_safety`):** 0 records for `NLRP3_W3_12`.
  - **ClinicalTrials.gov:** 0 studies for `NLRP3_W3_12`.
  - **FDA/EMA Labels:** None (pre-synthesis / uncharacterized AI De Novo entity).

---

## 2. Human Dosing, Oral Bioavailability (`%F`), `Cmax`, and BBB Penetration

### A. Candidate-Specific Clinical PK Data
Because `NLRP3_W3_12` is an unvalidated AI De Novo molecule with no published preclinical or clinical studies, **all primary human PK parameters are unmeasured (`N/A`)**:
- **Human Oral/Clinical Dose:** None established.
- **Oral Bioavailability (`%F`):** Unknown (not measured in vivo).
- **Peak Plasma `Cmax` (Total & Unbound) and `t1/2`:** Unknown (not measured).
- **Plasma Protein Binding (`fu`) & BBB Penetration (`Kp,uu`):** Unknown (not measured).

### B. Structural Scaffold & Physicochemical PK Risk Assessment
PubChem 2D similarity screening (>=80% threshold) identified **Pranlukast** (PubChem CID `4887`; C27H23N5O4, MW 481.5 g/mol, XLogP 4.2, TPSA 119 A^2) as the closest approved-drug scaffold sharing a **2H/1H-tetrazol-5-yl** acidic bioisostere linked to a **chromane/chromenone-amide** core:
- **Acidic Tetrazole Liability & Protein Binding:** Like Pranlukast (which shows poor aqueous solubility, limited oral absorption >=12.5% by urinary recovery, Tmax 2–6 h, and **>99% plasma protein binding**, up to ~99.7% to serum albumin, i.e., `fu < 0.01`), `NLRP3_W3_12` combines a lipophilic 2,2-dimethylchromane ring with an ionizable 5-substituted tetrazole (`pKa` ~4–5, predominantly anionic at pH 7.4). Although its lower MW (~353.4 Da) improves passive intestinal permeability prospects relative to Pranlukast, anionic tetrazoles typically suffer from high serum albumin binding (low `fu`), potential tetrazole N-glucuronidation/renal OAT clearance, and **poor passive BBB penetration** (`Kp,uu` typically restricted for monoanionic tetrazoles).

---

## 3. Unbound Exposure vs. Target Potency & Clinical NLRP3 Benchmarks
- **Potency Gap:** `NLRP3_W3_12` only has a computational docking score (`-9.16 kcal/mol`) and MD stability flag (`STABLE_EXPLICIT`), with **no biochemical or cellular (IL-1beta / pyroptosis) IC50**.
- **Clinical NLRP3 Inhibitor Exposure Benchmarks:** Even optimized clinical NLRP3 inhibitors require substantial oral doses to sustain unbound plasma/tissue exposure above cellular IL-1beta IC50/IC90:
  - **DFV890** (PMID `38761014`): Crystalline suspension showed sub-proportional oral PK; required spray-dried dispersion (SDD) and food (2.05-fold higher `Cmax` at 100 mg) to maintain target IC90 (~1340 ng/mL) with 100 mg QD or 25 mg BID regimens.
  - **Selnoflast (RO7486967)** (PMID `37962000`): Required **450 mg QD** in Phase 1b to maintain trough plasma concentrations (~2.55–2.66 ug/mL) above ex-vivo IL-1beta IC90.
  - **ZYIL1 / Usnoflast** (PMID `40511876`): Rapid oral absorption (Tmax 1–1.5 h), `t1/2` 5.7–6.7 h, linear PK, predominantly renal elimination.
  - **NT-0796 / Ruvonoflast** (PMID `38253384`, `40792655`, `41586719`): Required an **isopropyl ester prodrug** strategy (150 mg BID, 300 mg/day) cleaved intracellularly by CES1 to overcome acidic-inhibitor CNS exclusion and achieve measurable CSF exposure and IL-1beta reduction in elderly healthy volunteers and Parkinson's disease patients.
- **ClinicalTrials.gov Age-Related & Inflammatory NLRP3 Trials (Class Context):**
  - **Parkinson's Disease / Neurodegeneration:** `NCT07157735` (dapansutrile, Recruiting), `NCT05981040` (ZYIL1 in ALS, Completed).
  - **Cardiometabolic / Clonal Hematopoiesis / Osteoarthritis:** `NCT06097663` (DFV890 in CHD/CHIP, Completed), `NCT04886258` (DFV890 in knee OA, Completed), `NCT05880355` (dapansutrile in MI, Not yet recruiting), `NCT06129409` / `NCT07055516` / `NCT07220629` (NT-0796 in CVD/obesity/T2D, Completed), `NCT05552469` (DFV890 in myeloid diseases, Active, not recruiting).
  - **Healthy Volunteer PK / Inflammatory Flares:** `NCT04731324` & `NCT04972188` (ZYIL1, Completed), `NCT05658575` (dapansutrile in gout, Recruiting).

---

## 4. Audit Conclusion & Verdict
**Verdict: `PK_LOW_EXPOSURE`**

**Rationale:** `NLRP3_W3_12` has **zero experimental or clinical PK data** (no established human dose, `%F`, total/unbound `Cmax`, or `IC50`). Furthermore, its acidic 5-tetrazolyl-chromane-amide chemotype aligns with nearest structural neighbor Pranlukast (`CID 4887`), which exhibits low solubility-limited oral absorption (`>=12.5%`), extensive albumin binding (`>99%`, `fu < 0.01`), and poor passive BBB penetration. Unlike brain-penetrant clinical NLRP3 benchmarks such as NT-0796 (which relies on an ester prodrug), unmodified `NLRP3_W3_12` is predicted to face severe unbound systemic and CNS exposure limitations unless experimentally optimized (solubility, `fu`, cellular IL-1beta IC50, and in vivo PK profiling).