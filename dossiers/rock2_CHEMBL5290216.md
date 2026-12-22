## Primary Audit: MBQ-167 (`CHEMBL5290216`) vs. ROCK2 (`CHEMBL2973` / `UniProt:O75116`)

### 1. Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional — contingent on experimental ROCK2 target validation and Phase 1 safety completion; unsuitable for `CHRONIC_DAILY_CANDIDATE`)*
- **Structural & Literature Novelty:** MBQ-167 (`CHEMBL5290216`, `CID:129896932`, `CAS:2097938-73-1`) is a 9-ethyl-3-(1H-1,2,3-triazol-1-yl)-9H-carbazole small molecule (`MW = 338.4`, `XLogP = 4.7`, `QED = 0.4607`, `max_tanimoto = 0.2` vs. known ROCK2 inhibitors). PubMed novelty against human **ROCK2** (`CHEMBL2973`, `UniProt:O75116`) and aging/longevity is **zero** (`0` hits in pre-fetched `pubmed_novelty`). While docking predicts strong binding (`consensus = -9.869 kcal/mol`; `conf1 = -10.115 kcal/mol`, `conf2 = -9.623 kcal/mol`; `14` contacts), **only `1` polar contact** is formed (`ALA231_A, ARG100_A, ASP232_A, GLU105_A, GLY101_A, GLY104_A, ILE98_A, LEU122_A, LEU123_A, LEU221_A`), suggesting lipophilic pocket packing rather than canonical ATP-hinge kinase engagement, and MD verification (`md_verdict`) is `null`.

---

### 2. Known Pharmacology & Target Specificity
- **Validated Primary Targets:** MBQ-167 is a first-in-class **dual Rho GTPase (Rac/Cdc42) inhibitor** that interferes with guanine nucleotide binding, inhibiting **Rac (Rac1/2/3)** with `IC50 = 103 nM` and **Cdc42** with `IC50 = 78 nM` in metastatic breast cancer cells (`PMID:28450422`, `PMID:34607932`, `PMID:36861094`). Downstream, it suppresses PAK and STAT3 signaling.
- **ROCK2 Cross-Reactivity Assessment:** ChEMBL API returned HTTP 500 during lookup, so no external ChEMBL kinase panel is available. However, published profiling explicitly shows MBQ-167 **does not affect Rho, MAPK, or Akt activities** (`PMID:28450422`) and phosphokinome arrays in MDA-MB-231 cells at `200 nM` showed **no significant perturbation of kinases independent of the Rac/Cdc42/PAK pathway** (`PMID:34607932`). Direct ROCK2 biochemical `IC50`/`Ki` is **unmeasured** and remains a critical experimental gap (especially given ROCK2's close crosstalk with RhoA rather than Rac/Cdc42).
- **Aging Relevance Caveat:** Although Cdc42 hyperactivation is implicated in stem-cell aging and Rac/Cdc42 drive fibrotic/mechanosensory remodeling, MBQ-167 itself has only been studied in oncology (TNBC, HER2+ breast cancer, PDAC; `PMID:34607932`, `PMID:42520352`), not in senescent or longevity models.

---

### 3. Pharmacokinetics, Oral Bioavailability (%F) & Exposure vs. Affinity
- **Oral Bioavailability & Preclinical PK:** Relative oral bioavailability in mice is **`%F = 35%`**, with oral `t1/2 = 2.6 h` (`PMID:31720502`) and `4.6 h` at `100 mg/kg` PO (`PMID:34607932`). Hepatic metabolism is the major clearance pathway (`PMID:33076517`), generating an active circulating metabolite **M6** in dog and human plasma that inhibits Rac1 (but not Cdc42) and parallels parent PK (`PMID:41784152`).
- **Human Clinical PK (`NCT06075810`):** In the ongoing Phase 1 dose-escalation study (10–400 mg oral BID continuously in 21-day cycles for advanced breast cancer), MBQ-167 shows `Tmax = 1–4 h`, `t1/2 ≈ 3–4.5 h`, `Vdss > 30 L`, and accumulation ratio `Rac < 2.0`. Reported total plasma `Cmax` ranges:
  - `20 mg BID`: `139–573 ng/mL` (`0.41–1.69 µM`)
  - `40 mg BID`: `520–843 ng/mL` (`1.54–2.49 µM`)
  - `80 mg BID`: `578–688 ng/mL` (`1.71–2.03 µM`, plateauing dose-exposure)
- **Unbound Plasma `Cmax` vs. Predicted Affinity:** Human plasma protein binding (`fu`) is **not reported** in available clinical/PBPK disclosures (`PMID:33076517`, `PMID:41784152`). Given high lipophilicity (`XLogP = 4.7`), substantial protein binding is anticipated (e.g., if `fu ≈ 0.01–0.05`, unbound `Cmax,u` at `40–80 mg BID` would be `~15–125 nM`), which spans its primary Rac/Cdc42 cellular `IC50` (`78–103 nM`). However, without measured human `fu` and an experimental ROCK2 `Ki`/`IC50`, ROCK2 target coverage in humans cannot be established.

---

### 4. Clinical Safety, Toxicology & Commercial Status
- **Safety Signals & Gaps:**
  - **Positives:** Non-cancerous MCF-10A cells were spared in vitro, oral dosing at `100 mg/kg` in immunocompetent BALB/c mice showed no overt systemic/organ toxicity (`PMID:34607932`), and early human cohorts (`20–80 mg BID` in `NCT06075810`) showed no systemic overexposure.
  - **Liabilities / Missing Data:** MBQ-167 induces **G2/M cell-cycle arrest, anoikis, and apoptosis** in transformed cells (`PMID:34607932`) and suppresses **macrophage/myeloid immune cell migration and function** (`PMID:37397366`, `PMID:42520352`), alongside Rac1's roles in mitochondrial dynamics (`PMID:38387701`). Phase 1 MTD/DLT determination in `NCT06075810` (`RECRUITING`) is incomplete, and dedicated **hERG, DILI, carcinogenicity, and chronic endocrine/reproductive toxicology** datasets are not publicly available. Consequently, `CHRONIC_DAILY_CANDIDATE` is contraindicated; only **`INTERMITTENT_PULSE_ONLY`** would be plausible if safety and ROCK2 potency are verified.
- **CAS & Commercial/OTC Availability:** `CAS:2097938-73-1` is verified. MBQ-167 is **not FDA-approved or OTC**; it is supplied strictly as a **Research Use Only (RUO)** reagent (≥98% purity) by Cayman Chemical, MedChemExpress, Selleck Chemicals, Axon Medchem, and Focus Biomolecules, with human access limited to `NCT06075810`.

---

### 5. Recommended Next Validation Steps
1. **Biochemical Kinase Assay:** Test MBQ-167 (`0.01–10 µM`) against recombinant human ROCK2 (`UniProt:O75116`) and ROCK1 to obtain true `IC50`/`Ki` (and check M6 metabolite activity).
2. **MD Simulation & Unbound PK:** Run explicit-solvent MD (`md_verdict`) on the `CHEMBL5290216`–ROCK2 pose and measure human plasma `fu` + hERG/HepG2 DILI margins prior to any senomorphic/anti-fibrotic aging assay.