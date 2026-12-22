## Tier 1 Primary Audit: Acalisib (GS-9820 / BROAD_00168) for ROCK2 (`CHEMBL2973`)

### 1. Compound Identity & Commercial Status
- **Name / Codes:** Acalisib (`GS-9820`, `CAL-120`, `BROAD_00168`, `CHEMBL4303323`, DrugBank `DB15407`)
- **CAS / PubChem:** `870281-34-8` / PubChem CID `11618268` (MW `401.4` g/mol, `XLogP 3.2`, `4` rotatable bonds)
- **Regulatory & Commercial Availability:** Discontinued investigational oncology agent (developed by Gilead Sciences; rollover study `NCT02739360` terminated). **Not FDA/EMA-approved and not available OTC**; sold strictly as a research chemical.

---

### 2. Target Hypothesis, Docking & PubMed Novelty
- **Intended Aging Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`).
- **In Silico Docking:** Consensus score `-9.873 kcal/mol` (`conf1: -9.866`, `conf2: -9.88 kcal/mol`), `max_tanimoto = 0.191`, `QED = 0.4788`, `11` contacts (`2` polar) across `ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU170_A, ILE98_A, LEU221_A, MET169_A, PHE384_A, VAL106_A`.
- **PubMed Novelty:** **0 publications** link acalisib (`GS-9820`) to `ROCK2`, aging, or cellular senescence. However, published kinome selectivity profiling explicitly contradicts `ROCK2` engagement: acalisib showed **no binding to other kinases at 10 µM** (`PMID:29434192`, citing `PMID:24133210`).

---

### 3. Pharmacology & Off-Target Liability
- **Primary Mechanism:** Highly potent, selective second-generation **PI3Kδ** inhibitor (`IC50 = 12.7 nM` in human basophil activation assay; `EC50 = 14 nM` for IgE-mediated CD63 suppression; `PMID:29434192`).
- **Isoform & Kinome Selectivity:** ~114–400-fold selective for PI3Kδ (`~13–14 nM`) over PI3Kγ (`~1,389 nM`), PI3Kβ (`~3,377 nM`), and PI3Kα (`~5,441 nM`), with no detectable off-target kinase binding up to `10 µM` (`PMID:29434192`, `PMID:24133210`).
- **Implication for Repurposing:** Any clinical exposure achieved in humans will completely saturate **PI3Kδ** (`IC50 = 12.7 nM`)—driving severe immune dysregulation—without achieving the `>10 µM` concentrations needed even to approach off-target Ser/Thr kinase binding on `ROCK2`.

---

### 4. Pharmacokinetics: Oral Bioavailability & Clinical Exposure
- **Clinical Dosing (`NCT01705847`):** Administered orally at **50, 100, 200, and 400 mg twice daily (BID)** in a Phase 1b dose-escalation and expansion trial (`N = 38` treated patients; median exposure `5.8` months; `PMID:29434192`).
- **Human PK Gaps:** Absolute human oral bioavailability (`%F`), human plasma `Cmax`, and human plasma protein binding (`fu`) were **not publicly disclosed** in `PMID:29434192` or ClinicalTrials.gov records (only preclinical murine `10 mg/kg` PO BID `Cmax ~3,114 nM` / `Ctrough 48.6 nM` is reported in secondary sources).
- **Exposure vs. Affinity Assessment:** Clinical pharmacodynamic activity (CLL lymph node responses across all cohorts 50–400 mg BID) confirms meaningful systemic oral absorption and nanomolar PI3Kδ target engagement, but human unbound `Cmax` cannot safely reach the `>10 µM` window required for putative `ROCK2` cross-reactivity.

---

### 5. Clinical Safety Profile & Regimen Fit
In the Phase 1b monotherapy trial (`NCT01705847`, `N = 38`, `PMID:29434192`), acalisib exhibited severe, class-wide PI3Kδ toxicity:
- **High Severe AE Burden:** `78.9%` (`30/38`) experienced drug-related TEAEs, and **`55.3%` (`21/38`) experienced Grade ≥3 drug-related AEs**.
- **Hepatotoxicity (DILI):** Grade ≥3 ALT and AST elevations occurred in **`10.5%`** and **`7.9%`** of patients, respectively, leading to treatment interruptions and permanent discontinuations at `400 mg` BID.
- **Immune-Mediated & GI Toxicities:** Diarrhea in `23.7%` (`10.5%` Grade ≥3), rash in `21.1%` (`10.5%` Grade ≥3), Grade 3 hemolysis, and Grade 3 hypersensitivity reactions.
- **Opportunistic & Fatal Infections / AEs:** Grade ≥3 pneumonia, viral pneumonia, bronchiolitis, and *Pneumocystis jirovecii* pneumonia; overall `9/38` (`23.7%`) patients experienced AEs leading to death, including drug-related **Grade 5 leukoencephalopathy** causing permanent discontinuation (`PMID:29434192`).
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`). Even intermittent dosing cannot rescue a discontinued, non-OTC PI3Kδ inhibitor with fatal opportunistic/neurological AEs, hepatotoxicity, and no verified `<10 µM` ROCK2 potency.

---

### 6. Audit Conclusion
**REJECTED_CLINICAL_SAFETY** — Discontinued PI3Kδ inhibitor (`IC50 = 12.7 nM`) with `55.3%` Grade ≥3 drug-related AEs, Grade ≥3 transaminitis, opportunistic infections, and a drug-related Grade 5 leukoencephalopathy in Phase 1b (`PMID:29434192`), alongside kinome data showing no kinase binding at `10 µM` (`PMID:24133210`).