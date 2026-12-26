<!-- task_key=deep_red_team:rock2_BROAD_00479:r1 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Tier 6 Deep Red-Team Review: `rock2_BROAD_00479` (Aticaprant)

**Candidate:** `aticaprant` (`BROAD_00479`, `CHEMBL1921847`, PubChem CID `44129648`, CAS `1174130-61-0`)  
**Synonyms:** `LY2456302`, `JNJ-67953964`, `CERC-501`  
**Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`)  
**Computational Baseline:** Consensus `-10.569 kcal/mol` (`STABLE_BINDER`), Clinical `max_phase = 3.0` (Phase 3 MDD program discontinued)  
**Verdict:** **`DOWNGRADE_RISK`**

---

### 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Assessment
- **Active Composition-of-Matter & Form IP:** Originally discovered by Eli Lilly, licensed to Cerecor (Avalo Therapeutics), and acquired/developed by Janssen (Johnson & Johnson). Core composition-of-matter/scaffold filings (e.g., `US10676469`, priority 2013–2014 window) project primary expiry around **2031–2033**, while subsequent Janssen crystalline form and formulation patents (e.g., `US11998524`) extend protection into the **2040s**. Commercial FTO for repurposing is blocked without licensing.
- **Target Novelty (`PubMed`):** Zero PubMed hits link aticaprant (`LY2456302` / `JNJ-67953964` / `CERC-501`) to `ROCK2`, `ROCK1`, or Rho-associated kinase inhibition (`pubmed_novelty: []`; targeted PubMed ROCK2 query returned `0` results). While method-of-use novelty for ROCK2 exists conceptually, the computational pose is entirely unvalidated experimentally and lacks a canonical kinase hinge-binding motif.

---

### 2. ChEMBL Potency, Selectivity & Close-Analog Audit (`>= 0.70` Tanimoto)
- **Overwhelming Primary-Target Pharmacology (KOR/MOR/DOR):** In ChEMBL (`CHEMBL1921847`, 62 activity records), aticaprant is an ultra-potent **kappa-opioid receptor (`CHEMBL237`) antagonist**:
  - **KOR (`CHEMBL237`):** `Ki = 0.597–0.949 nM`, `Kb = 0.81–0.813 nM` (central KOR occupancy preclinical `ED50 = 0.33–0.4 mg/kg`).
  - **MOR (`CHEMBL233`):** `Ki = 16.4–22.7 nM`, `Kb = 17.4–40.1 nM` (~24–30-fold selective for KOR over MOR).
  - **DOR (`CHEMBL236`):** `Ki = 122.0–166.0 nM`, `Kb = 110.0 nM` (~175–190-fold selective).
- **Close-Analog Landscape (`>= 0.70` Tanimoto):** Similarity search on `CHEMBL1921847` returned **12 ChEMBL molecules** (`CHEMBL4063074`, `CHEMBL1921848`, `CHEMBL4069892`, `CHEMBL4062024`, `CHEMBL4090064`, `CHEMBL4082214`, `CHEMBL1921846`, `CHEMBL1921845`, `CHEMBL1921844`, `CHEMBL5499267`, `CHEMBL5409676`).
  - **ROCK2 (`CHEMBL2973`) activity across all analogs:** **`0` records**.
  - **All recorded analog targets:** Restricted to opioid receptors (`CHEMBL237`, `CHEMBL233`, `CHEMBL236`), `Rattus norvegicus` (`CHEMBL376`), `Striatum` (`CHEMBL613663`), `Nucleic Acid` (`CHEMBL345`), and `Unchecked` (`CHEMBL612545`).
- **Counter-Screen Requirement:** Any experimental follow-up requires enzymatic `ROCK2` (`CHEMBL2973`) + `ROCK1` IC50 determination alongside a broad kinome panel and `KOR`/`MOR` counter-screening, because systemic exposure cannot avoid complete central KOR saturation (`< 1 nM`).

---

### 3. Oral Bioavailability, Clinical PK/Dose Realism & Metabolism
- **Oral Bioavailability (`%F`) & Clearance:** Absolute oral bioavailability is **~25%** in both humans and rats (ChEMBL `CHEMBL376` / `CHEMBL612558`: `F = 25.0–25.4%`; high rat clearance `CL = 89.3 mL/min/kg`). Hepatic clearance proceeds via CYP-mediated oxidative metabolism and conjugation (`14C`-aticaprant AME studies). While oral tablet delivery achieves central KOR target engagement without specialized phytosome/liposomal vehicles, 75% first-pass/absorption loss limits high-dose systemic exposure.
- **Physicochemical & Clinical Exposure Mismatch:** MW `418.5 Da`, **`XLogP = 5`**, `6` rotatable bonds. Clinical trials used low oral doses (**`10 mg/day`** in Phase 3 MDD `NCT06514742`; `2–60 mg` in Phase 1 SAD/MAD) tailored for sub-nanomolar KOR occupancy, with a long human elimination half-life of **30–40 h** (`Tmax = 1–2 h` in rat; `T1/2 = 1.8–3.8 h` in rat, `21 h` in ChEMBL ADMET entry). High lipophilicity (`XLogP = 5`) implies high plasma protein binding and low unbound plasma `Cmax` at 10 mg, creating a severe exposure gap if micromolar concentrations are needed for off-target ROCK2 inhibition.

---

### 4. Safety, Toxicity Flags (AMES / hERG / DILI / QT) & Regimen Fit
- **hERG / QT Liability:** ChEMBL contains **`0` hERG (`CHEMBL240`) assay records** for aticaprant or its `>= 0.70` analogs. In Phase 1/2 human trials (2–60 mg/day), ECG monitoring showed no clinically significant QTc or vital sign abnormalities, and TEAEs were mild (headache, diarrhea, nasopharyngitis, pruritus). However, the combination of **`XLogP = 5` and a basic pyrrolidine tertiary amine** is a classical hERG/phospholipidosis/DILI structural alert if doses are escalated above the 10–60 mg KOR window to chase kinase potency.
- **Clinical Attrition:** Of 5 ClinicalTrials.gov records, the pivotal Phase 3 MDD adjunctive trial **`NCT06514742`** (`Aticaprant 10 mg`) is **`TERMINATED`** (J&J discontinued the VENTURA Phase 3 program in March 2025 for insufficient efficacy) and **`NCT02218775`** (`FASTMAS`) was **`WITHDRAWN`**, leaving `NCT02641028` (Phase 2, COMPLETED), `NCT04791332` (Phase 1, COMPLETED), and `NCT07615426` (Phase 1 schizophrenia, RECRUITING).
- **Regimen & Safety Classification:** **`INTERMITTENT_PULSE_ONLY`** (or rejected without biochemical ROCK2 potency < 10 nM). Although `10 mg` QD was tolerated chronically for KOR antagonism, daily chronic dosing at higher exposures to engage an unvalidated off-target kinase introduces unacceptable CNS opioid receptor blockade (100% KOR + MOR engagement above ~15–20 nM) and uncharacterized high-dose hERG/hepatic risk, compounded by a 30–40 h human half-life that causes accumulation.

---

### 5. Lab & OTC Access
- **CAS & Commercial Availability:** Verified CAS **`1174130-61-0`**. Available only as a specialty research chemical (e.g., Cayman Chemical, MedChemExpress, DC Chemicals). **Not available OTC and not an off-patent cheap generic.**

---

### Red-Team Recommendation
Downgrade `rock2_BROAD_00479`. Before any cellular aging or in vivo study, verify whether aticaprant inhibits recombinant `ROCK2` (`CHEMBL2973`) in a cell-free biochemical assay (`IC50` vs `KOR Ki < 1 nM`); if `ROCK2 IC50 > 50 nM`, deprioritize immediately due to insurmountable KOR/MOR on-target pharmacology, ~25% oral `%F`, `XLogP = 5` dose-escalation risk, and active Eli Lilly/Janssen IP (`US10676469`, `US11998524`).