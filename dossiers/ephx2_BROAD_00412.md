## Primary Audit: APTO-253 (`BROAD_00412`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

### 1. Executive Summary & Verdict
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (incompatible with both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` for aging/sEH modulation)
- **Rationale:** Despite a strong consensus docking score (`-11.707 kcal/mol`) against EPHX2, **APTO-253** (`CHEMBL4297261`, CAS `916151-99-0`) is a discontinued, IV-only Phase 1 cytotoxic/genotoxic oncology agent that chelates endogenous iron to form `[Fe(253)3]`, stabilizes G-quadruplex DNA, represses *MYC*, and directly induces **DNA damage, cell-cycle arrest, and apoptosis** (`PMID:29626127`). Combined with infusion-related hypersensitivity and hypotension dose-limiting toxicities (`PMID:26268924`), unestablished oral bioavailability, and clinical discontinuation (`NCT02267863` terminated), APTO-253 poses unacceptable safety and translational barriers for sEH/aging repurposing.

---

### 2. Compound Identity, Structure & Commercial Status
- **Name / Synonyms:** APTO-253 (LOR-253, LT-253; `BROAD_00412`)
- **Identifiers:** PubChem `CID:11960271` | ChEMBL `CHEMBL4297261` | CAS `916151-99-0`
- **Physicochemical Properties:** MW `367.4 g/mol`, `XLogP = 4.3`, `RotatableBondCount = 1`, `QED = 0.3897` (planar 2-indolylimidazole[4,5-d]phenanthroline scaffold)
- **Commercial / OTC Availability:** **Research-use-only chemical** (supplied by MedChemExpress, Selleck, AbMole, InvivoChem). Not FDA/EMA-approved, not available OTC or as a supplement, and clinical development was officially discontinued by Aptose Biosciences in December 2021.

---

### 3. Target Docking & PubMed Novelty vs. `EPHX2` (`CHEMBL2409`)
- **In Silico Docking (`BROAD_00412` on `EPHX2`):**
  - Consensus affinity: `-11.707 kcal/mol` (`conf1: -11.399 kcal/mol`, `conf2: -12.016 kcal/mol`)
  - Structural novelty: `max_tanimoto = 0.1375` vs. known EPHX2 ligands
  - Binding site contacts: `12` total contacts (`3` polar) involving `ASP335_A, ASP496_A, LEU408_A, LEU499_A, LYS495_A, MET419_A, PHE267_A, PHE387_A, PHE497_A, SER412_A` (overlapping the sEH catalytic pocket).
  - MD status: `md_verdict = null`, `md_rmsd_mean_A = null`, `md_interaction_kcal = null` (not yet simulated).
- **PubMed Novelty & Experimental Pharmacology:**
  - `pubmed_novelty` returned `0` hits linking APTO-253 to `EPHX2`/sEH. Literature searches confirm **no published experimental `IC50` or `Ki` data** for APTO-253 against EPHX2 (`CHEMBL2409`).
  - Rather than functioning as an epoxide hydrolase inhibitor, APTO-253 acts via intracellular ferrous iron coordination (`[Fe(253)3]`), G-quadruplex (G4) DNA stabilization in *MYC*/*KIT* promoters and telomeres, *KLF4* and *CDKN1A* (p21) induction, and DNA damage signaling (`PMID:29626127`, `PMID:26268924`).

---

### 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Route & Oral Bioavailability (`%F`):** Clinically administered **exclusively via IV infusion** (`PMID:26268924`, `NCT02267863`). Human oral bioavailability (`%F`) and gut/liver first-pass metabolism are uncharacterized/unsupported, and the rigid aromatic phenanthroline core (`XLogP = 4.3`, 1 rotatable bond) is prone to poor aqueous solubility and formulation instability (consistent with manufacturing/formulation holds).
- **Clinical Dosing & Plasma `Cmax`:**
  - In the Phase 1 solid tumor trial (`PMID:26268924`), IV doses of `20–387 mg/m²` were given on Days 1, 2, 15, and 16 of 28-day cycles (MTD `298 mg/m²`, RP2D `229 mg/m²`).
  - Total plasma `Cmax` across clinical dose-escalation cohorts reached up to `~6,100 nM` (`6.1 uM`). However, APTO-253 rapidly chelates iron in blood/cells to form `[Fe(253)3]`, and unbound plasma fraction (`fu`) and free monomeric exposure are not established for sEH engagement. Even if `nM`–`uM` total levels are transiently achieved IV, no experimental EPHX2 `IC50`/`Ki` exists to validate target occupancy at sub-toxic doses.

---

### 5. Clinical Safety, Genotoxicity & Development Status
- **Genotoxic / Cytotoxic Liability:** Directly stabilizes G-quadruplex DNA, triggers DNA damage and repair pathways (with synthetic lethality in *BRCA1/2*-deficient cells), induces `CDKN1A` (p21) and G0–G1 arrest, and drives apoptosis (`PMID:29626127`). Systemic DNA damage and iron sequestration are unacceptable for chronic or preventive anti-aging therapy.
- **Clinical Toxicities (`PMID:26268924`):**
  - **DLTs at `387 mg/m²`:** Hypersensitivity reactions and transient infusion-related hypotension despite prophylaxis.
  - **Tolerability:** Fatigue occurred in `>10%` of patients; `9/32` solid-tumor patients discontinued before completing Cycle 2 due to adverse events.
- **Trial & Program Termination:**
  - `NCT02267863` (Phase 1 R/R AML/MDS, IV weekly) status is **`TERMINATED`** (`whyStopped`: *"Drug manufacturing process and procedure review"*).
  - Aptose Biosciences discontinued all APTO-253 development in December 2021 following lack of objective responses, historical FDA clinical holds, and manufacturing/formulation issues.

---

### 6. Conclusion
**APTO-253 (`BROAD_00412`, `CHEMBL4297261`, CAS `916151-99-0`) is `REJECTED_CLINICAL_SAFETY`** for EPHX2 repurposing. It is a discontinued IV-only DNA-damaging G-quadruplex stabilizer and iron chelator with hypersensitivity/hypotension DLTs, no oral `%F` data, and no verified sEH (`CHEMBL2409`) biochemical inhibition.