## Tier 1 Primary Audit: Rolapitant (`BROAD_03802`) vs. ROCK2 (`CHEMBL2973`)

### 1. Compound & Target Identity
- **Candidate:** Rolapitant (`CHEMBL3707331`; PubChem CID `10311306`; CAS `552292-08-7`; MW `500.5` g/mol; XLogP `4.4`; QED `0.516`).
- **Target:** Rho-associated protein kinase 2 / ROCK2 (`CHEMBL2973`; UniProt `O75116`).
- **Commercial / Regulatory Status:** FDA-approved **prescription-only (Rx)** oral antiemetic (Varubi, 90 mg tablets; standard single dose 180 mg; ChEMBL `max_phase = 4.0`, `black_box_warning = 0`; Task JSON lists `Phase 3` from BroadHub metadata). **Not OTC.** Note that the intravenous (IV) emulsion formulation was **withdrawn/discontinued** post-marketing due to severe anaphylaxis/hypersensitivity reactions.

---

### 2. Computational Binding & Literature Novelty
- **Docking & MD Summary:** Consensus docking score `-10.599 kcal/mol` (`conf1`: `-10.638 kcal/mol`, `conf2`: `-10.561 kcal/mol`), low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.1932`), `15` contacts (`5` polar) spanning ATP-pocket/hinge/DFG-region residues (`ALA119_A, ALA231_A, ARG100_A, ASP218_A, ASP232_A, GLU170_A, GLY101_A, GLY104_A, GLY99_A, ILE98_A`). MD simulation classified as `STABLE_BINDER` (`mean RMSD = 2.022 Å`, `MD interaction = -25.57 kcal/mol`).
- **PubMed Novelty:** Pre-fetched PubMed novelty search (`0` hits) and targeted literature queries confirm **zero published studies** linking rolapitant to `ROCK2` (`O75116`), Rho-associated kinases, aging, or cellular senescence. Existing PubMed records cover its primary CINV/PONV antiemetic use (`PMID:39836800`, `PMID:31643534`, `PMID:40814434`; trials `NCT01500226`, `NCT00539721`, `NCT00506545`) and unrelated repurposing screens against *Candida auris* (`PMID:39387581`) and lung cancer deubiquitinase OTUD3 (`PMID:38539203`). **The ROCK2 hypothesis is structurally and literature-novel.**

---

### 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Target (`CHEMBL249`, Substance-P / NK1 Receptor / TACR1):** Potent, selective antagonist with `Ki = 0.66 nM` (ChEMBL document `CHEMBL3880425`).
- **ROCK2 Experimental Data:** Across `100` ChEMBL bioactivity records for `CHEMBL3707331`, there are **0 experimental assays** against `CHEMBL2973` (ROCK2) or human protein kinases. Direct biochemical ROCK2 `IC50`/`Ki` remains unverified.
- **Known Off-Targets & ADME Liabilities:**
  - Moderate, long-lasting inhibitor of **CYP2D6** (inhibition persists for `7 to 28+ days` after a single dose), plus inhibition of **BCRP** and **P-gp** transporters.
  - Weak micromolar activity/cytotoxicity in ChEMBL antiviral screens: SARS-CoV-2 `IC50 = 19.63 uM` (`19,630 nM`, `CHEMBL4303835`) and Vero C1008 cytotoxicity `CC50 = 33.0 uM` (`33,000 nM`, `CHEMBL4303840`, selectivity index `1.68`).
  - Pre-clinical screening reports also flag weak secondary cardiac ion channel interactions (e.g., `Nav1.5`) at high concentrations.

---

### 4. Human Oral Pharmacokinetics vs. Target Affinity
- **Oral Bioavailability (`%F`):** `~91%` (FDA Varubi label; high-fat meals do not significantly alter exposure).
- **Clinical Exposure (`180 mg` single oral dose):** Mean total plasma `Cmax = 968 ng/mL` (`%CV 28%`, `Tmax ≈ 4 h`), equivalent to `1.934 uM` (`1,934 nM`, MW `500.5` g/mol).
- **Plasma Protein Binding & Unbound `Cmax,u`:** `99.8%` protein-bound ($f_u = 0.002$), yielding an **unbound plasma `Cmax,u ≈ 3.87 nM` (`~3.9 nM`)**.
- **Terminal Half-Life (`t1/2`):** Exceptionally slow elimination with `t1/2 ≈ 7 days` (`169–183 hours`).
- **Exposure-to-Affinity Assessment:** While `Cmax,u ≈ 3.9 nM` fully engages its primary NK1 target (`Ki = 0.66 nM`), there is no experimental ROCK2 `IC50`/`Ki` to confirm whether rolapitant binds `O75116` in the low-nanomolar (`< 10 nM`) regime required for in vivo target engagement without severe dose escalation. Any micromolar ROCK2 affinity (`>= 1 uM`) would be >250-fold above clinical `Cmax,u` and pharmacologically unreachable.

---

### 5. Clinical Safety & Regimen Classification
- **Contraindications & Black-Box Status:** Oral rolapitant carries **no FDA black-box warning** (`black_box_warning = 0`), but is **strictly contraindicated** with narrow-therapeutic-index CYP2D6 substrates **thioridazine** and **pimozide** due to severe QT prolongation / Torsades de Pointes risk caused by prolonged (`7–28+ day`) CYP2D6 inhibition.
- **Additional Safety Signals:** IV formulation withdrawn due to anaphylaxis; developmental/skeletal abnormalities reported in animal/embryo literature (`PMID:36127969`); narrow in vitro cytotoxicity window at high micromolar concentrations (`CC50 = 33 uM`, `CHEMBL4303840`).
- **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`**
  - **Why not `CHRONIC_DAILY_CANDIDATE`:** A `~7-day` (`169–183 h`) half-life combined with multi-week (`7–28+ day`) CYP2D6, BCRP, and P-gp inhibition precludes safe chronic daily dosing, risking massive systemic accumulation and severe drug-drug interactions (consistent with its FDA labeling restricting dosing intervals to >= 2 weeks).
  - **Why `UNCERTAIN_NEEDS_DATA`:** Computationally stable (`STABLE_BINDER`) and novel against `ROCK2` (`CHEMBL2973`), with high oral `%F` (`91%`), but lacks any biochemical ROCK2 `IC50`/`Ki` proof and has very low unbound plasma exposure (`Cmax,u ≈ 3.9 nM`) relative to potential off-target kinase thresholds. Biochemical ROCK2 kinase assay (`O75116`) is required before advancing.