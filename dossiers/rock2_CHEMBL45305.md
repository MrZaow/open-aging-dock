# Scientific Audit: BEFIRADOL (`CHEMBL45305`) for ROCK2 (`CHEMBL2973`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` *(conditional on experimental ROCK2 potency confirmation; high-dose intermittent pulsing is contraindicated by $C_{\max}$-driven CNS adverse events)*

---

## 1. Compound & Target Identity
- **Candidate:** BEFIRADOL (synonyms: `NLX-112`, `F13640`; `CHEMBL45305`, PubChem CID `9865384`, CAS `208110-64-9`).
- **Physicochemical Profile:** MW `393.9 g/mol`, XLogP `3.2`, 5 rotatable bonds, QED `0.8371`, `max_tanimoto = 0.2234` vs. known ROCK2 ligands.
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`), an established mediator of cellular senescence, vascular aging, and fibrotic remodeling (`PMID:42312904`, `PMID:43105293`).
- **Commercial & Regulatory Status:** Clinical-stage investigational small molecule (Neurolixis; `max_phase = 2`, `first_approval = None`). **Not FDA/EMA-approved and not available OTC**; commercially accessible only as a laboratory research chemical (`CAS 208110-64-9`).

---

## 2. Novelty & Structural Rationale
- **PubMed / Literature Novelty:** Completely novel hypothesis. Pre-fetched PubMed novelty returned `0` hits and Europe PMC full-text intersection (`"befiradol" OR "NLX-112" OR "F13640"` + `"ROCK2"`) returned only 1 broad serotonin review (`PMID:40937192`) with **no experimental evidence** linking befiradol to `ROCK2` inhibition or binding.
- **In Silico Docking & MD Status:** Consensus docking score `-9.925 kcal/mol` (`conf1 = -9.917`, `conf2 = -9.933 kcal/mol`), forming `16` total contacts and `2` polar contacts across `ALA119_A, ASP232_A, GLU170_A, GLY101_A, ILE98_A, LEU123_A, LEU221_A, LYS121_A, MET169_A, MET172_A`. Molecular dynamics validation is absent (`md_verdict = null`).

---

## 3. Known ChEMBL Pharmacology & Off-Target Liability
Befiradol is an ultra-potent, highly selective **serotonin 5-HT1A receptor full agonist** (`PMID:22147258`, `PMID:39096379`):
- **Primary Target (`5-HT1A`, `CHEMBL273` / `CHEMBL214`):** `Ki = 0.8511 nM` (`pChEMBL = 9.07`), `Ki = 1.0 nM` (`pChEMBL = 9.00`), and functional `EC50 = 23.44–25.7 nM` (`pChEMBL = 7.59–7.63`).
- **Monoamine Off-Targets (>2,000-fold selectivity):** `D4` (`CHEMBL219`, `Ki = 2,000 nM`), `D3` (`CHEMBL234`, `Ki = 10,000 nM`), `D2` (`CHEMBL217`, `Ki = 15,000–46,000 nM`), `5-HT2A` (`CHEMBL2490`, `Ki = 23,000 nM`), and `D1A` (`CHEMBL5067`, `Ki = 26,000 nM`).
- **Kinase / ROCK2 Gap:** `0` experimental bioactivity records for befiradol against `ROCK2` (`CHEMBL2973`) or human kinases in ChEMBL.

---

## 4. Human Pharmacokinetics, Unbound $C_{\max}$ vs. Efficacy Window
- **Clinical Dosing (`NCT05148884`, `PMID:40091754`):** In the completed Phase 2a trial for Parkinson's L-DOPA-induced dyskinesia (`NCT05148884`), oral `NLX-112` was gradually up-titrated over 28 days to a maximum maintenance dose of **2 mg/day (1 mg BID)**.
- **Human PK Qualitative Data:** `PMID:40091754` (`PMC12160962`) reports **high oral bioavailability** and **extended human plasma exposure (half-life >24 h)** with rapid CNS penetration (matching `[18F]-F13640` PET imaging in `NCT03347331` and preclinical rat PK in `PMID:39096379`). However, **exact quantitative human `%F` and plasma $C_{\max}$ values are not disclosed** in open peer-reviewed publications.
- **Unbound Exposure Mismatch:** Because the clinical dose is capped at **1 mg BID** (`2.54 µmol` per dose) and preclinical plasma protein binding is high (~96%, `fu ≈ 0.04`), unbound human plasma $C_{\max}$ is expected to lie in the **low-nanomolar / sub-nanomolar range**—sufficient to engage `5-HT1A` (`Ki = 0.85–1.0 nM`), but likely **orders of magnitude too low** to inhibit an unvalidated kinase off-target unless true `ROCK2` `Ki`/`IC50` is in the low-nanomolar range (`≤ 5–10 nM`).

---

## 5. Clinical Safety & Regimen Assessment
- **Safety Profile:** Clean clinical safety record to date. `drug_warning` in ChEMBL is empty (`black_box_warning = 0`, `withdrawn_flag = False`). In Phase 2a (`NCT05148884`, `PMID:40091754`), there were **no serious adverse events (SAEs)** and no clinically significant changes in 12-lead ECG, vital signs, or laboratory parameters; prior Phase 1/2 safety cohorts exposed >600 human subjects.
- **Dose-Limiting Liability:** Acute dosing triggers **$C_{\max}$-related 5-HT1A CNS adverse events** (dizziness, headache, nausea) requiring slow 28-day up-titration (`PMID:40091754`). This precludes high-dose `INTERMITTENT_PULSE_ONLY` regimens to force off-target kinase engagement.
- **Regimen Classification:** `CHRONIC_DAILY_CANDIDATE` (low-dose up-titrated oral maintenance), **currently unviable for progression without experimental data**.

---

## 6. Critical Missing Data (Next Steps)
1. **Biochemical Assay:** Measure direct `ROCK2` (`CHEMBL2973`) enzymatic `IC50`/`Ki` (e.g., ADP-Glo / radiometric kinase assay) and `ROCK1` selectivity.
2. **Computational & PK Verification:** Run MD simulation (`md_verdict`) on the docked `ROCK2` complex and obtain quantitative human `Cmax,u` and `%F` at 1 mg BID to confirm whether `Cmax,u / ROCK2 IC50` reaches a viable therapeutic index without triggering 5-HT1A CNS toxicity.