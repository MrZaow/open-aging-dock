## Tier 1 Primary Audit: Amuvatinib (`BROAD_00360`) vs. ROCK2 (`CHEMBL2973`)

### 1. Executive Verdict & Regimen Fit Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens).
- **Summary:** Despite a favorable in-silico docking consensus (`-11.198 kcal/mol`), **amuvatinib (`CHEMBL2103851`) is experimentally inactive against ROCK2 (`Kd > 30,000 nM` / `>30 uM`)** in clinical kinome profiling (`PMID:29191878`), and functions clinically as an unapproved Phase 2 cytotoxic multi-kinase/RAD51 DNA-repair inhibitor causing myelosuppression and residual DNA double-strand breaks in normal human tissue (`PMID:24849582`).

---

### 2. Target Validation & Literature Novelty (`ROCK2` / `O75116`)
- **In-Silico Profile:** Consensus docking score `-11.198 kcal/mol` (`conf1 = -11.119`, `conf2 = -11.278`), `14` contacts (`1` polar; key residues `ALA102_A, ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU170_A, GLY101_A, GLY104_A, ILE98_A, LEU123_A`), low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.1889`), and moderate drug-likeness (`QED = 0.4762`).
- **Experimental Kinome Profiling Disproves Target Engagement:** In the target landscape of clinical kinase drugs (`PMID:29191878`, ChEMBL `CHEMBL3991601`), amuvatinib (`CHEMBL2103851`) showed **no measurable binding (`Kd > 30,000 nM`)** to **ROCK2 (`CHEMBL2973`, UniProt `O75116`)**, **ROCK1 (`CHEMBL3231`)**, or **CRIK (`CHEMBL5579`)**.
- **PubMed / EuropePMC Novelty:** `0` publications link amuvatinib (`MP-470`) to ROCK2 or geroprotective/senotherapeutic modulation.

---

### 3. Known ChEMBL Pharmacology & Off-Target Burden
Amuvatinib (`CHEMBL2103851`) is a multi-targeted receptor tyrosine kinase (RTK) inhibitor and homologous recombination suppressor:
- **Primary RTK Off-Targets (ChEMBL & Literature):**
  - **AXL / UFO (`CHEMBL4895`):** `IC50 < 1,000 nM`
  - **c-KIT (`CHEMBL1936`):** `IC50 = 1,600 nM` (ChEMBL); mutant c-KIT `IC50 ~10 nM`
  - **PDGFRalpha (`CHEMBL2007`):** `IC50 = 2,100–3,000 nM` (ChEMBL); `~40 nM` biochemical
  - **FLT3 (`CHEMBL1974`):** `IC50 ~81 nM` (plus c-MET and c-RET inhibition)
- **DNA Damage Repair Disruption:** Suppresses **RAD51** expression and homologous recombination (`PMID:21903282`), sensitizing cells to DNA-damaging agents and inducing S/G2/M arrest and apoptosis (`PMID:24950457`).

---

### 4. Human Oral Bioavailability, PK & Exposure vs. ROCK2 Affinity
- **Physicochemical & Oral Absorption:** `MW = 447.5`, `XLogP = 3.5`, `3` rotatable bonds (`PubChem CID 11282283`), with very poor aqueous solubility (`1.22–4.94 ug/mL` in ChEMBL). In Phase 1 first-in-human dry-powder capsule (DPC) dosing (`100–1,500 mg/day`, `NCT00894894`, `PMID:23178951`), systemic exposure was low and variable.
- **Formulation & Food Effect:** In healthy volunteers (`n = 58`, `PMID:22349808`), a high-fat meal increased DPC `Cmax` by `183%` and `AUC(0-inf)` by `118%`; switching to a lipid-suspension capsule (LSC) raised AUC by ~`2/3`-fold, establishing a clinical schedule of **`300 mg` orally every 8 hours (`900 mg/day`)** (`PMID:22349808`, `PMID:29113403`).
- **Exposure Margin Failure:** Preclinical PK shows rat `Cmax = 1,586.52 nM` (`CHEMBL376`) and non-human primate single `300 mg` oral `AUC = 1,690 ± 821 nM·h` (`t1/2 ~11 h`, `PMID:20563581`). Realistic unbound human plasma `Cmax` is orders of magnitude below the experimental ROCK2 `Kd > 30,000 nM` (`>30 uM`), while fully engaging nanomolar RTK off-targets and RAD51 suppression.

---

### 5. Clinical Safety, Development Status & Commercial/OTC Availability
- **On-Target Genotoxic / Myelosuppressive Liabilities:** In Phase 1B (`NCT00881166`, `n = 97`, `100–800 mg/day` + chemotherapy, `PMID:24849582`), dose-limiting toxicities were **febrile neutropenia** and **diarrhea**, accompanied by neutropenia, leukopenia, thrombocytopenia, anemia, fatigue, nausea, and anorexia. Critically, patient **skin punch biopsies demonstrated decreased RAD51 and increased residual DNA double-strand breaks (53BP1 foci)** (`PMID:24849582`), confirming systemic DNA-repair impairment in normal tissue—unacceptable for chronic or intermittent aging use.
- **Trial Outcomes & Regulatory Status:** Phase 2 ESCAPE (`NCT01357395`, `PMID:29113403`) at `300 mg` TID with platinum-etoposide in SCLC failed its primary endpoint (`8.7%` centrally confirmed PRs in 23 patients), and `NCT00504205` was terminated.
- **CAS & Commercial Availability:** **CAS `850879-09-3`** is verified. Amuvatinib is an unapproved, stalled investigational oncology drug—**not FDA-approved and not available OTC**, sold solely as a laboratory research chemical.