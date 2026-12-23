## Tier 1 Scientific Audit: Dolutegravir Sodium (`CHEMBL1213165`) vs. ROCK2 (`CHEMBL2973` / UniProt `O75116`)

**Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` *(conditional on experimental ROCK2 potency confirmation and standard LFT/OCT2/pregnancy precautions)*

---

### 1. Executive Assessment & Novelty
- **Target & Indication Novelty:** Zero publications in PubMed (`pubmed_novelty = 0`) or sampled ClinicalTrials.gov records (`NCT03547908`, `NCT05585307`, `NCT02370979`, `NCT03754803`, `NCT04487145`) evaluate **dolutegravir sodium** (`CHEMBL1213165`, PubChem CID `46216142`, CAS `1051375-19-9`) as a direct **ROCK2** (`CHEMBL2973`, UniProt `O75116`) inhibitor or ROCK2-mediated geroprotector. Literature on dolutegravir and aging focuses solely on immune/telomere preservation via HIV-1 suppression rather than Rho/ROCK kinase modulation.
- **Structural Novelty & Drug-Likeness:** `max_tanimoto = 0.1895` against known ROCK2 actives indicates a genuinely novel scaffold, paired with high drug-likeness (`QED = 0.7913`, MW `441.4` g/mol, `3` rotatable bonds).

---

### 2. Structural Docking & Target Engagement Analysis
- **Docking Score:** Strong consensus binding score of **`-9.872 kcal/mol`** (`conf1 = -10.002 kcal/mol`, `conf2 = -9.742 kcal/mol`), with `12` total contacts and `3` polar contacts. Formally, `-9.872 kcal/mol` corresponds to a thermodynamic `Kd ~ 58 nM` at `298 K`, though empirical docking scores in ATP sites frequently overpredict true biochemical affinity.
- **Binding Pocket Mapping (`O75116`):** Docked contacts (`ILE98_A, GLY99_A, ARG100_A, GLY101_A, ALA102_A, PHE103_A, LYS121_A, LEU123_A, LEU221_A, ASP232_A`) map directly to the ROCK2 catalytic ATP cleft—specifically the glycine-rich P-loop (`GLY99–PHE103`), the catalytic β3 `LYS121`, and the `Mg2+`-coordinating DFG motif `ASP232`.
- **Key Structural Caveats:**
  1. **Metal-chelating motif vs. hinge:** Dolutegravir's β-hydroxy-keto-carbamoyl core likely mimics divalent-metal chelation at DFG `ASP232` / `LYS121` (analogous to HIV-1 integrase active-site `Mg2+` chelation), yet **no canonical kinase hinge contacts** (e.g., `Glu170`/`Met172` region) appear in the contact list.
  2. **Missing MD & Biochemical Data:** `md_verdict` is `null` (no RMSD or MM/PBSA/interaction energy validation yet).

---

### 3. ChEMBL Pharmacology & Off-Target Profile
- Pre-fetched ChEMBL (`39` nM records) contains **no ROCK2 (`CHEMBL2973`) or human kinase biochemical `IC50`/`Ki` data** for `CHEMBL1213165`.
- Verified primary pharmacology: potent **HIV-1 integrase** (`CHEMBL3471`) inhibition (`IC50 = 2.7 nM`, `pChEMBL = 8.57`) and cellular **HIV-1** (`CHEMBL378`) antiviral activity (`EC50 = 0.51–38.0 nM`, `pChEMBL = 7.42–9.29`; `EC90 = 152.0 nM`).
- Known non-kinase human off-targets from regulatory pharmacology include renal organic cation transporters **OCT2** and **MATE1** (clinically relevant drug-drug interactions: contraindicated with dofetilide; increases metformin exposure).

---

### 4. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax vs. Affinity
- **Clinical Dose & Absorption:** Standard adult oral dose is **`50 mg` once daily** (or `50 mg` BID in integrase-resistant HIV). Absolute human oral bioavailability (`%F`) has **not been established**; `Tmax` is `2–3 h`, and food increases AUC by `33–66%` and `Cmax` by `46–67%` (low- to high-fat meals). Primary clearance is hepatic **`UGT1A1` glucuronidation** with minor **`CYP3A4`** contribution (`PMID:37383518` and `PMID:26552713` also describe solubility/salt and divalent-cation permeation behavior).
- **Total vs. Unbound Plasma Cmax:**
  - FDA prescribing data at `50 mg` QD reports geometric mean steady-state total `Cmax = 3.67 mcg/mL` (`~8.3 uM` on a `441.4` g/mol sodium salt basis; `~8.8 uM` free-acid basis) and `4.15 mcg/mL` at `50 mg` BID. Pre-fetched ChEMBL `Homo sapiens` (`CHEMBL372`) records span `Cmax = 550.81–19409.6 nM` (`0.55–19.4 uM`).
  - **Protein Binding Bottleneck:** Dolutegravir is **`>= 98.9%` bound** to human plasma proteins (`fu <= 0.011`). Therefore, at `50 mg` QD, **unbound plasma `Cmax,u` is `<= ~91–96 nM`** (spanning `~6.1–213 nM` across the `CHEMBL372` range).
  - **Exposure-Affinity Margin:** Unless dolutegravir achieves genuine **sub-100 nM `IC50`/`Ki`** against ROCK2 (which is uncertain without hinge H-bonding), clinical `50 mg` QD unbound plasma concentrations will not meaningfully engage ROCK2 *in vivo*.

---

### 5. Clinical Safety, Toxicity & Commercial Availability
- **Regulatory & Cardiac Safety:** Single-agent dolutegravir (Tivicay) carries **no FDA Boxed Warning** (boxed warnings on co-formulated tablets stem from abacavir/lamivudine). Preclinical/clinical profiles show **very low hERG block / QT prolongation risk**.
- **Documented Clinical Risks:**
  - **Hypersensitivity & DILI:** Rare hypersensitivity reactions (rash, systemic symptoms, liver injury) requiring immediate discontinuation; hepatotoxicity/transaminase elevations warrant baseline and periodic LFT monitoring (higher risk in HBV/HCV co-infection).
  - **Embryo-Fetal Toxicity:** Early Tsepamo surveillance flagged a periconception **neural tube defect (NTD)** signal modulated by folate status (subsequent surveillance showed a narrower absolute risk difference; contraception/folate counseling required in childbearing potential).
  - **Drug Interactions:** `OCT2`/`MATE1` inhibition (dofetilide contraindicated; metformin monitoring). Genotoxic impurity monitoring in synthesis is tracked (`PMID:39178609`), not intrinsic drug carcinogenicity.
- **CAS & Commercial Availability:** Verified CAS **`1051375-19-9`** (dolutegravir sodium). Approved prescription-only drug (`Launched`, **not OTC**), widely available clinically and as a research chemical.

---

### 6. Audit Verdict & Required Next Steps
- **Verdict:** **`UNCERTAIN_NEEDS_DATA`** — High novelty (`Tanimoto 0.1895`, 0 PubMed ROCK2 hits), clean chronic oral safety relative to cytotoxic agents, and favorable ATP-pocket docking (`-9.872 kcal/mol` at `LYS121`/`ASP232`), **but** unvalidated by MD (`md_verdict = null`), lacking kinase hinge contacts, and constrained by very high plasma protein binding (`fu <= 0.011`, `Cmax,u <= ~96 nM`).
- **Go/No-Go Gate:** (1) Run Tier 2 MD simulation to test pose stability in `O75116`; (2) run a recombinant **ROCK2 enzymatic `IC50`/`Ki` assay** (`10 nM–30 uM`)—advance only if `IC50 <= 100–200 nM` to match human unbound exposure.