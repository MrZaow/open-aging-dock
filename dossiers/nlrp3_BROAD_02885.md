# Primary Audit Dossier: Motesanib (AMG 706) vs. NLRP3 (`CHEMBL1741208`)

**Task Key:** `primary_audit:nlrp3_BROAD_02885`  
**Audit Verdict:** **`REJECTED_CLINICAL_SAFETY`**  
**Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)  
**Audited Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3; UniProt `Q96P20`, HGNC:16400, `CHEMBL1741208`)  
**Compound:** Motesanib (`BROAD_02885`, AMG 706; free base `CHEMBL572881`, PubChem `CID:11667893`; clinical diphosphate salt `CHEMBL2107357`)

---

## 1. Executive Summary

Motesanib (AMG 706) is an **abandoned, unapproved Phase 3 oral multi-targeted angiokinase inhibitor** (`VEGFR1/2/3`, `PDGFRα/β`, `c-KIT`, `CSF1R`, `RET`, `EGFR`) originally developed by Amgen and later Takeda. Although virtual screening flagged motesanib as a structurally novel candidate against the NLRP3 NACHT domain (`consensus = -9.429 kcal/mol`, `max_tanimoto = 0.2162`), **molecular dynamics (`RMSD = 3.272 Å`, `E_int = -29.78 kcal/mol`) classifies it as only a `MARGINAL_BINDER`**, **zero experimental NLRP3 binding/functional data exist**, and its **human clinical safety profile is unequivocally disqualifying for any geroscience or chronic/intermittent anti-inflammasome indication**. Two Phase 3 NSCLC trials (`NCT00460317`, `NCT02629848`) were terminated after failing efficacy and demonstrating fatal hemoptysis/early mortality, excess Grade ≥3/5 toxicity, and widespread biliary morbidity. Across trials, motesanib produces severe on-target angiokinase toxicities (hypertension, hemorrhage, thromboembolism, GI perforation, hypothyroidism), distinctive gallbladder toxicity (biliary sludge 27–39%, cholecystitis/cholecystectomy), transaminase/bilirubin elevations, QTc prolongation SAE, and potent cardiac `CYP2J2` inhibition (`Ki = 15.4 nM`). Even intermittent pulse dosing (`5-on/2-off`, `14-on/7-off`) failed to eliminate biliary toxicity or mortality risk.

---

## 2. Chemical Identity, Physicochemistry & Commercial Access

| Property | Free Base (`CHEMBL572881`) | Clinical Salt (`CHEMBL2107357`) | Source / Verification |
| :--- | :--- | :--- | :--- |
| **INN / USAN / Code** | Motesanib / AMG 706 / AMG-706 | Motesanib diphosphate (JAN: phosphate) | ChEMBL, NCI EVS |
| **CAS Number** | **`453562-69-1`** | **`857876-30-3`** | NCI EVS (`C71896`, `C48374`), PubChem |
| **FDA UNII / IDs** | `U1JK633AYI`; `CHEBI:51098`; `DTXSID10196488` | `T6Q3060U91` | FDA GSRS, NCI EVS, PubChem |
| **Canonical SMILES** | `CC1(C)CNc2cc(NC(=O)c3cccnc3NCc3ccncc3)ccc21` | Diphosphate (salt factor `1.525×`) | Task, ChEMBL, PubChem |
| **InChIKey** | `RAHBGWKEPAQNFF-UHFFFAOYSA-N` | — | ChEMBL, PubChem |
| **Formula / MW** | `C22H23N5O` / **`373.46 g/mol`** | `C22H29N5O9P2` / **`569.45 g/mol`** | ChEMBL |
| **Lipophilicity / TPSA** | `aLogP = 4.04` (`XLogP = 3.9`), `TPSA = 78.94 Å²` | — | ChEMBL, PubChem |
| **HBD / HBA / RTB / Ro5** | `3` / `5` / `5` / `0` violations; `QED = 0.63` | — | ChEMBL |
| **Regulatory / OTC Status** | **Not approved** (FDA Drugs@FDA: 404; `first_approval = null`; RxNorm: none) | Abandoned post-Phase 3 | openFDA, ChEMBL, CT.gov |
| **Commercial Access** | Research chemical only (PubChem synonyms: `HY-10228`, `s5793`, `NSC-800801`, `MFCD10567689`, `HMS3244B09`); **NOT OTC / NOT cheap generic** | Investigational only | PubChem `CID:11667893` |

