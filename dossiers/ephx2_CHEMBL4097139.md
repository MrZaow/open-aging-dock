# Tier 1 Primary Audit: ICANBELIMOD (`CHEMBL4097139`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Overall Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*

---

## 1. Target Engagement & Literature Novelty
- **Target:** Human soluble epoxide hydrolase (`EPHX2`, `CHEMBL2409`, UniProt `P34913`), where `Asp335` and `Asp496` form part of the C-terminal epoxide hydrolase catalytic triad (`Asp335–Asp496–His524`).
- **In Silico Docking Profile:** Consensus score `-11.149 kcal/mol` (`conf1 = -10.819`, `conf2 = -11.48 kcal/mol`), `max_tanimoto = 0.1932`, `QED = 0.6282`, 10 contacts (7 polar) spanning `ASP335_A`, `ASP496_A`, `GLN384_A`, `GLY523_A`, `LEU408_A`, `LYS495_A`, `MET339_A`, `PHE267_A`, `PHE381_A`, and `SER412_A`. No MD simulation has been run (`md_verdict: null`).
- **PubMed / Literature Novelty:** **Novel in silico hypothesis, unvalidated experimentally.** Pre-fetched `pubmed_novelty` returned `0` hits, and direct PubMed queries for `icanbelimod` / `CBP-307` / `1514888-56-2` yielded only `PMID:38953034` (Phase 1 PK/PD/safety) and `PMID:35412894` (cryo-EM structure of S1PR1–Gi bound to CBP-307). No biochemical `IC50` or `Ki` against `EPHX2` has been reported.

---

## 2. ChEMBL Pharmacology & Off-Target Liability
- **Primary Potent Mechanism (`CHEMBL4333`):** Icanbelimod (`CBP-307`) is a clinical **sphingosine 1-phosphate receptor 1 (`S1PR1`)** agonist with `EC50 = 10.0 nM` (`pChEMBL = 8.00`; 1 ChEMBL bioactivity record) and `S1PR5` activity (`PMID:35412894`).
- **Biological Consequence:** Activation and internalization of `S1PR1` traps lymphocytes inside lymphoid organs, producing rapid, dose-dependent peripheral **immunosuppression (lymphopenia)** at sub-milligram human oral doses (`PMID:38953034`).

---

## 3. Human Oral Bioavailability, PK & Unbound Margin vs. Predicted Affinity
- **Physicochemical Properties (PubChem `CID:117972004`):** `MW = 409.5 g/mol`, `XLogP = 2`, 7 rotatable bonds, featuring an azetidine-3-carboxylic acid headgroup on a lipophilic diphenyl-oxadiazole scaffold.
- **Oral Bioavailability (`%F`) & Protein Binding (`fu`):** Absolute human `%F` and plasma protein binding (`fu`) are not reported in `PMID:38953034` (`NCT02280434`) or posted ClinicalTrials.gov records (mass-balance study `NCT05040113` is completed without public PK results).
- **Human Clinical PK (`PMID:38953034`, `NCT02280434`):**
  - Oral absorption exhibits `Tmax = 5.0–7.33 h` fasted (`0.1–2.5 mg`) and `t1/2 = 22.8–28.8 h`. A high-fat meal (`0.5 mg`) delayed `Tmax` to `10.67 h` and increased `Cmax` `1.77-fold` (`4.84` → `8.58 ng/mL`) and `AUClast` `1.81-fold` (`160` → `290 ng·h/mL`).
  - **Single-dose total plasma `Cmax`:** `0.537 ng/mL` (`1.31 nM`) at `0.1 mg`; `1.53 ng/mL` (`3.74 nM`) at `0.25 mg`; `4.84 ng/mL` (`11.8 nM`) at `0.5 mg` fasted; `8.58 ng/mL` (`21.0 nM`) at `0.5 mg` fed; and `19.0 ng/mL` (`46.4 nM`) at `2.5 mg` (supratherapeutic/toxic).
  - **Steady-state (Day 28) total plasma `Cmax`:** `4.23 ng/mL` (`10.3 nM`) at `0.15 mg QD` and `6.30 ng/mL` (`15.4 nM`) at `0.25 mg QD`. Phase 2 UC (`NCT04700449`) evaluated `0.1 mg` and `0.2 mg QD`.
