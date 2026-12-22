## Tier 1 Primary Audit: KW-2449 (`BROAD_02414`) vs. Monoamine Oxidase B (MAO-B, `CHEMBL2039`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)*

---

### 1. Compound Identity, CAS & Commercial Status
- **Name / IDs:** KW-2449 | `CHEMBL1908397` | PubChem `CID 11427553` | `BROAD_02414`
- **Verified CAS:** `1000669-72-6` *(PubChem also lists `841258-76-2` and `841259-17-4`)*
- **Structure / Physchem:** SMILES `O=C(c1ccc(/C=C/c2[nH]nc3ccccc23)cc1)N1CCNCC1`, MW `332.4 g/mol`, XLogP `2.7`, rotatable bonds `3`, `QED = 0.7752`
- **Commercial / Regulatory Availability:** Discontinued investigational oncology agent (Phase 1 terminated). **Not** FDA/EMA-approved and **not** available OTC; sold strictly as a preclinical research reagent (MedChemExpress, Selleckchem, Cayman Chemical, MedKoo).

---

### 2. Target Novelty & In Silico vs. Experimental MAO-B Interaction
- **In Silico Docking (`CHEMBL2039`):** Consensus `-12.005 kcal/mol` (`conf1: -11.995`, `conf2: -12.014 kcal/mol`), `max_tanimoto = 0.2542`, `13` contacts (`2` polar) across MAO-B active-site residues (`CYS172_A, GLN206_A, ILE198_A, ILE199_A, ILE316_A, LEU164_A, LEU171_A, PHE168_A, PRO102_A, PRO104_A`).
- **Experimental Reality (No Novelty & Adverse Bioactivation):** Literature directly refutes using KW-2449 as a benign MAO-B inhibitor:
  - `PMID:28751116` (Hosogi et al., *Drug Metab Pharmacokinet*, 2017) demonstrated that human **MAO-B oxidizes KW-2449 as a metabolic substrate** at its piperazine ring to a reactive **iminium ion intermediate**, which aldehyde oxidase (AO) converts to the oxo-piperazine metabolite M1.
  - `PMID:29451686` (*Biopharm Drug Dispos*, 2018) explicitly reported that **neither KW-2449 nor M1 strongly inhibited MAO-B** (or AO directly). Instead, MAO-B catalysis generates the reactive iminium metabolite that causes **time-dependent irreversible inhibition of AO** and **covalent binding to endogenous proteins**, flagging idiosyncratic toxicity risk.
  - Thus, strong docking to `CHEMBL2039` reflects known **metabolic substrate recognition and bioactivation**, not safe pharmacologic MAO-B inhibition.

---

### 3. Pharmacology & Cytotoxic Off-Target Burden
KW-2449 (`CHEMBL1908397`) is a potent, cytotoxic **multikinase oncology inhibitor**:
- **FLT3** (WT, ITD, D835Y): `IC50` ~ `1.6–6.6 nM`
- **ABL / BCR-ABL** (including T315I): `IC50` ~ `3.2–14 nM`
- **Aurora Kinases** (Aurora A/B): `IC50` ~ `48 nM` (plus FGFR1)
- Induces G1 cell-cycle arrest and apoptosis in leukemia cells (e.g., Molm14, MV4-11, MOLM-13; `PMID:19029442`), where cytotoxicity occurs at nanomolar concentrations suppressing FLT3 autophosphorylation below `20%` of baseline. Systemic nanomolar kinase inhibition of FLT3, ABL, and mitotic Aurora kinases is incompatible with chronic or pulsed geroprotective dosing.

---

### 4. Human Pharmacokinetics & Oral Bioavailability
- **Oral Bioavailability (`%F`) & First-Pass:** Preclinical rat `%F` ~ `35.8%`. In humans, KW-2449 undergoes rapid **MAO-B + AO-mediated oxidative clearance** (`PMID:28751116`).
- **Clinical Exposure (`PMID:19029442`):** Across oral escalating regimens (`25–500 mg/day`), `Tmax` occurred around `2 h` post-dose, reaching nanomolar plasma concentrations sufficient only for transient FLT3 suppression, with a short apparent plasma half-life (`t1/2` ~ `2.5–3.5 h`) for both parent drug and M1.

---

### 5. Clinical Safety & Trial Disposition
- **Terminated Phase 1 Trials:** Both registered clinical trials in acute leukemias/AML (`NCT00346632`, `NCT00779480`) are **`TERMINATED`** due to short half-life, transient target inhibition, and inability to define a tolerable, effective schedule.
- **Clinical Toxicities & Mechanistic Hazards:**
  - Dose-limiting toxicities (DLTs) included **Grade 3 atrial fibrillation** (cardiac arrhythmia hazard) and **Grade 3 vomiting** (`PMID:19029442`).
  - **Reactive Metabolite Toxicity:** MAO-B-dependent formation of an iminium ion that irreversibly inactivates AO and **covalently binds endogenous proteins** (`PMID:29451686`).
  - **Cytotoxic Antineoplastic Profile:** Low-nanomolar inhibition of Aurora, FLT3, and ABL kinases carries severe proliferative, hematologic, and organ toxicity risks.

---

### 6. Conclusion
Rejected under `REJECTED_CLINICAL_SAFETY`. KW-2449 is a discontinued cytotoxic multikinase inhibitor (`NCT00346632`, `NCT00779480`) that does not strongly inhibit MAO-B (`PMID:29451686`); instead, MAO-B bioactivates it into a protein-reactive iminium ion (`PMID:28751116`, `PMID:29451686`), compounded by nanomolar FLT3/ABL/Aurora cytotoxicity and Grade 3 atrial fibrillation/vomiting DLTs.