---

## 3. Target Novelty, Structural Assessment & Kinome Polypharmacology

### 3.1 Literature & Database Novelty Check
* **PubMed / EuropePMC:** **`0` hits** in PubMed `[tiab]` and **`0` hits** in EuropePMC `TITLE_ABS` for `(motesanib OR "AMG 706" OR AMG706) AND (NLRP3 OR inflammasome OR pyroptosis OR "IL-1beta" OR "caspase-1")`.
* **ChEMBL Target Evidence:** **`0` direct NLRP3 (`CHEMBL1741208`) assays** out of **1,730** total `CHEMBL572881` activity records (plus 21 records for `CHEMBL2107357`).
* **Aging / Senescence Check:** Only 1 EuropePMC `TITLE_ABS` hit (`PMID:37251343`, Huang et al. 2023, *Front Pharmacol*)—strictly an *in silico* TCGA/GDSC correlation predicting `AMG.706` sensitivity in a triple-negative breast cancer SASP-gene subtype; **zero experimental longevity, senolytic, or inflammaging efficacy data**.
* **Licensing Kinase (`NEK7`) Inactive:** In two independent kinome panels (`CHEMBL1150977`, `PMID:18183025`; `CHEMBL1908390`, `PMID:22037378`) and kinobeads (`CHEMBL3991601`, `PMID:29191878`), motesanib showed **no binding to NEK7 (`CHEMBL4849`, `Kd > 10,000 nM` / `> 30,000 nM`)**.

