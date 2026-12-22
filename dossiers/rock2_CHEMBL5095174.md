# Tier 1 Primary Audit: Cedirogant (`CHEMBL5095174`) vs. ROCK2 (`CHEMBL2973`)

## Executive Summary & Regimen Classification
- **Verdict / Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(evaluated against `CHRONIC_DAILY_CANDIDATE`, `INTERMITTENT_PULSE_ONLY`, and `REJECTED_CLINICAL_SAFETY`)*
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)
- **Candidate:** Cedirogant (`ABBV-157`, `CHEMBL5095174`, PubChem CID `124123797`, CAS `2055496-11-0`)
- **Summary:** Cedirogant is a discontinued Phase 2 RORγt inverse agonist whose entire clinical program (`NCT05044234`, `NCT05376839`) was terminated by AbbVie following preclinical chronic toxicology findings (`PMID:38699939`). Coupled with potent RORγt immunosuppression (IL-17 blockade), significant CYP3A/CYP2C19 induction and BCRP/P-gp DDI liabilities (`PMID:42003086`, `PMID:39102854`), and zero biochemical evidence of ROCK2 inhibition, cedirogant is disqualified for both chronic daily and intermittent pulse longevity repurposing.

---

## 1. PubMed Novelty & Computational Docking Profile
- **PubMed Novelty:** **Novel computational hypothesis (0 literature hits).** PubMed searches confirm zero publications linking cedirogant (`ABBV-157`) to `ROCK2` (`O75116`) or aging/senescence/longevity.
- **Docking Metrics:** Consensus score `-10.127 kcal/mol` (`conf1`: `-9.996 kcal/mol`; `conf2`: `-10.258 kcal/mol`), `max_tanimoto = 0.2235`, `QED = 0.3743`, `16` total contacts (`1` polar) across `ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `ILE98_A`, `LEU123_A`, `LEU221_A`.
- **MD Status:** Not executed (`md_verdict: null`).

---

## 2. ChEMBL Pharmacology & Off-Target Liabilities
- **Primary Validated Target:** Nuclear receptor ROR-gamma / RORγt (`CHEMBL1741186`, `IC50 < 100.0 nM`). No bioactivity records exist for cedirogant against `ROCK2` (`CHEMBL2973`) in ChEMBL.
- **Recorded ChEMBL Off-Target:** Cytochrome P450 3A5 (`CHEMBL3019`, `IC50 = 206.0 nM`, `pChEMBL = 6.69`).
- **Clinical Enzyme & Transporter Interactions:**
  - **CYP Induction (`PMID:42003086`, `PMID:38231873`):** Once-daily 375 mg cedirogant causes moderate clinical induction of CYP3A (midazolam AUCinf ratio `0.370`) and CYP2C19 (omeprazole metabolite/parent AUC ratio `2.115`), weak induction of CYP2C9 (S-warfarin AUCinf ratio `0.788`), and CYP3A autoinduction.
  - **Transporter Inhibition (`PMID:39102854`):** Inhibits P-gp, BCRP, OATP1B1, and OATP1B3 in vitro; clinically increases rosuvastatin `Cmax` by `141%` and `AUCtau` by `55%` at 375 mg QD via BCRP/P-gp inhibition.
  - **On-Target Immunosuppression (`PMID:38699939`, `PMID:38410874`):** Potent dose-dependent suppression of IL-17A/F and Th17 signaling, which is undesirable for chronic geroprotection.

---

## 3. Human Oral Bioavailability, PK & Unbound Cmax vs. Affinity
- **Physicochemical Profile:** MW `547.8` Da, `XLogP = 6.1`, `5` rotatable bonds (`CID 124123797`).
- **Oral Bioavailability (`%F`) & PK (`PMID:38112262`, `PMID:38410874`, `PMID:38231873`):**
  - Orally bioavailable across single doses (20–750 mg) and multiple doses (75–375 mg QD) with minimal food effect (`Tmax = 2–5 h`; terminal `t1/2 = 16–28 h`, harmonic mean `19–25 h`; steady state by Day 12). Exact absolute `%F` is not disclosed in published abstracts; apparent clearance `CL/F = 24.5 L/day` and `V/F = 28.2 L` (`PMID:38231873`). Steady-state exposure is `38%–73%` higher in Japanese/Chinese vs. Western participants (`PMID:38410874`).
- **Total & Unbound `Cmax` vs. Predicted Affinity:**
  - At the Phase 2 top dose (`375 mg QD`), predicted Day 14 steady-state plasma `Cmax` in psoriasis patients is `11.8 mg/L` (`~21.5 uM`) and `Cavg` is `7.56 mg/L` (`~13.8 uM`) (`PMID:38231873`).
  - Exact human plasma protein binding (`fu`) is not publicly reported in the available clinical summaries. Given `XLogP = 6.1`, high protein binding is expected; furthermore, no experimental `ROCK2` `IC50`/`Ki` exists to establish a free `Cmax / Kd` margin, while `CYP3A5` (`IC50 = 206.0 nM`) and `RORγt` (`IC50 < 100.0 nM`) are strongly engaged at clinical doses.

---

## 4. Clinical Safety & Disqualification Rationale
- **Program Termination (`PMID:38699939`, `NCT05044234`, `NCT05376839`):** Both registered trials (`NCT05044234` Phase 2b psoriasis; `NCT05376839` Phase 1 hepatic impairment) were **TERMINATED**, and AbbVie discontinued cedirogant development due to **preclinical chronic toxicology findings** (only 47 of 156 enrolled psoriasis patients completed `NCT05044234`).
- **Class Safety Liabilities (`PMID:34192992`):** Oral RORγt inverse agonists as a class have suffered high attrition from preclinical thymic lymphomas (e.g., BMS-986251) and clinical hepatotoxicity/transaminase elevations (e.g., VTP-43742).
- **Regimen Fit Decision:** **`REJECTED_CLINICAL_SAFETY`** — Unacceptable risk due to clinical termination for chronic preclinical toxicity, off-target CYP3A/CYP2C19/BCRP DDI liabilities, and unverified ROCK2 activity. Neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is justifiable.

---

## 5. CAS Verification & Commercial Availability
- **CAS Number:** `2055496-11-0` (verified via PubChem CID `124123797`).
- **Commercial / OTC Status:** Discontinued investigational drug; **not FDA/EMA-approved and not available OTC**. Only accessible as a non-clinical research reagent.