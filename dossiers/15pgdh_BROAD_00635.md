## Executive Summary
**Benperidol** (`BROAD_00635`, `CHEMBL297302`, PubChem CID `16363`, CAS `2062-84-2`) is a high-potency first-generation butyrophenone antipsychotic launched in Europe since 1966 (`PMID:15846648`). Although consensus docking predicts favorable binding to **15-PGDH** (`CHEMBL1293255`, UniProt `P15428`) at `-9.914 kcal/mol` (`conf1 = -9.807 kcal/mol`, `conf2 = -10.021 kcal/mol`, `16` contacts, `3` polar interactions across `ALA140_A`, `ASN95_A`, `GLN147_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`) with no prior literature link (`max_tanimoto = 0.1923`), benperidol is **REJECTED_CLINICAL_SAFETY** due to extreme picomolar dopamine D2 antagonism (`Ki = 0.027 nM`), potent hERG blockade (`IC50 = 3.37 nM`, `PMID:17982510`), severe extrapyramidal/neuroleptic toxicity, and an untenable therapeutic window for aging-related 15-PGDH inhibition.

---

## 1. PubMed Novelty & Target Alignment
- **15-PGDH Novelty:** Zero publications in PubMed link benperidol to 15-hydroxyprostaglandin dehydrogenase (`HPGD` / `15-PGDH`, `CHEMBL1293255`, UniProt `P15428`), confirming that the computational hit is literature-novel (`pubmed_novelty: []`).
- **Known Pharmacology (`CHEMBL297302`):** Benperidol is an ultra-potent central dopamine receptor antagonist with primary efficacy driven by `CHEMBL217` (D2 receptor, `Ki = 0.027 nM`; `AC50 = 7.7 nM`), `CHEMBL219` (D4, `Ki = 0.066 nM`), `CHEMBL234` (D3, `Ki = 0.29 nM`), and `CHEMBL224` (5-HT2A, `Ki = 1.2 nM`).
- **Clinical Trial Landscape:** Pre-fetched ClinicalTrials.gov records (`4` studies: `NCT02435095`, `NCT02307396`, `NCT02374567`, `NCT01323205`) and PubMed records (`PMID:29078760`, `PMID:27241797`, `PMID:26066863`, `PMID:18355689`, `PMID:18071701`) relate exclusively to schizophrenia, D2 receptor PET imaging, or psychiatric pharmacovigilance, with no geroscience or 15-PGDH modulation data.

---

## 2. Oral Bioavailability, Metabolism & Clinical PK Realism
- **Human Oral Bioavailability (`%F`) & First-Pass Metabolism (`PMID:7701049`):** In a 13-patient crossover PK study at a single `6 mg` dose, oral absolute bioavailability was moderate due to hepatic first-pass metabolism: **`40.2%` for tablets** and **`48.6%` for oral liquid** (`CYP3A4` microsomal `t1/2 = 0.055 h`, `CYP2D6` `t1/2 = 0.173 h`, liver microsome `CL = 42.0 mL/min/g` in ChEMBL).
- **Clinical Exposure vs. Predicted Affinity:** At `6 mg` oral dosing (`MW = 381.4 g/mol`), geometric mean total plasma `Cmax` was **`7.3 ng/mL` (`~19.1 nM`)** for tablets (`tmax = 2.7 h`, `t1/2 = 4.7 h`) and **`10.2 ng/mL` (`~26.7 nM`)** for liquid (`tmax = 1.0 h`, `t1/2 = 5.5 h`), with large intersubject variability and `Vd = 4.21 L/kg`. With an estimated human plasma unbound fraction `fu ~ 16%` (DrugCentral), unbound `Cmax` is **`~3.1–4.3 nM`**.
- **Selectivity Gap:** Free clinical `Cmax` (`3.1–4.3 nM`) already exceeds D2 `Ki` (`0.027 nM`) by >110-fold and overlaps hERG `IC50` (`3.37 nM`). Achieving the higher micromolar/high-nanomolar concentrations typically needed for unoptimized 15-PGDH inhibition (docking `-9.914 kcal/mol` corresponds to ~50 nM only under idealized assumptions) is clinically impossible without severe CNS and cardiac toxicity.

---

## 3. Regimen & Clinical Safety Fit (`REJECTED_CLINICAL_SAFETY`)
- **Cardiotoxicity / hERG Blockade:** Whole-cell patch-clamp profiling in HEK293 cells established benperidol as the most potent hERG (`CHEMBL240`) blocker among evaluated antipsychotics with **`IC50 = 3.37 nM`** (`PMID:17982510`; ChEMBL `AC50 = 110.0 nM`). Although one IV acute-sedation study reported less QTc prolongation than IV haloperidol (`p = 0.049`, `PMID:28791627`), nanomolar hERG blockade remains a critical arrhythmia liability.
- **Neurological & Systemic Toxicity:** As the highest-potency D2 butyrophenone (`PMID:15846648`), benperidol carries a very high risk of acute **extrapyramidal symptoms (EPS)** (dystonia, akathisia, parkinsonism), irreversible **tardive dyskinesia** with chronic dosing, and potentially fatal **neuroleptic malignant syndrome (NMS)** (hyperthermia, rigidity, rhabdomyolysis). `ChEMBL` lists `black_box_warning = 0` and `withdrawn_flag = False` (reflecting older European regulatory status rather than US FDA approval), but clinical safety precludes both chronic daily and intermittent pulse repurposing.
- **Classification:** **`REJECTED_CLINICAL_SAFETY`**.

---

## 4. Lab & OTC Access
- **Identifiers & Properties:** CAS `2062-84-2` (also `983-42-6` in PubChem), PubChem CID `16363`, `XLogP = 3.7`, `6` rotatable bonds, `QED = 0.6615`.
- **Availability:** **Not available OTC** and not FDA-approved in the US; dispensed strictly as a prescription antipsychotic in select European countries (e.g., Germany, Belgium, UK, Italy, Netherlands; `PMID:15846648`). Available from specialty chemical vendors only for controlled laboratory research.