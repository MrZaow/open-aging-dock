# Primary Audit: Ceritinib (`BROAD_01014`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens).

---

## 1. Compound & Computational Summary
- **Compound:** Ceritinib (Zykadia; `CHEMBL2403108`; PubChem CID `57379345`; CAS `1032900-25-6`; `Launched`)
- **Physicochemical Profile:** MW `558.1` g/mol, `XLogP = 6.4`, rotatable bonds `9`, `QED = 0.2789`
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3, `CHEMBL1741208`)
- **In Silico Docking & MD:** Consensus score `-9.86 kcal/mol` (`conf1: -9.761`, `conf2: -9.959`), `13` contacts (`3` polar) across `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, ILE574_A, LEU628_A, PHE575_A, PRO352_A, THR439_A`. MD classifies as `STABLE_BINDER` (`RMSD = 2.674 Å`, interaction energy `-39.16 kcal/mol`), with `max_tanimoto = 0.19` against known NLRP3 ligands.

---

## 2. PubMed Novelty & Mechanism Check
- **Already Published Functional Link (`PMID:29723525`):** In *Biochem Biophys Res Commun* (2018), ALK was shown to be required for NLRP3 inflammasome activation in macrophages; pharmacologic ALK inhibition with **ceritinib** blocked extracellular ATP-induced NLRP3 activation via upstream inhibition of ALK-mediated NF-κB priming and lipid peroxidation / NLRP3-NEK7 complex assembly.
- **Direct NLRP3 Binding Novelty:** No published literature demonstrates direct binding of ceritinib to NLRP3 (`CHEMBL1741208`) itself. Thus, while the direct NACHT-pocket binding hypothesis is computationally novel (`max_tanimoto = 0.19`), cellular NLRP3 suppression by ceritinib is already documented (`PMID:29723525`) and confounded by sub-nanomolar upstream ALK inhibition.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Ceritinib (`CHEMBL2403108`) is an ultra-potent ATP-competitive ALK tyrosine kinase inhibitor with major nanomolar kinase and cardiac ion-channel off-targets:
- **Primary target (ALK):** biochemical `IC50 = 0.2 nM` (cellular `IC50 ~ 20–40 nM`).
- **Metabolic/Growth kinase off-targets:** **InsR** (`IC50 ~ 7 nM`), **IGF-1R** (`IC50 ~ 8 nM`), and **STK22D** (`IC50 ~ 23 nM`), plus FAK1, RSK1/2, and ROS1 at higher concentrations.
- **Cardiac hERG liability:** patch-clamp `IC50 = 0.40–0.46 µM` (`400–460 nM`), overlapping clinically achievable total plasma concentrations.

---

## 4. Oral Bioavailability, Human PK & Dose Realism
- **Oral Absorption (`%F`) & Food Effect:** Absolute human oral bioavailability (`%F`) is not determined. Food markedly increases absorption (`NCT02299505` / ASCEND-8): **450 mg once daily with a low-fat/normal meal** achieves systemic exposure comparable to the legacy **750 mg fasted** dose while lowering GI toxicity.
- **Steady-State Clinical Exposure vs. Unbound Cmax:** Steady state is reached around day 15, with mean total `Cmax,ss` of `~971 ng/mL` (`750 mg` fasted) and `~987 ng/mL` (`450 mg` with food), corresponding to `~1.74–1.77 µM` total drug.
- **Protein Binding & Unbound Cmax:** Plasma protein binding is **97%** (`fu = 0.03`), yielding an unbound `Cmax,ss` of **`~52–53 nM` (`0.052–0.053 µM`)**.
- **PK/Affinity Mismatch:** Even assuming the predicted `-9.86 kcal/mol` affinity translated to ~50 nM target engagement on NLRP3, achieving that unbound plasma level requires full oncology dosing (`450 mg/day` with food), which causes severe multi-organ toxicity and completely saturates ALK (`0.2 nM`), InsR (`7 nM`), and IGF-1R (`8 nM`).

---

## 5. Clinical Safety & Regimen Classification
Ceritinib carries severe FDA label warnings incompatible with preventive or longevity repurposing:
1. **Hepatotoxicity / DILI:** ALT/AST elevations in `20–50%` of patients (Grade 3/4 `>5× ULN` in `1–2%`), with rare fatal acute hepatic failure.
2. **Interstitial Lung Disease (ILD) / Pneumonitis:** Severe, life-threatening, or fatal pneumonitis requiring permanent discontinuation.
3. **Cardiotoxicity:** QTc prolongation (`hERG IC50 = 0.40–0.46 µM`) and bradycardia.
4. **Endocrine/Metabolic & Pancreatic Toxicity:** Hyperglycemia (mechanistically linked to `7 nM` InsR / `8 nM` IGF-1R inhibition) and elevated amylase/lipase with fatal acute pancreatitis cases.
5. **Gastrointestinal Toxicity:** High rates of diarrhea, nausea, vomiting, and abdominal pain.

Consequently, ceritinib is classified as **`REJECTED_CLINICAL_SAFETY`**—neither chronic daily administration nor intermittent pulsing can be justified given the narrow/absent safety margin and severe off-target kinase/organ toxicities.

---

## 6. Lab & Commercial/OTC Access
- **CAS:** `1032900-25-6`
- **Availability:** Prescription-only specialty oncology medication (brand **Zykadia**); **not available OTC** and **no FDA-approved generic** exists (patent exclusivity into the 2030s). Available only from research chemical suppliers (e.g., MedChemExpress, Selleckchem) for *in vitro* mechanistic studies.