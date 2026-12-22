# Tier 1 Primary Audit: MK-0773 (`BROAD_02805`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing)*

---

## 1. Compound Identity & Commercial Status
- **Name / IDs:** MK-0773 (PF-05314882; BroadHub `BROAD_02805`; ChEMBL `CHEMBL3221237`; PubChem CID `11950726`)
- **CAS Number:** `606101-58-0` (verified in PubChem)
- **Physicochemical Profile:** `C27H34FN5O2`, MW `479.60 g/mol`, XLogP `4.1` (ChEMBL ALogP `4.13`), PSA `90.98 Å²`, HBD `2`, HBA `4`, rotatable bonds `3`, QED `0.6927`, 0 Lipinski violations.
- **Regulatory / OTC Availability:** Investigational 4-aza-steroid (`PMID:20356837`) that reached **Phase 2** (`NCT00529659`) and was subsequently discontinued after failing functional endpoints (`PMID:23732550`). It is **not approved** in any jurisdiction and has **no OTC availability** (research chemical supply only; monitored in anti-doping screens, `PMID:27419898`, `PMID:28137616`).

---

## 2. Target Novelty & Docking Assessment (ROCK2)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **Literature & Assay Novelty:** **Novel** for ROCK2—PubMed returns `0` publications linking MK-0773 to ROCK2, and ChEMBL (`CHEMBL3221237`) contains **zero** ROCK1/ROCK2 bioactivity records.
- **In Silico Pose:** Consensus score `-10.022 kcal/mol` (`conf1 = -10.001 kcal/mol`, `conf2 = -10.043 kcal/mol`), low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.1759`), `11` total contacts (`3` polar) spanning ATP-pocket/hinge residues (`ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU170_A, ILE98_A, LEU221_A, LYS121_A, MET169_A, MET172_A`). Molecular dynamics validation has not been performed (`md_verdict = null`).

---

## 3. ChEMBL Pharmacology & Endocrine Off-Target Liability
- **Primary Pharmacology (`CHEMBL1871`):** MK-0773 is a potent **Selective Androgen Receptor Modulator (SARM)** acting directly on the human **Androgen Receptor** (`CHEMBL1871`; `PMID:20356837`, `PMID:23732550`):
  - Human AR transactivation/modulation: **`EC50 = 0.65 nM`** (COS cells) and `EC50 = 144.0 nM` (CV1 cells, `CHEMBL3217624`).
  - Human AR radioligand binding: **`IC50 = 6.6 nM`** (`[3H]`-methyltrienolone displacement) and `IC50 = 196.0 nM` (`[3H]`-mibolerone displacement, `CHEMBL3217624`).
  - Preclinical ORX rat model (`CHEMBL376`): levator ani anabolic activity at `72–303 ng/mL` and prostate weight increase at `91–375 ng/mL`.
  - Other ChEMBL screens: inactive against human HDAC6 (`CHEMBL1865`, `-0.34%` to `-0.8%`) and SARS-CoV-2 3CLpro (`CHEMBL4523582`, `14.77%` at `20 µM`).
- **Selectivity Window Implication:** Because MK-0773 engages the human Androgen Receptor at **sub-nanomolar to single-digit nanomolar concentrations (`0.65–6.6 nM`)**, any systemic exposure intended to engage an unvalidated off-target such as ROCK2 would cause unavoidable **full-scale AR saturation and endocrine perturbation**.

---

## 4. Human Oral Bioavailability, PK & Cmax vs. Affinity
- **Clinical Dosing:** Orally bioavailable in humans; administered at **50 mg BID (100 mg/day)** for 6 months in Phase 2 (`NCT00529659`, `PMID:23732550`), with Phase 1 PK/safety trials completed in healthy postmenopausal women (`NCT01011725`, `n = 67`) and older men (`NCT01017458`, `n = 68`).
- **PK / Exposure Gap:** Exact human oral bioavailability (`%F`) and unbound plasma `Cmax` were not disclosed in `PMID:23732550` or on ClinicalTrials.gov (`NCT01011725` and `NCT01017458` have no posted results). Based on preclinical rat active plasma levels (`72–303 ng/mL` total, equivalent to `~150–632 nM` at MW `479.60`) and high lipophilicity (`XLogP = 4.1`), expected high plasma protein binding yields low-nanomolar unbound `Cmax` aligned with its `0.65–6.6 nM` AR potency rather than unverified micromolar/high-nanomolar kinase off-targets.

---

## 5. Clinical Safety & Toxicology (Disqualifying Findings)
Phase 2 trial **`NCT00529659`** (`MK-0773-005`, `n = 170` women aged ≥65 years with sarcopenia; `81` on MK-0773 50 mg BID vs `89` on placebo; `PMID:23732550`) directly tested the aging target population and revealed critical safety/efficacy liabilities:
1. **Drug-Induced Liver Injury (DILI) / Transaminitis Signal:**
   - **ALT increased:** `8/81 (9.9%)` on MK-0773 vs `1/89 (1.1%)` on placebo.
   - **AST increased:** `7/81 (8.6%)` on MK-0773 vs `1/89 (1.1%)` on placebo (plus `2/81` vs `1/89` coded as transaminases increased). Elevations resolved upon treatment discontinuation (`PMID:23732550`).
2. **Hematologic / Erythrocytosis Signal:**
   - **Haematocrit increased:** `8/81 (9.9%)` on MK-0773 vs `2/89 (2.2%)` on placebo; haemoglobin increased `3/81` vs `1/89`.
3. **Endocrine & Functional Failure:**
   - Serious adverse events occurred in `12/81 (14.8%)` vs `9/89 (10.1%)` placebo; AE withdrawals `8/81` vs `7/89`.
   - Despite increasing lean body mass (`p < 0.001`), MK-0773 **failed to improve muscle strength (`p = 0.269`) or physical performance** vs placebo (`PMID:23732550`).

**Conclusion:** Although MK-0773 is novel against ROCK2 (`O75116`), its sub-nanomolar Androgen Receptor agonism (`EC50 = 0.65 nM`, `CHEMBL1871`), ~10% Phase 2 incidence of hepatic transaminase and hematocrit elevations (`NCT00529659`), lack of functional efficacy, and discontinued non-approved status preclude both chronic daily and intermittent pulse repurposing (`REJECTED_CLINICAL_SAFETY`).