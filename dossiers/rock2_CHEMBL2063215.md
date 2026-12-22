# Primary Scientific Audit: SC-43 (`CHEMBL2063215`) vs. ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging intervention)
- **Summary:** Although **SC-43** (`CHEMBL2063215`, PubChem `CID:70688629`, CAS `1400989-25-4`) exhibits strong predicted docking affinity (`-10.592 kcal/mol`) and structural novelty (`max_tanimoto = 0.3286`) against `ROCK2` (`CHEMBL2973`), it is an unapproved, cytotoxic Phase 1 oncology agent acting primarily as a potent **SHP-1 (PTPN6) agonist / p-STAT3 inhibitor** (`IC50 = 0.5 uM` in PLC5 cells) with documented in vitro hepatocyte cytotoxicity, ferroptosis, and DNA mismatch repair disruption (`PMID:38395000`), a **WITHDRAWN** Phase 1 monotherapy trial (`NCT03443622`), and absent human PK data.

---

## 2. Compound Identity, Physicochemical Profile & Commercial Status
- **Identifiers:** SC-43 | `CHEMBL2063215` | PubChem `CID:70688629` | CAS `1400989-25-4` (verified across PubChem and chemical suppliers).
- **Chemical Class & Properties:** Sorafenib-derived diaryl urea (`1-(4-chloro-3-(trifluoromethyl)phenyl)-3-(3-(4-cyanophenoxy)phenyl)urea`), MW `431.8 Da`, `XLogP = 6`, `4` rotatable bonds, `QED = 0.4843`.
- **Commercial / Regulatory Status:** Strictly a preclinical research chemical (available from MedChemExpress, Selleckchem, Sigma-Aldrich); **not OTC** and **not regulatory-approved** (no FDA/EMA approval or clinical label).

---

## 3. Target Novelty & In Silico Docking Assessment
- **Docking Metrics (`ROCK2`, `CHEMBL2973`):** Consensus score `-10.592 kcal/mol` (`conf1 = -10.713 kcal/mol`, `conf2 = -10.472 kcal/mol`), `17` ligand–protein contacts (`1` polar contact) engaging `ALA102_A, ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU170_A, GLY101_A, ILE98_A, LEU221_A, LYS121_A`.
- **PubMed & Bioactivity Novelty:** `0` PubMed publications link SC-43 to `ROCK2`, `ROCK1`, aging, cellular senescence, lifespan, or healthspan. No experimental `ROCK2` `IC50` or `Ki` exists in ChEMBL/PubChem. The hit is computationally novel for `ROCK2`, though `XLogP = 6` and only `1` polar contact out of `17` suggest substantial hydrophobic/non-specific binding contribution.

---

## 4. Known Pharmacology & Off-Target Liability
- **Primary Mechanism (SHP-1 / STAT3):** SC-43 directly binds the N-SH2 domain of **SHP-1 (PTPN6)** to relieve autoinhibition, activating phosphatase activity and suppressing **p-STAT3**, which drives apoptosis and anti-proliferative effects in hepatocellular carcinoma (`PMID:23908138`), breast cancer (`PMID:23938089`), and colorectal cancer stem cells (`PMID:30109144`). In PubChem BioAssay `AID:675253`, SC-43 inhibited human PLC5 cell growth with `IC50 = 0.5 uM` (24 h MTT). It also regressed liver fibrosis in mice by inducing hepatic stellate cell apoptosis (`PMID:28496142`).
- **Off-Target Hepatotoxicity Target:** Drug affinity responsive target stability (DARTS) proteomics in HepG2 cells identified **SART3** as a putative off-target binding protein associated with hepatocellular injury (`PMID:38395000`).

---

## 5. Human Pharmacokinetics & Exposure vs. Affinity
- **Oral Dosing in Trials:** Administered as an oral solution (`100 mg/mL`, planned escalation `100–1200 mg/day` q.d. for 28 days) in `NCT03443622`, and daily oral dosing in 21-day cycles combined with cisplatin (`75 mg/m2`) in `NCT04733521`.
- **Missing Human %F and Unbound Cmax:** Despite being described qualitatively as orally bioavailable in preclinical models, **no peer-reviewed human oral bioavailability (`%F`), unbound plasma `Cmax`, AUC, or half-life data exist** in PubMed or ClinicalTrials.gov (note: PubMed hit `PMID:41705479` refers to an unrelated `[(43)Sc]Sc-PSMA-617` radiotracer). Combined with high lipophilicity (`XLogP = 6`, predicting poor solubility and high plasma protein binding), unbound target-site exposure relative to predicted `ROCK2` affinity cannot be established.

---

## 6. Clinical Safety & Toxicology Red Flags
- **Clinical Trial Failures / Gaps:**
  - `NCT03443622` (Phase 1 monotherapy in refractory solid tumors, SupremeCure Pharma Inc.): **WITHDRAWN**, no safety or MTD results posted.
  - `NCT04733521` (Phase 1/2 SC-43 + cisplatin in NSCLC/BTC, RaND Biosciences): **UNKNOWN** status, no safety results posted.
- **Cytotoxicity & Hepatocellular Injury (DILI Risk):** In `PMID:38395000` (2024), continuous SC-43 exposure significantly impaired human HepG2 viability and altered `48` proteins and `184` metabolites, implicating **ferroptosis, pyrimidine metabolism disruption, DNA mismatch repair perturbation (`MSH2`, `RPA1`, `RFC3`), and ABC transporter dysregulation (`TAP1`)**.
- **Unassessed Liabilities:** No published hERG, chronic toxicology, carcinogenicity, or reproductive/endocrine safety profiles exist.

---

## 7. Final Recommendation
Reject `SC-43` (`CHEMBL2063215`) from aging/longevity `ROCK2` repurposing (`REJECTED_CLINICAL_SAFETY`). Its cytotoxic pro-apoptotic SHP-1/STAT3 mechanism (`IC50 = 0.5 uM`), multi-omics hepatotoxicity/ferroptosis/DNA-repair liabilities (`PMID:38395000`), withdrawn Phase 1 monotherapy (`NCT03443622`), and absent human PK preclude safe chronic or intermittent use.