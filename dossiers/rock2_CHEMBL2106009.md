# Primary Audit: CIANERGOLINE (`CHEMBL2106009`) vs. ROCK2 (`CHEMBL2973` / UniProt `O75116`)

## 1. Executive Summary & Audit Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (tentative; **not** a `CHRONIC_DAILY_CANDIDATE` without off-target and safety counter-screening)
- **Rationale:** Cianergoline (`355/1057`, CAS `74627-35-3`) is a discontinued Phase 2 ergoline derivative with an encouraging computational docking score against ROCK2 (`-9.877 kcal/mol`) and low similarity to known ROCK2 actives (`max_tanimoto = 0.1856`). However, it has **zero** experimental kinase/ROCK2 bioactivity records in ChEMBL (`0` nM records), **zero** PubMed links to ROCK2 or aging, uncharacterized human oral bioavailability (`%F`) and unbound plasma `Cmax`, and documented peripheral dopaminergic (`DA2`) / $\alpha_1$-adrenergic activity plus a 30% nausea rate at 12 mg/day in humans (`PMID:4054204`).

---

## 2. Compound Identity & Commercial / Regulatory Status
- **Preferred Name / INN:** Cianergoline (`CHEMBL2106009`, PubChem `CID 71136`, UNII `6337Z9RO7D`)
- **Synonyms / Dev Codes:** `355/1057`, `2-CMEBP`, `2-cyano-3-(6-methylergolin-8β-yl)propionamide`
- **CAS Number:** `74627-35-3` (verified via PubChem `CID 71136`)
- **Physicochemical Profile:** MW `322.41` Da (`C19H22N4O`), `XLogP = 1.8` (`alogp = 2.14`), `PSA = 85.91` Å², `HBD = 2`, `HBA = 3`, rotatable bonds `3`, `QED = 0.9075`, Lipinski Ro5 violations `0`
- **Development & OTC Status:** `max_phase = 2.0` in ChEMBL (`first_approval = null`, `dosed_ingredient = false`, `ClinicalTrials.gov = 0` studies). Never marketed or FDA/EMA-approved; **no OTC availability**. Available only as a specialty research chemical.

---

## 3. Target Novelty & In Silico Binding Assessment (`ROCK2`)
- **Target:** Human Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`, EC `2.7.11.39`)
- **Literature & Assay Novelty:**
  - **PubMed:** `0` articles linking cianergoline to ROCK2, Rho-kinase, or aging/longevity.
  - **ChEMBL:** `0` bioactivity records (`nM` / `IC50` / `Ki`) for `CHEMBL2106009` across all targets; `0` annotated `drug_mechanisms` or `drug_indications`.
  - **Structural Novelty:** `max_tanimoto = 0.1856` against known `CHEMBL2973` ligands, indicating a distinct ergoline scaffold relative to canonical ROCK2 inhibitors.
- **Docking & Interaction Profile:**
  - Consensus affinity: `-9.877 kcal/mol` (`conf1: -9.825 kcal/mol`, `conf2: -9.928 kcal/mol`), `10` contacts, `2` polar interactions.
  - Contacting residues: `ILE98_A, ARG100_A, ALA119_A, LYS121_A, MET169_A, GLU170_A, MET172_A, LEU221_A, ALA231_A, PHE384_A` (spanning the ATP-binding hinge `GLU170`/`MET172`, catalytic `LYS121`, and DFG-region `PHE384`).
  - **MD Status:** `md_verdict = null` (molecular dynamics stability unverified).

---

## 4. Known Pharmacology, Human Pharmacokinetics & PK/PD Feasibility
- **Known Mechanism & Off-Targets:**
  - Functions as a peripheral dopamine receptor agonist (`DA2`) with additional $\alpha_1$-adrenergic receptor modulation (`PMID:4026460`, `PMID:3503920`).
  - Oral administration in spontaneously hypertensive rats (`3 mg/kg` lowered systolic BP by `40 mmHg`, `PMID:7805128`; 1-month oral dosing maintained hypotension without tachyphylaxis, `PMID:6685486`). Topically (`0.022–0.22 mg` in rabbits; `0.5 mg` in monkeys) lowered intraocular pressure (`PMID:3503920`).
- **Human Clinical Dosing & PK Gaps:**
  - In a 4-week randomized human study in `n = 20` patients with benign essential hypertension (`PMID:4054204`), cianergoline titrated to a **maximum oral daily dose of `12 ± 2 mg/day`** produced only a non-significant BP change (`159/104` to `152/98` mmHg vs. placebo `154/104` to `149/103` mmHg) and did not significantly alter serum prolactin, plasma renin, aldosterone, or catecholamines.
  - **Critical Data Gap:** Human oral bioavailability (`%F`), `Cmax`, `Tmax`, `t1/2`, plasma protein binding (`fu`), and hepatic CYP clearance have **never been published**. Consequently, unbound human plasma `Cmax` at `12 mg/day` cannot be compared against the predicted ROCK2 binding affinity (and there is no experimental `IC50`/`Ki` for ROCK2).

---

## 5. Clinical Safety & Regimen Classification
- **Observed Human & Preclinical Safety:**
  - ChEMBL reports `black_box_warning = 0` and `0` `drug_warnings`. No human DILI, hERG prolongation, or clinical carcinogenicity signals are published.
  - In `PMID:4054204`, **3 of 10 (30%)** patients on `12 ± 2 mg/day` experienced **nausea**. Unlike clonidine/propranolol, it did not impair male rat mounting behavior (`PMID:6867074`). In rats, oral dosing suppressed prolactin and induced 50–60% regression of DMBA-induced mammary tumors (`PMID:6416848`), an endocrine effect not observed in humans at `12 mg/day` (`PMID:4054204`).
- **Class & Off-Target Liabilities:**
  - **Hemodynamic & GI:** Peripheral `DA2` agonism and $\alpha_1$-adrenoceptor interaction risk hypotension, orthostasis, and nausea at systemically active doses.
  - **Unscreened Ergoline Risks:** Chronic daily ergoline exposure carries class risks of `5-HT2B`-mediated cardiac valvulopathy and fibrosis; `5-HT2B` and `hERG` binding profiles are completely absent for cianergoline.
- **Regimen Classification (`INTERMITTENT_PULSE_ONLY` vs. `CHRONIC_DAILY_CANDIDATE` vs. `REJECTED_CLINICAL_SAFETY`):**
  - Classified provisionally as **`INTERMITTENT_PULSE_ONLY`** (and **excluded from `CHRONIC_DAILY_CANDIDATE`**) due to the uncharacterized `5-HT2B`/fibrosis risk, 30% clinical nausea incidence, and peripheral `DA2`/$\alpha_1$ cardiovascular off-target effects.

---

## 6. Recommended Next Steps
1. **Biochemical validation:** Measure `ROCK2` (`O75116`) and `ROCK1` `IC50`/`Kd` in vitro (ADP-Glo or radiometric kinase assay) plus MD simulation (`md_verdict`).
2. **Safety & off-target counter-screen:** Assay `5-HT2B` agonism, `hERG`, `DA2`, and $\alpha_1$-adrenergic `Ki`/`EC50` to establish whether a therapeutic window exists below dopaminergic/vasoactive thresholds.
3. **ADME/PK profiling:** Determine Caco-2 permeability, human hepatocyte clearance, `fu`, and projected unbound `Cmax` at `<=12 mg` oral dosing.