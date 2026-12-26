# Primary Scientific Audit: Etrasimod (`BROAD_01725`) for ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing).
- **Rationale:** Etrasimod (`CHEMBL3358920`, CAS `1206123-37-6`) is an FDA-approved (2023, *Velsipity*, prescription-only; **not OTC**) selective sphingosine-1-phosphate (S1P) receptor modulator for ulcerative colitis. Against **Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`, UniProt `O75116`)**, etrasimod has **zero prior literature or ChEMBL biochemical evidence** and exhibits unstable binding in molecular dynamics (`MARGINAL_BINDER`, mean ligand `RMSD = 3.483 Å`). At the approved 2 mg/day oral dose, unbound human plasma $C_{\max,u}$ (~`5.2 nM`) is ~8-fold below the nominal docking-implied $K_d$ (~`41 nM`) yet already saturates on-target **S1PR1** (`EC50 = 1.88–6.1 nM`), inducing **systemic lymphopenia** (30–40% of baseline), **bradyarrhythmia/AV block** (`IKACh EC50 = 29.9 nM`), **macular edema**, **DILI/transaminase elevations**, **PML class risk**, and **mouse hemangiosarcoma**.

---

## 2. Structural & Novelty Assessment on ROCK2 (`CHEMBL2973` / `O75116`)
- **Literature & Assay Novelty:** PubMed queries for `etrasimod AND (ROCK2 OR ROCK OR "Rho kinase")` returned **0 hits**, and `CHEMBL3358920` has **no recorded ROCK2 bioactivity** in ChEMBL.
- **In Silico Docking vs. MD Stability:**
  - Consensus docking score: `-10.082 kcal/mol` (`conf1: -10.083 kcal/mol`, `conf2: -10.081 kcal/mol`; nominal $\Delta G \to K_d \approx 41\text{ nM}$), `max_tanimoto = 0.1837` (novel scaffold vs. known ROCK2 ligands), `QED = 0.422`.
  - Pocket interactions: `16` total contacts (`2` polar) across `ILE98_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, LEU123_A, GLU140_A, ASP218_A, ALA231_A, ASP232_A`.
  - **MD Disqualifier:** Evaluated as **`MARGINAL_BINDER`** with ligand `RMSD = 3.483 Å` (`md_interaction_kcal = -39.44 kcal/mol`), indicating poor pocket retention.

---

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL3358920` / `CHEMBL3352115`)
Data curated from `CHEMBL3352115` (`PMID:25516790`) and FDA pharmacology reviews demonstrate nanomolar S1P receptor potency and cardiac potassium-channel liability:
- **Primary Pharmacology (On-Target Immunosuppression):**
  - **S1PR1 (`CHEMBL4333`):** Full agonist / functional antagonist, human `EC50 = 6.1 nM` (`Emax = 110%`), `IC50 = 1.88 nM` (beta-arrestin/cAMP assays).
  - **S1PR5 (`CHEMBL2274`):** Partial agonist, `EC50 = 24.4 nM` (`Emax = 73%`).
  - **S1PR4 (`CHEMBL3230`):** Partial agonist, `EC50 = 147.0 nM` (`Emax = 63%`).
  - **S1PR2 (`CHEMBL2955`) & S1PR3 (`CHEMBL3892`):** Inactive (`EC50 > 10,000 nM`).
- **Off-Target & ADME Panel:**
  - **Atrial Inward Rectifier K+ Channel (`CHEMBL612545`, IKACh):** `EC50 = 29.9 nM` (mechanistic driver of first-dose bradycardia/AV conduction delay via S1PR1).
  - **hERG (`CHEMBL240`):** `IC50 > 30,000 nM` (`>30 µM`) in patch-clamp and `[3H]astemizole` displacement assays (GLP hERG showed slight current potentiation at 1–3 µM rather than block).
  - **Adenosine A3 Receptor (`CHEMBL256`):** `IC50 = 3,300 nM` (`3.3 µM`).
  - **CYP450 Panel (`CYP1A2` `CHEMBL3356`, `CYP2C9` `CHEMBL3397`, `CYP2C19` `CHEMBL3622`, `CYP2D6` `CHEMBL289`, `CYP3A4` `CHEMBL340`):** `IC50 > 50,000 nM` (`>50 µM`).

