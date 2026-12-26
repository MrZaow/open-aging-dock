# Tier 1 Primary Audit: AEE788 (`nlrp3_BROAD_00220`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict: `REJECTED_CLINICAL_SAFETY`** | **Regimen Fit: `REJECTED_CLINICAL_SAFETY`** *(unsuitable for chronic daily or intermittent pulse repurposing)*

---

## 1. Executive Summary

AEE788 (NVP-AEE788; `CHEMBL587723`; CAS `497839-62-0`; PubChem `CID: 10297043`) is a **discontinued** Phase 1/2 pyrrolo[2,3-*d*]pyrimidine dual EGFR/ErbB2 and VEGFR tyrosine kinase inhibitor (TKI) developed by Novartis. Although AEE788 is **structurally and literature-novel** against NLRP3 (`0` direct NLRP3 bioactivities or reports) and docks stably into the canonical MCC950/CRID3 allosteric pocket of inactive human NLRP3 (`-9.315 kcal/mol`; MD RMSD `1.583 Å`), it **fails clinical translation decisively** on three independent grounds:

1. **Severe human hepatotoxicity and terminated development:** In the Phase I glioblastoma (GBM) trial (`NCT00116376`, n=64; `PMID: 22392572`, `PMC4351868`), **22% (14/64)** developed **Grade 3/4 AST/ALT elevations**, including **2 patients (3.1%) with concurrent ≥ Grade 2 total bilirubin** (Hy's-law-adjacent DILI signal); **17%** discontinued specifically due to SAEs (chiefly Grade 3/4 LFT elevations), alongside 72% diarrhea, Grade 4 stomatitis, Grade 2 proteinuria, and Grade 3 atrial fibrillation. All development was discontinued (`PMID: 23014528`, `PMID: 22392572`, `PMID: 21984222`).
2. **Severe selectivity inversion:** Primary kinase potencies are **~10–75× more potent** than optimistic theoretical docking affinity for NLRP3 (`EGFR IC50 = 2 nM`, `HER2 IC50 = 6 nM`, `YES1 IC50 = 13.1–17.5 nM`, `VEGFR1/2 IC50 = 59/77 nM` vs. theoretical `Kd ≈ 149 nM`).
3. **Inadequate unbound exposure:** Even at the toxic, solid-tumor MTD (`450 mg/day`), steady-state total `Cmax` is `335.2 nM`; under illustrative high plasma protein binding (`fu = 0.01–0.05`, unmeasured), unbound `Cmax,u` is **`3.35–16.8 nM`** (**9–44× below** theoretical NLRP3 `Kd`), while fully engaging EGFR (`PMID: 23014528`).

---

## 2. Compound Identity & Regulatory / Access Status

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| Name / Code | AEE788 / NVP-AEE788 / GNF-Pf-5343 | PubChem / ChEMBL |
| CAS / Identifiers | `497839-62-0`; `CID: 10297043`; `CHEMBL587723`; `CHEBI:40629`; UNII `F9JLR95I3I` | PubChem / ChEMBL |
| InChIKey | `OONFNUWBHFSNBT-HXUWFJFHSA-N` | PubChem / ChEMBL |
| Formula / MW | `C27H32N6` / `440.60 g/mol` (exact `440.2688 Da`) | PubChem / ChEMBL |
| Physicochemical | `XLogP 4.6`, `ALOGP 4.94`, `TPSA 60.1 Å²`, `HBD 2`, `HBA 5`, `RTB 7`, `QED 0.427`, `pH 7.4 sol. 58.9 µM` | PubChem `AID: 1159388` / `CHEMBL3301361` |
| FDA / EMA Status | **Not approved** (openFDA Drugs@FDA & label: HTTP 404); `max_phase = 2.0`, `withdrawn_flag = false` | openFDA / ChEMBL |
| Clinical Trials | `NCT00118456` (Ph1, n=189), `NCT00116376` (Ph1/2, n=64), `NCT00107237` (Ph1/2, n=16); all 2003–2006, terminated/discontinued | ClinicalTrials.gov |
| Lab / OTC Access | **Research reagent only** (PubChem Chemical Vendors: yes; no drug/medication entries). **Not OTC, not generic.** | PubChem PUG-View |

---

## 3. Target Novelty, Structural Audit & Selectivity Profile

### 3.1 Literature & Database Novelty
- **Direct NLRP3 novelty: High (0 experimental hits).** PubMed (`89` total AEE788 records; `0` aging/inflammation hits), EuropePMC (`0` full-text hits for `"AEE788" AND "NLRP3"`), and ChEMBL (`0/337` activity records on `CHEMBL1741208`) confirm no published direct NLRP3 binding or inhibition.
- **Disambiguation of `PMID: 37990592`:** This single PubMed novelty-query hit (*Anticancer Agents Med Chem* 2023) tested AEE788 combined with aloe-emodin photodynamic therapy (AE-PDT) in TNBC/HUVEC co-cultures and measured caspase-1/GSDMD as **pro-pyroptotic anticancer endpoints**; AEE788 **enhanced** cell killing/pyroptosis rather than inhibiting NLRP3.
- **Scaffold novelty:** Low similarity to known NLRP3 ligands (`max_tanimoto = 0.1789`); `0` PubMed hits for `pyrrolopyrimidine AND NLRP3 AND inhibitor`. Note: `55` PubMed hits link EGFR/ErbB2 pathways broadly to NLRP3, so cellular IL-1β readouts with AEE788 would be severely confounded by upstream kinase blockade.

### 3.2 Structural Docking Audit vs. Human NLRP3 (`UniProt: Q96P20`)
- All 10 contacted residues verify on `Q96P20` (1,036 aa): **`A228`** (inside the Walker A P-loop, aa `226–234`: `GAAGIGKTI`), **`P352`**, **`F410`**, **`I411`**, **`R578`**, **`Q624`**, **`S626`**, **`L628`**, **`E629`**, and **`D662`**.
- This matches the **canonical MCC950/CRID3 allosteric pocket** spanning NBD–HD1–WHD–HD2, as seen in inactive NLRP3 structures **`PDB: 7ALV`** (2.835 Å, *J Mol Biol* 2021) and **`PDB: 7PZC`** (3.9 Å, *Nature* 2022) and MD contact mapping of NP3-146 (`A227, A228, P352, I411, F575, R578`; `PMID: 35081900`).
- Docking scores (`-9.63`, `-9.0`, consensus **`-9.315 kcal/mol`**) translate thermodynamically (298.15 K, RT = `0.592 kcal/mol`) to a **theoretical `Kd ≈ 148.6 nM`** (range `87.3–252.9 nM`), with stable MD (`RMSD 1.583 Å`, interaction energy `-48.09 kcal/mol`). Benchmark NLRP3 inhibitors are far more potent: **MCC950 (`CHEMBL3183703`) `IC50 = 5.0–8.1 nM`**; **NT-0796 (`CHEMBL5409389`) `IC50 = 0.32 nM`**.

### 3.3 ChEMBL & Literature Kinase Polypharmacology (`CHEMBL587723`, 337 Records)

| Target (`ChEMBL ID`) | Assay / Metric | Potency | Ratio vs. NLRP3 *in silico* `Kd` (`149 nM`) | Reference |
| :--- | :--- | :--- | :--- | :--- |
| **EGFR** (`CHEMBL203`) | Enzymatic `IC50` / Cell p-EGFR | **2 nM** / **11 nM** | **75×** more potent | `PMID: 15256466` |
| **ErbB2 / HER2** (`CHEMBL1824`) | Enzymatic `IC50` / Cell p-ErbB2 | **6 nM** / 220 nM | **25×** more potent | `PMID: 15256466` |
| **YES1** (`CHEMBL2073`) | Enzymatic `IC50` (radiolabeled/ADP) | **13.1–17.5 nM** | **8.5–11×** more potent | `PMID: 23787099` |
| **ABL1** (`CHEMBL1862`) | Review panel `IC50` / Kinobeads `Kd` | **52 nM** / 1,091 nM | **2.9×** more potent (enz.) | `PMID: 34207383`, `PMID: 29191878` |
| **VEGFR1 / FLT1** (`CHEMBL1868`) | Enzymatic `IC50` | **59 nM** | **2.5×** more potent | `PMID: 15256466` |
| **FMS / CSF1R** | Review panel `IC50` | **60 nM** | **2.5×** more potent | `PMID: 34207383` |
| **SRC** | Review panel `IC50` | **61 nM** | **2.4×** more potent | `PMID: 34207383` |
| **VEGFR2 / KDR** (`CHEMBL279`) | Enzymatic `IC50` | **77 nM** | **1.9×** more potent | `PMID: 15256466` |
| **HER4** | Review panel `IC50` | 160 nM | ~1× | `PMID: 34207383` |
| **EGFR / BCR / LIMK1 / ACK1** | Kinobeads lysate `Kd` (24/298 <100 µM) | 403 / 495 / 632 / 1,006 nM | Lysate-competition off-targets | `PMID: 29191878` (`CHEMBL3991601`) |
| *P. falciparum* W2 / 3D7 | Erythrocyte `EC50` | 28.5 / 1,378 nM | Antiparasitic off-target | `PMID: 18579783` |
| **HepG2 / Huh-7** | Cytotoxicity `IC50` / `CC50` | **4.1 µM** / **27.8 µM** | Non-trivial liver cell tox | `AID: 1962016` / `PMID: 18579783` |

*(Additional Kinobeads binders: `MAP3K4 Kd = 2.19 µM`, `MAP4K2 Kd = 3.53 µM`, `DDR1 Kd = 5.22 µM`, `PDGFRβ Kd = 9.38 µM`, `MAP2K5 Kd = 9.43 µM`.)*

---

## 4. Quantitative Human Oral PK, Delivery & Free-Concentration Math

Data are extracted from the Phase I GBM trial (`NCT00116376`; Reardon et al. 2012, `PMID: 22392572`, `PMC4351868`, Table 4, QD continuous oral capsules, MW = `440.60 g/mol`). *Note: Table 4 prints AUC0–24 header as `ng/mL` (apparent unit omission of `·h`); values below are reported as `ng·h/mL`.*

- **Oral Absorption & First-Pass Metabolism:** Human absolute bioavailability (`%F`) and plasma protein binding (`fu`) are **NOT publicly disclosed** in PubMed, EuropePMC, ChEMBL, or PubChem (**critical data gaps**). However, oral exposure is confirmed in humans with **nonlinear, overproportional scaling**: an 11-fold dose increase (50→550 mg/day, Group A) yielded a **52-fold AUC increase** (`82→4,300.5 ng·h/mL`), consistent with **saturable gut/liver first-pass metabolism** (`PMID: 22392572`). No lipid/sublingual delivery workaround resolves downstream organ toxicity.
- **Kinetics & Variability:** High interpatient variability (Day 15 AUC0–24 mean **CV = 67%**, range 47–102%); `tmax` mean **5.0 h** (parent) and **4.6 h** (primary metabolite `AQM674`); accumulation **2–8×** (Day 15/Day 1 ≈ 4.5× parent, 3× `AQM674`); steady state ≤ Day 15; `Cmax:Cmin ≈ 2`; **effective `t1/2 > 24 h`**.
- **Metabolism & Hepatic Clearance:** Strong susceptibility to CYP3A4 induction by EIACDs (`phenytoin, carbamazepine, phenobarbital, oxcarbazepine, primidone`): Group B (`600 mg/day`, n=3) showed AUC `730.0 ng·h/mL` vs. `4,300.5 ng·h/mL` at `550 mg/day` Group A (authors note ~50% lower overall EIACD exposure across cohorts; `PMID: 22392572`). Rat 70% partial hepatectomy increased plasma and liver AEE788 **3-fold and 8-fold**, respectively (`PMID: 20090347`), with worse accumulation and severe GI/weight toxicity after 90% resection (`PMID: 20148349`). **Exact UGT/SULT pathways and `AQM674` structure are undisclosed.**
- **CNS / Brain Penetration:** In WT vs. `Abcb1/Abcg2`-deficient mice (`PMID: 30705084`, `PMC6408736`), 7 of 8 evaluated EGFR TKIs (including AEE788 in the cassette) showed substantial P-gp/BCRP-mediated BBB efflux restriction. Conversely, human GBM surgical tissue (~12 h after 8th `250 mg` dose, n=4; `PMID: 22392572`, Table 5) showed **total** tumor levels of **`2.90–7.10 µM`** vs. serum **`95.1–320.0 nM`** (**tumor:serum = 14.4–58.9×**), consistent with high lipophilic tissue partitioning across disrupted tumor vasculature; **unbound `Kp,uu,brain` is unknown**.

### PK & Free-Concentration Table vs. Theoretical NLRP3 `Kd` (`148.6 nM`)

| Cohort / Dose (QD oral) | Total `Cmax` ng/mL (`nM`) [n] | `Cavg,24` (`nM`) | `AUC0–24` ng·h/mL (CV%) | `tmax` (h) | Est. `Cmax,u` (`nM`) at *illustrative* `fu=0.01–0.05`* | Ratio `Cmax,u / Kd(149 nM)` | Ratio `Cmax,u / EGFR(2 nM)` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Grp A `50 mg` | 7.7 (`17.5`) [2] | 7.8 | 82.0 (—) | 3.0 | 0.17–0.87 | 0.001–0.006× | 0.09–0.44× |
| Grp A `100 mg` | 12.7 (`28.8`) [3] | 15.9 | 168.0 (8.4) | 4.3 | 0.29–1.44 | 0.002–0.010× | 0.14–0.72× |
| Grp A `250 mg` | 74.5 (`169.1`) [5] | 136.0 | 1,438.0 (36.3) | 5.9 | 1.69–8.45 | 0.011–0.057× | 0.85–4.2× |
| Grp A `400 mg` | 77.1 (`175.0`) [3] | 109.1 | 1,154.0 (53.1) | 6.7 | 1.75–8.75 | 0.012–0.059× | 0.88–4.4× |
| **Grp A `450 mg` (FIH MTD)** | **147.7 (`335.2`) [4]** | **284.2** | **3,005.0 (35.3)** | **11.0** | **3.35–16.8** | **0.023–0.113×** | **1.7–8.4×** |
| Grp A `550 mg` (DLT) | 234.3 (`531.8`) [4] | 406.7 | 4,300.5 (50.1) | 12.5 | 5.32–26.6 | 0.036–0.179× | 2.7–13.3× |
| Grp B `600 mg` (EIACD) | 71.8 (`163.0`) [3] | 69.0 | 730.0 (86.6) | 3.7 | 1.63–8.15 | 0.011–0.055× | 0.82–4.1× |
| Grp B `800 mg` (EIACD) | 95.2 (`216.1`) [2] | 138.4 | 1,464.0 (73.5) | 3.0 | 2.16–10.8 | 0.015–0.073× | 1.1–5.4× |

*\*`fu` is unmeasured in public records; `0.01–0.05` is an illustrative sensitivity range for a basic lipophilic amine (`XLogP 4.6`). Note strong alignment with human PD (`PMID: 23014528`): skin EGFR `IC50 = 33 nM` / tumor `12.5 nM`, with **zero** VEGFR vascular inhibition at ≤ MTD (450 mg/day).*

---

## 5. Comprehensive Clinical Safety & Toxicology Matrix

| Safety Domain | Verified Finding / Rate | Severity / Audit Impact | Citation |
| :--- | :--- | :--- | :--- |
| **Hepatotoxicity / DILI** | **22% (14/64) Grade 3/4 AST/ALT**; **2 pts with concurrent ≥ Gr 2 bilirubin**; ≥ Gr 2 in **27% Grp A / 44% Grp B**; dose-independent; 1 Gr 4 case at `100 mg/day`; HepG2 `IC50 = 4.1 µM` | **FATAL BLOCKER** (17% SAE discontinuation; trial halted) | `PMID: 22392572`, `AID: 1962016` |
| **GI / Mucosal** | **Diarrhea 72%** overall (Gr 3: 9.4%; **100% at 450–550 mg/d**); **Gr 4 stomatitis** DLT (550 mg); Gr 3 diarrhea DLT (800 mg EIACD) | Severe / intolerable for chronic dosing | `PMID: 22392572`, `PMID: 23014528` |
| **Skin / EGFR Class** | Frequent rash (up to 75% at 550 mg/d), Gr 3 rash at 400 mg; DLT in solid tumors | On-target EGFR toxicity at low exposures | `PMID: 22392572`, `PMID: 23014528` |
| **Cardiac / hERG / QTc** | **Gr 3 atrial fibrillation** DLT (1 pt, 550 mg/d); **no published hERG `IC50` or QTc data** | Cardiac signal + unverified hERG liability | `PMID: 22392572` |
| **Renal / CNS** | Gr 2 proteinuria DLT (550 mg/d); Gr 2 seizure DLT (450 mg/d, investigator-suspected) | Serious organ/neurologic DLTs | `PMID: 22392572` |
| **CYP / DDI / Hematology** | Exposure reduced by EIACDs (CYP3A4 induction); **inhibited RAD001 (everolimus) metabolism** → higher AUC & **clinically significant thrombocytopenia** (`200 mg + 5 mg/d`) | High DDI liability; halted `NCT00107237` | `PMID: 22392572`, `PMID: 21984222` |
| **Repro / Genotox / Carc.** | No public Ames, micronucleus, carcinogenicity, or reproductive tox data; clinical contraception mandatory | Data gap; class teratogenicity risk | `PMC4351868` |
| **FDA Boxed Warning** | N/A (unapproved, discontinued investigational oncology agent) | Never reached Phase 3 / NDA | openFDA / ChEMBL |

---

## 6. Conclusion & Translational Recommendation

**Decision: `REJECTED_CLINICAL_SAFETY`.** AEE788 cannot be repurposed for NLRP3 inhibition in aging or chronic inflammatory indications under either daily or intermittent pulse regimens. Even at `100 mg/day`, hepatotoxicity occurred (Grade 4 transaminitis), while unbound exposure falls **~100–500× short** of plausible NLRP3 target engagement. Moreover, AEE788 is a discontinued, non-approved research reagent—not a generic or OTC agent. Only a **de novo medicinal-chemistry scaffold-hopping effort** that eliminates kinase hinge-binding and hepatic toxicity liabilities while verifying direct NLRP3 binding (SPR/DSF/ATPase) would be scientifically defensible.