- **Exposure-Margin Assessment:** Even assuming `fu = 1.0` (an overestimate, as acidic S1PR1 modulators are typically highly plasma-protein bound), total steady-state `Cmax` at tolerated clinical doses (`10.3–15.4 nM`) is at best equal to its primary `S1PR1` `EC50` (`10.0 nM`), meaning unbound `Cmax` is likely sub-nanomolar to low single-digit nanomolar. Escalating to achieve higher exposure (`2.5 mg`, `46.4 nM` total `Cmax`) immediately hits dose-limiting cardiac toxicity.

---

## 4. Clinical Safety & Regimen Fit
- **Cardiotoxicity / Conduction Abnormalities (`PMID:38953034`, `NCT04818229`):**
  - Single-dose `2.5 mg` (`N=3`) caused cardiac TEAEs in `3/3 (100%)` healthy subjects: **1 serious adverse event of transient asystole (`33.3%`)**, **sinus bradycardia (`2/3`, `66.7%`)**, and **bradycardia (`1/3`, `33.3%`)**.
  - Multiple-dose `0.15–0.25 mg QD` (`N=12`) caused cardiac TEAEs in `3/12 (25.0%)`, including **second-degree atrioventricular (AV) block** (`1/6` at `0.25 mg`, leading to discontinuation), sinus bradycardia (`1/6` at `0.15 mg`), and extrasystole (`1/6` at `0.15 mg`). A dedicated Phase 1 QTc study (`NCT04818229`) was also required.
- **Immunosuppression & Infectious Risk (`PMID:38953034`, `NCT04700449`):**
  - Peripheral lymphocytes fell by `-11%` (`0.1 mg`), `-40%` (`0.25 mg`), `-71%` (`0.5 mg`), and `-77%` (`2.5 mg`) after single doses, and `-49%` (`0.15 mg QD`) to `-75%` (`0.25 mg QD`) at Day 28 (recovering ~7 days post-discontinuation). Clinical **lymphopenia** TEAE occurred in `5/12 (41.7%)` multiple-dose healthy volunteers (`4/6 [66.7%]` at `0.25 mg QD`).
  - In Phase 2 moderate-to-severe UC (`NCT04700449`, `N=145`), SAEs in open-label `0.2 mg` (`8/40`) included **cytomegalovirus infection** (`1/40`), **anal abscess** (`1/40`), and **cholera** (`1/40`).
- **Hepatotoxicity Signal (`PMID:38953034`):** **Transaminases increased** caused study drug discontinuation in `1/6 (16.7%)` healthy subjects at `0.25 mg QD`.
- **Regimen Classification (`REJECTED_CLINICAL_SAFETY`):** Potent `S1PR1`-mediated lymphopenia (`-49%` to `-75%`), second-degree AV block, transient asystole at `2.5 mg`, and transaminase elevation preclude both chronic daily geroprotective administration (`CHRONIC_DAILY_CANDIDATE`) and intermittent pulse dosing (`INTERMITTENT_PULSE_ONLY`).

---

## 5. CAS Verification & Commercial Availability
- **CAS Number:** **`1514888-56-2`** (verified via PubChem `CID:117972004`; synonym `CBP-307`).
- **Availability:** **Investigational Phase 2 drug (Connect Biopharm LLC); NOT FDA-approved and NOT available OTC.** Supplied exclusively as a research chemical / analytical standard (e.g., MedChemExpress `HY-101265` / `HY-101265R`, MedKoo `581029`, TargetMol, Probechem).