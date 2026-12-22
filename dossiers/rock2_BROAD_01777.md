# Tier 1 Primary Audit: Fenretinide (`BROAD_01777` / `CHEMBL7301`) vs. ROCK2 (`CHEMBL2973`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for chronic daily geroprotection; even Phase 3 chemoprevention required periodic drug holidays to reverse ocular toxicity)*

---

## 1. Target, Candidate & Structural Docking Summary
- **Target:** Rho-associated protein kinase 2 (ROCK2), `CHEMBL2973`, UniProt `O75116`.
- **Candidate:** Fenretinide (4-HPR; *N*-(4-hydroxyphenyl)retinamide), `CHEMBL7301` (`max_phase: 3`), PubChem `CID: 5288209`, CAS `65646-68-6`.
- **Physicochemical Profile:** MW `391.56` g/mol (`C26H33NO2`), `XLogP = 7.3` (ChEMBL `ALogP = 6.86`), `PSA = 49.33` Å², `QED = 0.3159`, Lipinski Ro5 violations = `1` (excessive lipophilicity).
- **Commercial / Regulatory Status:** Investigational synthetic retinoid (evaluated in Phase 2/3 oncology and cystic fibrosis trials: `NCT00002646`, `NCT03265288`, `NCT02495415`, `NCT00075491`, `NCT00003601`); **not FDA/EMA-approved and not OTC-available** (research reagent / clinical-trial supply only).
- **Docking & MD Status:** Consensus score `-10.096 kcal/mol` (`conf1: -10.065 kcal/mol`, `conf2: -10.127 kcal/mol`), `16` contacts (`3` polar) engaging ATP-pocket/hinge/DFG residues (`ALA102_A, ALA119_A, ARG100_A, ASP232_A, GLU140_A, GLU170_A, GLY101_A, ILE98_A, LEU221_A, LYS121_A`). `max_tanimoto = 0.1667` indicates scaffold novelty relative to known ROCK2 inhibitors. Molecular dynamics validation has **not** been performed (`md_verdict: null`).

---

## 2. Literature Novelty & ChEMBL Pharmacology / Off-Targets
- **ROCK2 Novelty:** ChEMBL records **0** bioactivity measurements for `CHEMBL7301` against `CHEMBL2973` (ROCK2), and literature confirms fenretinide is not a direct ROCK1/ROCK2 inhibitor (any cytoskeletal/EMT Rho-axis shifts are secondary downstream effects). While computationally novel (`max_tanimoto = 0.1667`), high-lipophilicity ligands (`XLogP = 7.3`) frequently yield inflated hydrophobic docking scores in kinase ATP clefts without experimental potency.
- **Confirmed Off-Targets (`CHEMBL7301`):**
  - **Retinol-Binding Protein 4 (`CHEMBL3100`):** `Kd = 156 nM`, `EC50 = 2372 nM` — high-affinity displacement of endogenous retinol triggers renal clearance of RBP4 and systemic vitamin A depletion.
  - **Nuclear Retinoid Receptors:** RAR-gamma (`CHEMBL2003`, `Ki = 400 nM`), RXR-alpha (`CHEMBL2061`, `Ki = 2200 nM`), RXR-beta (`CHEMBL1870`, `Ki = 2800 nM`), RXR-gamma (`CHEMBL2004`, `Ki = 6000 nM`).
  - **Weak Kinase Activity:** mTOR (`CHEMBL2842`, `Potency = 13.09 uM`), MAPK1 (`CHEMBL4040`, `39.81 uM`).
  - **Cellular Cytotoxicity (ROS / Ceramide-Mediated Apoptosis):** MCF7 (`CHEMBL387`, `IC50 = 150 nM`), PC-3 (`CHEMBL390`, `IC50 = 3.6 uM`), Caov-3 (`CHEMBL614379`, `3.7 uM`), OVCAR-3 (`CHEMBL614213`, `6.9 uM`), LNCaP (`CHEMBL612518`, `7.5 uM`), MDA-MB-231 (`CHEMBL400`, `7.7 uM`), SK-OV-3 (`CHEMBL614925`, `8.2 uM`).

---

## 3. Human Pharmacokinetics, Oral Bioavailability & Unbound Exposure vs. Affinity
- **Oral Bioavailability (`%F`):** Poor and solubility/absorption-limited due to extreme lipophilicity (`XLogP = 7.3`), showing saturable GI absorption with standard oral capsules (`PMID:18551351`, `PMID:12695279`). Specialized lipid/micellar/cyclodextrin vehicles (e.g., Lym-X-Sorb, LAU-7b) are required to improve systemic uptake.
- **Human Total Plasma $C_{\max}$:**
  - *Chronic chemoprevention (`200 mg/day` PO):* Steady-state total plasma concentration averages `~1 uM` (`~350 ng/mL`) and depresses plasma retinol/RBP by `65–71%`.
  - *High-dose oncology (`100–4000 mg/m^2/day` PO, `PMID:18551351`):* Single-dose mean $C_{\max}$ `0.9–6.6 uM`; steady-state mean $C_{\max}$ `1.6–14.5 uM`.
- **Unbound Plasma $C_{\max}$ ($C_{\max,u}$) Gap:** Fenretinide exhibits **$>99.95\%$ human plasma protein binding** ($f_u < 0.0005$, `PMID:37466857`). Consequently, unbound plasma concentrations are **`<0.5 nM` at `200 mg/day`** and **`<7.25 nM` even at `4000 mg/m^2/day`**. This leaves essentially zero realistic PK window to engage ROCK2 without overwhelming off-target RBP4 (`Kd = 156 nM`), RAR-gamma (`Ki = 400 nM`), and cytotoxic pathways.

---

## 4. Clinical Safety Assessment
1. **Ocular Toxicity / Nyctalopia (Night Blindness):** Dose-dependent impairment of dark adaptation caused by RBP4 binding (`CHEMBL3100`, `Kd = 156 nM`) and `65–71%` plasma retinol depletion (`PMID:34742949`). Reversible upon discontinuation or scheduled monthly drug holidays, but unacceptable for chronic daily geroprotective dosing.
2. **Teratogenicity:** Retinoid-class embryotoxicity mandates strict pregnancy prevention/contraception protocols in clinical trials.
3. **Cytotoxicity & Pro-Apoptotic Mechanism:** Potent antiproliferative/apoptotic activity (`MCF7 IC50 = 150 nM`) driven by ceramide accumulation and oxidative stress is antithetical to healthy-tissue longevity maintenance.
4. **Hepatotoxicity:** Dose-dependent transient transaminase (AST/ALT) elevations at high doses and isolated severe/fatal hepatic injury in multi-agent pediatric oncology regimens (`PMID:24622176`).

**Conclusion:** Fenretinide is rejected on clinical safety and PK/PD grounds (`REJECTED_CLINICAL_SAFETY`). Despite computational novelty against ROCK2 (`O75116`), its unapproved synthetic retinoid status, `>99.95%` protein binding (`Cmax,u < 0.5 nM` at `200 mg/day`), RBP4-mediated retinol depletion/nyctalopia, teratogenicity, cytotoxicity, and hepatic liabilities preclude chronic or preventive aging repurposing.