### 3.2 Docking & MD Context vs. Reference NLRP3 Inhibitors
* **Predicted Pose:** Docked contacts (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, MET408_A, MET661_A, PHE575_A, THR439_A, TYR443_A`; `12` contacts, `3` polar) occupy the inter-subdomain NACHT allosteric pocket defined by the crystal structure of inactive NLRP3 (`PDB:7ALV`, `2.835 Å`, `PMID:34687713`; active disc `PDB:8EJ4`, `3.4 Å`, `PMID:36442502`).
* **MD Stability Deficit:** Despite strong static docking scores (`conf1 = -9.224`, `conf2 = -9.634`, `consensus = -9.429 kcal/mol`), MD yielded **`MARGINAL_BINDER`** (`RMSD_mean = 3.272 Å`, `E_int = -29.78 kcal/mol`), indicative of weak/unstable pocket retention relative to canonical sulfonylurea inhibitors (e.g., **MCC950**, `CHEMBL3183703`, human MDM/THP-1 `IC50 = 5.0–8.1 nM`, SPR `Kd = 38 nM`, human whole blood `IC50 = 1,300 nM`; or **NT-0796**, `CHEMBL5409389`, human PBMC `IC50 = 0.32 nM`).
* **SAR / Polypharmacology Confounder:** Motesanib is a **Type II-like nicotinamide-indoline ATP-site kinase inhibitor** with single-digit nanomolar potency across angiogenic, myeloid, and stromal RTKs—meaning any cell-based anti-inflammatory readout would be heavily confounded by **`CSF1R` (`Kd = 5.6 nM`)**, **`LYN` (`160 nM`)**, **`TAK1` (`1,300 nM`)**, and vascular/cytotoxic effects rather than clean NLRP3 engagement.

### 3.3 Quantitative Target Potency Profile (ChEMBL & Literature)

| Target (Gene / ChEMBL ID) | Assay / Metric | Potency (nM) | pChEMBL | Primary Citation |
| :--- | :--- | :---: | :---: | :--- |
| **c-KIT L576P** (`CHEMBL1936`) | Kinase domain `Kd` | **1.3** | 8.89 | `CHEMBL1908390` (`PMID:22037378`) |
| **VEGFR1 / FLT1** (`CHEMBL1868`) | Biochemical `IC50` / `Kd` | **2.0 / 12.0** | 8.70 / 7.92 | `PMID:16951187`; `PMID:18183025` |
| **VEGFR2 / KDR** (`CHEMBL279`) | Biochemical `IC50` / `Kd` | **3.0 / 26.0** | 8.52 / 7.58 | `PMID:16951187`; `PMID:18183025` |
| **c-KIT WT** (`CHEMBL1936`) | `Kd` / HTRF `IC50` | **3.7 / 8.0** | 8.43 / 8.10 | `PMID:18183025`; `PMID:16951187` |
| **CSF1R / FMS** (`CHEMBL1844`) | Kinase domain `Kd` | **5.6** | 8.25 | `CHEMBL1150977` (`PMID:18183025`) |
| **VEGFR3 / FLT4** (`CHEMBL1955`) | Biochemical `IC50` / `Kd` | **6.0 / 9.7** | 8.22 / 8.01 | `PMID:16951187`; `PMID:18183025` |
| **ZAK / MAP3K20** (`CHEMBL3886`) | Kinase domain `Kd` | **8.0** | 8.10 | `CHEMBL1150977` (`PMID:18183025`) |
| **PDGFRβ** (`CHEMBL1913`) / **PDGFRα** (`CHEMBL2007`) | Kinase domain `Kd` | **9.1 / 10.0** | 8.04 / 8.00 | `CHEMBL1150977` (`PMID:18183025`) |
| **RET WT** (`CHEMBL2041`) | `Kd` / biochem `IC50` / cell `IC50` | **14 / 59 / 66** | 7.85 / 7.23 / 7.18 | `PMID:18183025`; `PMID:16951187` |
| **EGFR** (`CHEMBL203`) | Kinase domain `Kd` | **15.0** | 7.82 | `CHEMBL1150977` (`PMID:18183025`) |
| **CYP2J2** (cardiac/renal) | Competitive `Ki` (astemizole) | **15.4** | — | Kojima et al. 2022 (`PMID:36251932`) |
| **FLT3 K663Q** (`CHEMBL1974`) | Kinase domain `Kd` | **54.0** | 7.27 | `CHEMBL1908390` (`PMID:22037378`) |
| **FRK / LYN / DDR1 / BRAF-V600E / LCK** | Kinase domain `Kd` | **99 / 160 / 260 / 280 / 360** | 7.00–6.44 | `CHEMBL1150977` (`PMID:18183025`) |
| **RAF1 / TAK1 (`MAP3K7`)** | Kinase domain `Kd` | **880 / 1,300** | 6.06 / 5.89 | `PMID:18183025`; `PMID:22037378` |
| **NEK7** (`CHEMBL4849`) | Kinase domain `Kd` | **>10,000 (>30,000)** | — | `PMID:18183025`; `PMID:29191878` |
| **NLRP3** (`CHEMBL1741208`) | All assays | **No data (0 assays)** | — | ChEMBL query (verified) |

*(Note: c-KIT primary GIST mutants in CHO cells inhibited at `IC50 = 1–18 nM`, secondary V654A/T670I/Y823D at `64–277 nM`, D816V `Kd = 410 nM` / cell `IC50 > 3,000 nM`, `PMID:20633291`; RET V804L/M `Kd > 10,000 nM`.)*

---

## 4. Human Oral Pharmacokinetics, ADME & Free-Concentration Math

### 4.1 Verified PK & ADME Parameters (Oral MTD = `125 mg QD` as diphosphate)

| Parameter | Value / Finding | Source / Status |
| :--- | :--- | :--- |
| **Clinical Dose / MTD** | **`125 mg PO QD` continuous** (monotherapy & chemo; `75 mg BID` discontinued for cholecystitis/mortality) | `PMID:17557949`, `PMID:20028752`, `PMID:21321086` |
| **Absorption & Dose Proportionality** | Orally absorbed; **dose-proportional (`50–175 mg QD`)**, **no accumulation** on repeat dosing; **food affects absorption** | `PMID:17557949`, `PMID:27137719` (n=451, 8 trials) |
| **Oral Bioavailability (`%F`)** | Orally bioavailable qualitatively (`PMID:16951187`); exact human absolute `%F` **not published in open-access abstracts/labels** | No FDA/EMA label; `NCT01386866` (`[14C]` AME) lacks posted results |
| **Rat Oral Exposure (Reference)** | `Cmax = 615.9 nM`, `AUC0–24 = 1,800 ng·h/mL` (1–10 mg/kg BID 7d); `Cmax = 5,623 nM` (1–30 mg/kg QD 7d) | ChEMBL `CHEMBL5647680` (`PMID:16951187`) |
| **Human Apparent Clearance (`CL/F`)** | **`44.0 L/h`** (DTC) vs. **`73.7 L/h`** (MTC; +67% higher); albumin & sex affect `CL/F` (<25% change) | Lu et al. 2010 (`PMID:20872145`, n=184); `PMID:27137719` |
| **Human `Cmax,total`, `Tmax`, `t1/2`, `fu`** | Exact point values **paywalled / not verified in open-access abstracts**; active metabolite **M4** cleared faster in Asians | Unverified (no fabrication); `PMID:27137719`, `PMID:22290114` |
| **Tumor Stasis Conc. (`C_stasis`)** | **`1.9 ng/mL` (`5.1 nM` total)** (below observed `Ctrough` in DTC & MTC patients) | Lu et al. 2010 (`PMID:20872145`) |
| **Phase I / II Metabolism** | **Phase II dominant: indoline *N*-glucuronidation via `UGT1A4`** (minor `UGT1A1`), plus *N*-carbamoyl glucuronide/*N*-glucose; **Phase I: `CYP3A4`** (minor `CYP2D6`, `CYP1A`) | Li et al. 2009 (`PMID:19372226`) |
| **Clinical CYP3A4 DDI** | Ketoconazole `400 mg` increased motesanib **`AUC0–24` +86%** (`GMR 1.86`, 90% CI `1.50–2.29`) & **`Cmax` +35%** (`1.12–1.64`) | Lorusso et al. 2008 (`PMID:18574557`, n=12) |
| **Transporters & CNS / BBB** | Direct **`ABCB1` (P-gp) efflux inhibitor** at clinically achievable plasma conc. (blocks paclitaxel efflux, stimulates ATPase); active in intracranial glioma & rat HACE vascular-leak models, but exact human CSF/unbound `Kp,uu` unmeasured | `PMID:24937702`; `PMID:25659577`; `PMID:28323589` |

*(No phytosome/liposomal delivery fix is relevant: oral delivery already achieves full angiokinase saturation; the barrier is **toxicity and lack of selectivity**, not absorption.)*

### 4.2 Derived Steady-State Concentration & Unbound Target-Engagement Math
Using `MW_freebase = 373.46 g/mol` (`1 ng/mL = 2.678 nM`) and verified PopPK `CL/F` (`PMID:20872145`) at **`125 mg QD`** (`Cavg,ss,total = Dose / (CL/F × 24 h)`):
* **DTC (`CL/F = 44.0 L/h`):** `Cavg,ss,total` = **`118.4 ng/mL` = `317.0 nM`**
* **MTC (`CL/F = 73.7 L/h`):** `Cavg,ss,total` = **`70.7 ng/mL` = `189.2 nM`**

Sensitivity across plausible unbound fractions (`fu`) for a lipophilic (`aLogP = 4.04`) basic/neutral TKI (since exact human `fu` is unverified in OA abstracts):

| Assumed `fu` | `Cavg,u` (DTC, nM) | `Cavg,u` (MTC, nM) | Ratio vs. `VEGFR2` (`IC50=3 nM`) | Ratio vs. `CSF1R` (`Kd=5.6 nM`) | Ratio vs. `CYP2J2` (`Ki=15.4 nM`) | Ratio vs. Hypothetical `NLRP3 IC50 = 100 nM` / `1 µM` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`0.01`** (99% bound) | **3.2 nM** | **1.9 nM** | `1.1×` / `0.6×` | `0.6×` / `0.3×` | `0.21×` / `0.12×` | **`0.03×` / `0.003×` (31–315× short)** |
| **`0.02`** (98% bound) | **6.3 nM** | **3.8 nM** | `2.1×` / `1.3×` | `1.1×` / `0.7×` | `0.41×` / `0.25×` | **`0.06×` / `0.006×` (16–158× short)** |
| **`0.05`** (95% bound) | **15.9 nM** | **9.5 nM** | `5.3×` / `3.2×` | `2.8×` / `1.7×` | `1.03×` / `0.61×` | **`0.16×` / `0.016×` (6–63× short)** |
| **`0.10`** (90% bound) | **31.7 nM** | **18.9 nM** | `10.6×` / `6.3×` | `5.7×` / `3.4×` | `2.06×` / `1.23×` | **`0.32×` / `0.032×` (3–32× short)** |

**Key Quantitative Conclusion:** At the clinical oncology MTD (`125 mg QD`), `Cavg,u` is **already at or above the `IC50`/`Kd` of VEGFR1/2/3, c-KIT, CSF1R, PDGFRα/β, RET, EGFR, and CYP2J2** (`1–11×`), leaving **zero sub-toxic therapeutic window** to engage a weak, unvalidated, marginal-MD NLRP3 binding site.

---

## 5. Clinical Trial Landscape & Comprehensive Safety Audit

Filtering ClinicalTrials.gov (`AREA[InterventionName]`) removes 25 false-positive records (e.g., imetelstat), leaving **21 verified motesanib / AMG 706 trials**: **`12` COMPLETED, `7` TERMINATED, `1` WITHDRAWN, `1` UNKNOWN** (`0` active; `9` Ph1, `2` Ph1/2, `8` Ph2, **`2` Ph3** — both terminated).

| Safety / Trial Domain | Key Trial / Study | Quantitative Human / Preclinical Finding | Regimen Impact |
| :--- | :--- | :--- | :--- |
| **Phase 3 Squamous NSCLC — Fatal Hemoptysis & Early Death** | `NCT00460317` MONET1 (`n=360`; `PMID:25157768`) | **Permanently halted**: 60-day fatal AEs **`13% (23/182)` vs. `6% (10/178)`** placebo; **6 fatal bleeding events vs. 0**; SAEs **`47% vs. 29%`** | **Fatal disqualification** |
| **Phase 3 Nonsquamous NSCLC — Failed OS & Toxicity** | `NCT00460317` (`n=1,090`; `PMID:22753922`) | Failed OS (`13.0 vs. 11.0 mo`, HR `0.90`, `P=0.14`); **Grade ≥3 AEs `73% vs. 59%`**, **Grade 5 AEs `14% vs. 9%`** | Discontinued |
| **Phase 3 East Asian NSCLC — Failed PFS & Discontinuations** | `NCT02629848` (`n=401`; `PMID:28902534`) | Failed PFS (`6.1 vs. 5.6 mo`, `P=0.0825`); **Grade ≥3 AEs `86.7% vs. 67.6%`**, **AE discontinuations `32.7% vs. 14.2%`**; excess GI/HTN/gallbladder AEs | Terminated |
| **Gallbladder / Biliary Toxicity (Class-Defining Liability)** | `NCT00448786` Ph1b (`n=49`; `PMID:23679351`); `PMID:27631212`; `NCT00427349` | Mean volume **`+22.2 cc`** (from `38.6 cc`), **EF `−19.2%`** (from `61.3%`); **biliary sludge `39%` (125 QD) / `36%` (75 BID 14/7) / `27%` (75 BID 5/2)**; cholecystitis (incl. **G3 requiring cholecystectomy**), de novo gallstones; **`5/45` (`11.1%`) cholecystitis SAEs** in `NCT00427349`; case of **obstructive cholangitis + acute pancreatitis** | **Blocks BOTH daily & pulse dosing** |
| **Phase 2 Ovarian Trial Halted** | `NCT00574951` (`n=23`; `PMID:23321064`) | CT.gov: *"stopped for severe toxicity causing concern for patients"*; `2/22` cholecystitis SAEs, `2/22` bowel obstruction, `1/22` HTN | Disqualifying |
| **Hypertension & Cardiovascular** | `PMID:18596272`; `PMID:20838998`; `NCT00427349`; `NCT00094835` | Any-grade HTN **`56%`** (DTC), **`57.8%`** (`26/45`, NET) + **`26.7%` SAE (`12/45`)**, **`53.3%`** (`24/45`, NSCLC), **G3 HTN `23%`** (GIST) | Unacceptable chronic risk |
| **QTc / Cardiotoxicity / `CYP2J2`** | `NCT00427349`; `PMID:36251932`; `PMID:20832415` | **`QT corrected interval` SAE `1/45` (`2.2%`)** (`NCT00427349`); **cardiac `CYP2J2 Ki = 15.4 nM`** (blocks protective 14,15-EET synthesis); cardiomyocyte damage correlated w/ kinase promiscuity; no direct `hERG` IC50 verified in ChEMBL/OA | High cardiac risk |
| **Hepatotoxicity / LFTs** | `NCT00427349` (`n=45`) | **AST↑: `12/45` (`26.7%`) other + `1/45` SAE; ALT↑: `4/45` (`8.9%`) other + `1/45` SAE; Bilirubin↑: `3/45` (`6.7%`) other + `1/45` SAE** | DILI / cholestatic concern |
| **Thromboembolism & Perforation** | `PMID:21559248`; `PMID:25525888`; `NCT00094835` | **VTE `10/33` (`30%`), ATE `3/33` (`9%`)**; **G3 intestinal perforation**; **PE SAE `3/45`** (`NCT00094835`); G4 PE & G3 DVT (`PMID:20028752`) | Severe vascular risk |
| **Endocrine / GI / Cytotoxicity** | `PMID:19564535`; `PMID:18596272`; `PMID:21429799`; `PMID:42363247` | **Hypothyroidism `29%`** (MTC); diarrhea **`41–59%`**, fatigue **`41–55%`**, weight loss **`40%`**; G3+ diarrhea `18/92` vs. `0/89` placebo; `DU-145/A204/CGTH-W-1 IC50 = 469–670 nM`; ROS/ER-stress/DNA damage synergy w/ TrxR1 inhibition | Intolerable non-oncology profile |
| **Intermittent Pulse Schedules** | `PMID:21321086` (`n=186`); `PMID:23679351` (`n=49`) | `75 mg BID` **5-on/2-off** caused **`n=10` Grade 5 non-progression deaths** vs. `n=4` (125 QD) & `n=4` (bevacizumab), AND still produced **27% biliary sludge** (`14/7`: **36%**) | Rejects `INTERMITTENT_PULSE_ONLY` |

---

## 6. Final Audit Recommendation

**Verdict: `REJECTED_CLINICAL_SAFETY` — Do NOT advance motesanib (`BROAD_02885`) into NLRP3 experimental assays or translational repurposing.**  
1. **Zero target validation & weak MD** (`0` NLRP3 assays/papers, `NEK7 Kd > 10 µM`, `RMSD = 3.272 Å`).  
2. **Severe, multi-organ human toxicity & failed Phase 3 programs** (fatal bleeding, cholecystitis/sludge, HTN, VTE/ATE, QTc SAE, LFT/bilirubin elevations, hypothyroidism, `CYP2J2 Ki = 15.4 nM`).  
3. **Zero safety margin for dose reduction:** `125 mg QD` already saturates angiogenic/myeloid RTKs (`Cavg,ss,total = 189–317 nM`; stasis at `5.1 nM total`), and both intermittent pulse regimens failed to eliminate life-threatening/biliary toxicity. Prioritize selective, non-angiokinase NLRP3 chemotypes (MCC950-like or CNS-penetrant next-gen scaffolds).