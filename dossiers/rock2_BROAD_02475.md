# Tier 1 Primary Audit: Leniolisib (`BROAD_02475`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict & Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (Regimen fit: **`REJECTED_CLINICAL_SAFETY`** — unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)

## 1. Compound Identity, CAS & Commercial Availability
- **Preferred Name / Codes:** Leniolisib (`CDZ173`, brand name **Joenja**); ChEMBL `CHEMBL3643413` (free base), `CHEMBL3989909` (leniolisib phosphate); PubChem `CID:57495353` (`MW = 450.5 g/mol`, `XLogP = 2.5`, 5 rotatable bonds).
- **Verified CAS Numbers:** `1354690-24-6` (leniolisib free base) and `2987586-16-1` (leniolisib phosphate).
- **Commercial / Regulatory Status:** FDA-approved **prescription-only orphan drug** (`max_phase = 4.0`) indicated for Activated PI3Kδ Syndrome (APDS) in adults and pediatric patients (`NCT02435173`, `NCT05438407`, `NCT06990529`; `PMID:28972011`, `PMID:37797893`, `PMID:42873197`, `PMID:42656726`). **Not available OTC.**

## 2. Target Validation & PubMed / ChEMBL Evidence Against ROCK2
- **Target:** Human Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, **UniProt `O75116`**).
- **In Silico Screen:** Consensus docking `-9.831 kcal/mol` (`conf1 = -9.842`, `conf2 = -9.82`), `20` contacts (`5` polar; `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `ALA119_A`, `GLU170_A`, `ASP218_A`, `ASP232_A`), `QED = 0.7501`, `max_tanimoto = 0.2222`, and MD `STABLE_BINDER` (`RMSD = 1.545 Å`, interaction `-33.73 kcal/mol`).
- **PubMed Novelty:** `0` PubMed records link leniolisib to ROCK2 or Rho-associated kinase. The `5` PubMed hits for leniolisib with aging/senescence (`PMID:28972011`, `PMID:30116245`, `PMID:37797893`, `PMID:39644063`, `PMID:39899769`) exclusively study **PI3Kδ** immune dysregulation / T-cell senescence in APDS, not ROCK2.
- **Direct Biochemical Falsification in ChEMBL:** Leniolisib (`CHEMBL3643413`) was already screened directly against human **ROCK2 (`CHEMBL2973`)** in ChEMBL assay `CHEMBL5474476` (document `CHEMBL5465560`, 33PanQinase Activity Assay at 1 µM ATP, linked to the Novartis discovery selectivity panel `PMID:28947947`) and proved **inactive (`IC50 > 10,000 nM` / `> 10 µM`)**. Therefore, the docking/MD prediction is an empirical false positive for catalytic ROCK2 inhibition.

## 3. ChEMBL Pharmacology & Off-Target Liability
Leniolisib is a potent, selective **PI3Kδ (`CHEMBL3130`)** inhibitor (`PMID:28947947`, `PMID:43207619`):
- **PI3Kδ (`CHEMBL3130`):** `IC50 = 11 nM` (ChEMBL range `11–23 nM`)
- **PI3Kα (`CHEMBL4005`):** `IC50 = 244–262 nM` (~22–25× selective vs. PI3Kδ)
- **PI3Kβ (`CHEMBL3145`):** `IC50 = 424 nM` (~38× selective)
- **DNA-PK (`CHEMBL3142`):** `IC50 = 880 nM`
- **PI3Kγ (`CHEMBL3267`):** `IC50 = 2,230 nM` (`> 7,400 nM` in orthogonal assay)
- **mTOR (`CHEMBL2842`) / p53 (`CHEMBL4096`):** `IC50 > 9,100 nM` / `> 3,000 nM`
- **ROCK2 (`CHEMBL2973`):** **`IC50 > 10,000 nM`** (inactive)

## 4. Human Oral Bioavailability (%F), PK & Unbound Cmax vs. Affinity
- **Oral %F & Metabolism:** Formal human absolute `%F` is not numerically reported on the FDA Joenja label (classified as BCS Class 2 with high permeability; preclinical ChEMBL `%F` is `86%` in rat, `58%` in dog, and `13%` in cynomolgus monkey). Absorption is rapid (`Tmax ≈ 1 h`, no clinically meaningful food effect), `Vd/F = 28.5 L`, terminal `t1/2 ≈ 10 h` (effective `t1/2 ≈ 7 h`), with ~60% hepatic metabolism dominated by CYP3A4 (`94.5–95.4%` of primary oxidative clearance; excretion `67.0%` feces, `25.5%` urine).
- **Human Unbound Cmax vs. Potency:** At the maximum approved dose of **70 mg BID**, steady-state total `Cmax,ss = 3,790 ng/mL` (`8.41 µM` at MW `450.5`). With **94.5% plasma protein binding** (`fu = 0.055`; ChEMBL PPB `94.0%`), unbound **`Cmax,u ≈ 463 nM` (`0.46 µM`)** (rising to `4,738 ng/mL`, `Cmax,u ≈ 0.58 µM`, with strong CYP3A4 inhibitors).
  - **ROCK2 (`CHEMBL2973`):** `Cmax,u` (`~0.46 µM`) is **>21-fold below** the empirical `IC50 > 10,000 nM` (`> 10 µM`)—zero meaningful ROCK2 engagement is achievable even at supratherapeutic doses (`400 mg` single-dose `Cmax = 14,300 ng/mL`, `Cmax,u ≈ 1.75 µM`).
  - **PI3Kδ (`CHEMBL3130`):** `Cmax,u` (`~463 nM`) exceeds PI3Kδ `IC50` (`11 nM`) by **~42-fold** and also exceeds PI3Kα `IC50` (`244 nM`), driving full systemic PI3Kδ pathway blockade.

## 5. Clinical Safety Profile
- **Immunosuppression & Vaccine Interference:** Therapeutic PI3Kδ inhibition impairs B/T-cell signaling, reduces efficacy of live attenuated vaccines (FDA Warning & Precaution), and requires clinical monitoring for lymphoproliferative/immune-surveillance complications in non-APDS contexts.
- **Embryo-Fetal & Hypersensitivity Risks:** FDA Joenja label carries Warnings & Precautions for **embryo-fetal toxicity** (teratogenic/fetal harm in animal studies; pregnancy verification and contraception required during dosing and for 1 week post-dose) and postmarketing **hypersensitivity/anaphylaxis**. Common AEs (>10%) include headache, sinusitis, weight gain, and atopic dermatitis/eczema.
- **hERG / Cardiovascular & DILI:** Nonclinical HEK293 **hERG `IC50 = 11.9 µM`** (20–27× margin over `Cmax,u`; ChEMBL `CHEMBL240` `IC50 > 30,000 nM`). No clinically significant QTc prolongation occurred in humans up to `400 mg` single dose, though QT changes appeared in cynomolgus monkeys at `150 mg/kg/day`. No clear acute DILI signal in FDA/LiverTox reviews, though moderate-to-severe hepatic impairment is avoided due to 60% CYP3A4 clearance.

## 6. Conclusion
Despite favorable docking (`-9.831 kcal/mol`) and MD (`1.545 Å`), leniolisib is **experimentally inactive on ROCK2 (`IC50 > 10,000 nM`, `CHEMBL5474476`)**, cannot reach micromolar ROCK2 concentrations in humans (`Cmax,u ≈ 463 nM` at 70 mg BID), and causes potent **PI3Kδ immunosuppression (`IC50 = 11 nM`)** alongside embryo-fetal toxicity. Classified as **`REJECTED_CLINICAL_SAFETY`**.