---

## 4. Human Pharmacokinetics, Bioavailability & Exposure Margin
- **Physicochemistry & Identifiers:** PubChem CID `44623998`, CAS `1206123-37-6`, salt `CHEMBL3989933` (etrasimod arginine), MW `457.5 g/mol`, `XLogP = 6.4`, rotatable bonds `6`.
- **Oral Bioavailability (`%F`):** Formal absolute human `%F` has not been conclusively determined in FDA/EMA reviews, though mass-balance studies (`PMID:37132407`) confirm extensive oral absorption (`Tmax` median `4 h`, range `2–8 h`, no significant food effect). Preclinical `%F` (`CHEMBL3352115`): `100.0%` (mouse), `73.2%` (dog), `54.0%` (rat), `43.8%` (rhesus monkey).
- **Clinical Dose vs. Unbound Plasma $C_{\max,u}$:**
  - At the FDA-approved **2 mg once-daily** dose, steady-state total plasma $C_{\max} = 113 \pm 27.5\text{ ng/mL}$ ($\approx 247\text{ nM}$).
  - Human plasma protein binding is **`97.9%`** (FDA label; `97.8–98.0%` in ChEMBL), yielding $f_u \approx 0.021$ and **unbound $C_{\max,u} \approx 5.2\text{ nM}$**.
  - **Margin Failure:** $C_{\max,u}$ (`5.2 nM`) is ~8-fold below the nominal ROCK2 docking-predicted $K_d$ (`~41 nM`) and cannot be escalated without exacerbating potent S1PR1-mediated lymphocyte depletion (`EC50 = 1.88–6.1 nM`).

---

## 5. Clinical Safety & Regulatory Warnings
Etrasimod has been evaluated across multiple trials (`NCT04176588`, `NCT06140290`, `NCT06398626`; terminated skin/PG trials `NCT03139032`, `NCT03072953`) and recent safety reviews (`PMID:42974846`, `PMID:42965874`, `PMID:43224954`). Its FDA prescribing information carries major contraindications and warnings incompatible with preventive aging repurposing:
1. **Severe Lymphopenia & Opportunistic Infections / PML:** Predictably lowers peripheral lymphocytes to ~30–40% of baseline; carries a class warning for **Progressive Multifocal Leukoencephalopathy (PML)**, cryptococcal meningitis, and herpes viral reactivation.
2. **Bradyarrhythmia & AV Conduction Delays:** Transient heart-rate lowering and AV block at initiation (`IKACh EC50 = 29.9 nM`), contraindicating patients with recent cardiac events, Mobitz type II/third-degree AV block, or sick sinus syndrome.
3. **Macular Edema, Hepatotoxicity (DILI) & PRES:** Requires baseline/follow-up ophthalmic exams, liver transaminase monitoring, and blood pressure surveillance; risk of Posterior Reversible Encephalopathy Syndrome (PRES) and cutaneous malignancies.
4. **Preclinical Carcinogenicity & Embryo-Fetal Toxicity:** 104-week oral mouse carcinogenicity study showed increased **hemangioma and hemangiosarcoma** at 6 and 20 mg/kg/day (`42–121×` human AUC; NOEL `19×` AUC). Contraindicated in pregnancy due to teratogenicity.

**Conclusion:** Etrasimod is **rejected on clinical safety** (`REJECTED_CLINICAL_SAFETY`). Its primary nanomolar S1PR1 immunosuppression and multi-organ toxicities preclude both chronic daily and intermittent pulse dosing for an unvalidated `MARGINAL_BINDER` ROCK2 hit.