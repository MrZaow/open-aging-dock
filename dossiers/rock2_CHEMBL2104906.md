# Tier 1 Primary Audit: Nandrolone Cyclotate (`CHEMBL2104906`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (Unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)
- **Summary:** **Nandrolone cyclotate** (`CHEMBL2104906`, CAS `22263-51-0`, PubChem CID `164526`, code `RS-3268R`) is an unmarketed, investigational synthetic anabolic-androgenic steroid (AAS) prodrug ($17\beta$-ciclotate ester of 19-nortestosterone). Despite a favorable *in silico* docking score against **Rho-associated protein kinase 2 (ROCK2)** (`CHEMBL2973`; UniProt `O75116`; consensus `-10.043 kcal/mol`), it fails translational pharmacology and clinical safety criteria: (i) it is an ester prodrug designed for intramuscular (IM) depot injection with negligible oral bioavailability of the parent steroid (`<3%`), (ii) intact ester does not stably circulate due to esterase cleavage while cleaved nandrolone binds the **androgen receptor (AR)** at low-nanomolar concentrations (`~1–10 nM`), and (iii) AAS carry severe endocrine, cardiovascular, and hepatic toxicities plus **DEA Schedule III** controlled-substance restrictions.

---

## 2. Target Novelty & Structural Docking Assessment
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **Literature & Database Novelty:** Zero experimental ROCK2 bioactivity records exist for nandrolone cyclotate in ChEMBL (`chembl_total_nM_records = 0`) and zero PubMed/ClinicalTrials.gov links connect nandrolone cyclotate to `ROCK2` or geroprotection (`pubmed_novelty = 0`, `clinical_trials_count = 0`).
- **Docking & Scaffold Metrics:**
  - Consensus affinity: `-10.043 kcal/mol` (`conf1 = -10.634 kcal/mol`, `conf2 = -9.452 kcal/mol`).
  - Novelty vs. known ROCK2 actives: `max_tanimoto = 0.1383` (structurally distinct steroidal scaffold).
  - Physicochemical profile: `MW = 422.6 g/mol`, `XLogP = 5.8`, `QED = 0.3943`, rotatable bonds `= 3`.
  - Binding-site contacts: `12` total contacts (`2` polar) engaging ATP-pocket/hinge/P-loop residues (`ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `GLU170_A`, `ASP218_A`, `LEU221_A`, `ASP232_A`).
- **Benchmark Context:** Clinically validated, selective oral ROCK2 inhibition is already achieved by **belumosudil** (KD025; biochemical `IC50 ~ 60–105 nM` for ROCK2 vs. `~3–24 uM` for ROCK1; `PMID: 33877856`), rendering a steroidal AAS prodrug pharmacologically inferior and unnecessary.

---

## 3. ChEMBL Pharmacology, Off-Targets & Pharmacokinetics
- **Prodrug Mechanism & Potent AR Off-Target:** Esterification at C17$\beta$ (`XLogP = 5.8`) increases lipophilicity to form a slow-release IM oil depot that hydrolyzes *in vivo* to active **nandrolone** (19-nortestosterone). Nandrolone is a high-affinity agonist of the human **androgen receptor (AR)** with relative binding affinity (RBA) reported at `~150%–250%` of testosterone (`PMID: 6539197`, `PMID: 4021486`), corresponding to an apparent `Ki` / `Kd` in the low-nanomolar range (`~1–10 nM`).
- **Oral Bioavailability (`%F`) & First-Pass Metabolism:** Unesterified oral nandrolone undergoes extensive gastrointestinal degradation and hepatic first-pass metabolism, yielding negligible systemic oral bioavailability (`~0.3%–2.9%` in animal models; `<3%` in humans) and a short free terminal half-life (`<4.3 h`). Thus, nandrolone esters are unsuitable for oral chronic dosing and rely on IM "flip-flop" depot kinetics (terminal $t_{1/2} \approx 7–12\text{ days}$ for nandrolone decanoate, `PMID: 15713722`).
- **Plasma $C_{max}$ vs. Target Engagement:** Single IM doses of the clinical benchmark ester nandrolone decanoate (`50–150 mg IM`) produce peak serum nandrolone $C_{max}$ values of only `2.14–5.16 ng/mL` (`~7.8–18.8 nM` total serum concentration; `PMID: 15713722`). Although nandrolone displays low SHBG affinity (`~5%` of testosterone), it remains extensively bound to serum albumin, yielding low-nanomolar/sub-nanomolar unbound $C_{max}$. Furthermore, intact **nandrolone cyclotate** is rapidly cleaved by plasma/tissue esterases upon absorption and cannot sustain intact exposure to engage the ROCK2 ATP pocket without overwhelming AR activation at nanomolar levels.

---

## 4. Clinical Safety, Commercial Status & Regulatory Verification
- **CAS & Commercial Availability:** CAS `22263-51-0` verified. Although assigned a USAN and evaluated in small early Phase 2 volunteer nitrogen-balance studies, **nandrolone cyclotate was never FDA-approved, commercialized, or marketed** (zero OTC or prescription availability).
- **Controlled Substance & Anti-Doping Status:** Nandrolone and its esters are **DEA Schedule III** controlled substances under the Anabolic Steroids Control Act and prohibited by WADA.
- **Safety Liabilities (Class & Organ Toxicity):**
  - **Endocrine Toxicity:** Potent suppression of the hypothalamic-pituitary-gonadal (HPG) axis (hypogonadism, spermatogenic arrest/infertility, gynecomastia, irreversible virilization in females).
  - **Cardiotoxicity & Dyslipidemia:** Left ventricular hypertrophy, myocardial and coronary fibrosis, oxidative myocardial injury, and severe atherogenic lipid shifts (marked HDL depression, LDL elevation).
  - **Hepatotoxicity:** Documented elevation of AST/ALT/ALP, oxidative stress, lipid accumulation, and hepatic fibrosis with sustained AAS exposure, plus fluid retention/edema and hypercalcemia warnings.

---

## 5. Conclusion
**Nandrolone cyclotate (`CHEMBL2104906`) is `REJECTED_CLINICAL_SAFETY`** for ROCK2 (`CHEMBL2973`) aging repurposing. Its status as an unapproved, Schedule III injectable AAS ester prodrug with `<3%` oral `%F`, rapid esterase cleavage to a `1–10 nM` AR agonist, and severe multi-organ endocrine/cardiovascular/hepatic toxicities precludes clinical translation.