# Primary Audit: Setileuton (MK-0633 / CHEMBL2105653) on 15-PGDH (CHEMBL1293255)

## 1. Executive Verdict & Regimen Fit
- **Verdict**: `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification**: **`REJECTED_CLINICAL_SAFETY`** (unsuitable for chronic daily or intermittent geroprotective repurposing).
- **Summary**: Setileuton (MK-0633, CAS `910656-27-8`, PubChem CID `11856170`) is a novel computational hit against 15-PGDH (`consensus_kcal = -10.576`, MD `STABLE_BINDER` with mean RMSD `1.684 Å` and interaction energy `-31.64 kcal/mol`, `max_tanimoto = 0.1628`). However, its clinical development was terminated in Phase 2 after oral dosing (10–100 mg QD) caused **dose-dependent serum AST/ALT elevations (DILI signal)** and an unfavorable benefit-risk profile (`PMID:21945511`, `NCT00404313`). In addition, it carries potent primary 5-lipoxygenase inhibition (`IC50 = 65.0 nM`, `CHEMBL215`) and CYP-mediated oxidative 1,3,4-oxadiazole ring opening (`PMID:21325431`).

---

## 2. Novelty vs. Aging Target (15-PGDH / *HPGD*)
- **PubMed Novelty**: Zero publications link setileuton (`MK-0633`) to 15-PGDH (`CHEMBL1293255`, *HPGD*) inhibition or modulation.
- **Computational Binding Profile**:
  - Docking consensus: `-10.576 kcal/mol` (`conf1: -11.183 kcal/mol`, `conf2: -9.97 kcal/mol`), `18` contacts (`7` polar) across `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`.
  - Molecular dynamics: `STABLE_BINDER` (`md_rmsd_mean_A = 1.684 Å`, `md_interaction_kcal = -31.64 kcal/mol`).
  - Scaffold novelty: `max_tanimoto = 0.1628` (`QED = 0.3142`, MW `463.4`, XLogP `3.8`, `6` rotatable bonds).
- **Pathway Context**: Both 5-LO (leukotriene synthesis) and 15-PGDH (PGE2 inactivation) operate within arachidonic acid / eicosanoid signaling, but direct 15-PGDH engagement by setileuton has not been experimentally validated.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Known Target**: Potent, selective inhibitor of human **5-lipoxygenase (5-LO / ALOX5)** (`CHEMBL215`, `IC50 = 65.0 nM`, `pChEMBL = 7.19`), suppressing leukotriene B4 and cysteinyl leukotriene biosynthesis (`PMID:24900191`, `PMID:21945511`).
- **CYP Interactions (ChEMBL & Literature)**:
  - `CHEMBL3324` (Cytochrome P450 3A2): `Km = 2200.0 nM`
  - `CHEMBL2922` (Cytochrome P450 1A1): `Km = 6000.0 nM`
  - `PMID:21325431`: Undergoes cytochrome P450-mediated oxidative ring opening of the 1,3,4-oxadiazole moiety to metabolite M5 (+18 Da) in rat, dog, and human liver microsomes (major isoform CYP1A2 in rat), alongside slow chemical hydrolysis.

---

## 4. Oral Bioavailability, Human Clinical PK & Dose Realism
- **Oral Absorption (%F) & Preclinical PK**: Orally bioavailable in preclinical models (`PMID:24900191`, dog PK/PD; preclinical rat oral bioavailability ~`66%`, elimination half-life ~`3.3 h`). No phytosome/liposomal delivery workaround is needed for oral absorption, though first-pass hepatic CYP metabolism generates ring-opened metabolite M5 (`PMID:21325431`).
- **Human Clinical Doses**: Evaluated orally in Phase 2 at **10 mg, 50 mg, and 100 mg once daily (QD)** in chronic asthma (`NCT00404313`, `PMID:21945511`) and **100 mg/day** for 12 weeks in COPD (`NCT00418613`, `PMID:20970976`, N=266).
- **Unbound Plasma Cmax vs. Affinity**: Quantitative human unbound plasma Cmax values were not published in the indexed PubMed abstracts or ClinicalTrials.gov records (`NCT00646789`, `NCT00751413`, `NCT00768170` have no posted results). However, clinical 100 mg QD dosing achieved systemic exposures sufficient for pharmacodynamic efficacy in asthma (`FEV1` +0.20 L vs +0.13 L placebo, `p = 0.004`, `PMID:21945511`) consistent with potent 5-LO inhibition (`IC50 = 65.0 nM`), while simultaneously crossing the threshold for dose-dependent hepatocellular enzyme elevation.

---

## 5. Clinical Safety & Discontinuation Analysis
- **Hepatotoxicity / DILI (Primary Disqualifier)**: In the Phase 2 chronic asthma trial (`NCT00404313`, `PMID:21945511`), MK-0633 produced a **dose-dependent increase in elevated AST and ALT**. Following unblinding of the 6-week main period, the planned 18- and 34-week extension periods were terminated early, and Merck concluded the overall benefit-risk ratio did not support clinical utility. Hepatotoxicity is a recognized class liability of 5-LO inhibitors (e.g., zileuton).
- **Other Phase 2 Trials**: In COPD (`NCT00418613`, `PMID:20970976`), 100 mg over 12 weeks failed its primary `FEV1` endpoint (`p = 0.556`) though short-term tolerability was comparable to placebo. An atherosclerosis Phase 2 study (`NCT00421278`) was completed without advancing the compound.
- **hERG Liability**: Reduced hERG potassium channel affinity was specifically engineered during medicinal chemistry optimization (`PMID:24900191`).
- **Chronic vs. Intermittent Fit**: Given documented dose-dependent transaminase elevations at therapeutic oral doses (10–100 mg QD), metabolic ring-opening liability (`PMID:21325431`), and potent systemic 5-LO blockade (`IC50 = 65.0 nM`), setileuton is unsafe for geroprotective repurposing (`REJECTED_CLINICAL_SAFETY`).

---

## 6. CAS Verification & Commercial / OTC Access
- **CAS Number**: `910656-27-8` (PubChem CID `11856170`).
- **Regulatory / Market Status**: Discontinued investigational Phase 2 drug; **not FDA/EMA-approved**, **not available OTC**, and **not available as a generic medicine**.
- **Vendor Access**: Available strictly as a research chemical / tool compound from specialty biochemical suppliers (e.g., MedChemExpress, InvivoChem).