# OpenAgingLab Primary Scientific Audit — Danirixin (`nlrp3_BROAD_01336`)

## Executive Summary & Verdict

| Field | Value |
| :--- | :--- |
| **Candidate / Codes** | Danirixin (`GSK1325756`, `GSK-1325756B`; HBr salt `GSK1325756H`) · `BROAD_01336` |
| **Identifiers** | CAS `954126-98-8` · PubChem `CID 24780598` · `CHEMBL3039531` · DrugBank `DB11922` · UNII `R318PGH5VP` · EC `815-095-1` |
| **Target** | Human NLRP3 (`CHEMBL1741208`, `UniProt Q96P20`, 1,036 aa) |
| **Primary Known Mechanism** | Selective, reversible CXCR2 (`CHEMBL2434`) antagonist (`Ki = 1.95–3.6 nM`, `IC50 = 12.5 nM`) |
| **Development Status** | Max Phase 2 (COPD & influenza) — **discontinued in COPD for unfavorable benefit-risk** (`NCT03250689`, `PMID:32532258`) |
| **Regimen Classification** | **`REJECTED_CLINICAL_SAFETY`** (parent molecule unsuitable for chronic daily OR unmonitored intermittent longevity dosing) |
| **Audit Verdict** | **`REJECTED_CLINICAL_SAFETY`** |

**Core conclusion:** Danirixin achieves **active suppression (`76.63%` at `5 µM`)** in a 2025 mouse BMDM NLRP3 pyroptosis HTS (`PubChem AID 2061109`) that is absent from PubMed titles/abstracts, and docks canonically into the NACHT/MCC950 pocket (`8/10` residues `<4.5 Å` in `PDB 7ALV`). However, (1) direct NLRP3 binding is **unproven** and likely confounded by **CXCR2-mediated NLRP3 amplification** (`PMID:28739876`) and pre-LPS priming addition (structurally unrelated CXCR1/2 antagonist reparixin also scored `68.49%` in the same screen); (2) MD stability is marginal (`RMSD = 4.283 Å`, `-22.34 kcal/mol`); (3) potent on-target CXCR2 immunosuppression (`Cmax,u/Ki ≈ 15–222×` at `50 mg` BID) occurs far below putative NLRP3 potency; and (4) GSK's 26-week Phase 2b COPD trial (`NCT03034967`, `n=614`, mean age 66 y) showed excess pneumonia (`5%` vs `<1%`; SAEs `4%` vs `0%`), more/faster exacerbations, and `5/512` on-treatment deaths (vs `0/102` placebo) **without overt neutropenia**, compounded by ECHA GHS **`Repr. 2` (`H361`)** and **`STOT RE 2` (`H373`)** classifications.

---

## 1. Chemical Identity & Physicochemical Profile

- **Stereochemistry:** `(S)`-enantiomer — `1-[4-chloro-2-hydroxy-3-[(3S)-piperidin-3-yl]sulfonylphenyl]-3-(3-fluoro-2-methylphenyl)urea`; InChIKey `NGYNBSHYFOFVLS-LBPRGKRZSA-N` (`(R)`-enantiomer is `CID 67984857`).
- **SMILES:** `Cc1c(F)cccc1NC(=O)Nc1ccc(Cl)c(S(=O)(=O)[C@H]2CCCNC2)c1O`
- **Formula / MW:** `C19H21ClFN3O4S` · Free base `441.91 g/mol` (anhydrous HBr salt `522.82 g/mol`, factor `1.183×`).
- **Properties:** XLogP `3.1` (ALogP `3.66`), TPSA `116 Å²` (PubChem) / `107.5 Å²` (ChEMBL), HBD `4`, HBA `5–6`, RTB `4`, Ro5 violations `0`, QED `0.5414`, max Tanimoto to known NLRP3 inhibitors `0.2093`. The phenolic `2-OH` drives rapid UGT *O*-glucuronidation, and the basic piperidine drives pH-dependent dissolution (free base) addressed by the HBr salt (`PMID:28385615`).

---

## 2. Target Novelty, Wet-Lab Evidence & Structural Audit

### 2.1 PubMed / EuropePMC & PubChem BioAssay Cross-Check
- **PubMed/EuropePMC `TITLE_ABS` novelty:** `0` papers link danirixin/GSK1325756 directly to NLRP3 or inflammasome inhibition. The `43` full-text co-mentions are review papers discussing CXCR2 antagonists alongside NETosis/NLRP3.
- **Unpublished wet-lab hit — `PubChem AID 2061109` (`P3-HTS-2025`, deposited 2025-10-01):** Screened `1,140` TargetMol compounds (`1,137` unique CIDs) at **`5 µM`** in C57BL/6 mouse BMDMs primed with `100 ng/mL` LPS (`4 h`) + `20 µM` nigericin (`1 h`, IncuCyte SX5 PI pyroptosis). Active cutoff `>70%` inhibition (`114/1,137 = 10.03%` hit rate).
  - **Danirixin (`CID 24780598`, `SID 517859543`): `76.63%` inhibition (`Active`).**
  - **Comparators in the same assay:** Reparixin (`CID 9838712`, unrelated non-competitive CXCR1/2 antagonist) = **`68.49%` (`Inactive`)**; Dapansutrile/`OLT1177` (`CID 12714644`, clinical NLRP3 inhibitor) = **`67.07%` (`Inactive`)**; `INF39` (`CID 69150705`) = `4.04%`.
- **Critical mechanistic confounder:** Compounds in `AID 2061109` were added **prior to LPS priming**. Because (i) reparixin nearly matched danirixin (`68.49%` vs `76.63%`), (ii) **CXCL1/2–CXCR2 signaling directly amplifies NLRP3 activation** via PKCμ–ILK in macrophages (`PMID:28739876`, `DOI:10.4049/jimmunol.1700129`), and (iii) GSK's diarylurea CXCR2 antagonist **SB332235** suppresses NLRP3 expression/activation in mouse TBI (`PMID:37702890`, `PMC10776743`) while NLRP3–CXCL1/2–CXCR2 drives BBB disruption (`PMID:40413505`), `AID 2061109` **cannot distinguish direct NLRP3 binding from indirect CXCR2 or NF-κB/LPS-priming blockade**.

### 2.2 Docking, MD & Reference Pocket Comparison (`PDB 7ALV`)
Mapping `UniProt Q96P20` docking residues (Walker A `220–240: HTVVFQGAAGIGKTILARKMM`) onto the `2.835 Å` human NLRP3 NACHT crystal structure **`PDB 7ALV`** (`PMID:34687713`, `DOI:10.1016/j.jmb.2021.167309`, co-crystal sulfonylurea-class ligand `RM5`, construct offset **`+129`**) confirms **8/10 residues lie within `<4.5 Å` of `RM5`**: `ALA227`/`ALA98` (`3.36 Å`), `ALA228`/`ALA99` (`2.98 Å`), `ILE411`/`ILE282` (`3.48 Å`), `PHE575`/`PHE446` (`3.35 Å`), `ARG578`/`ARG449` (`2.93 Å`), `GLN624`/`GLN495` (`4.02 Å`), `LEU628`/`LEU499` (`3.60 Å`), `GLU629`/`GLU500` (`3.80 Å`); `PHE579`/`PHE450` (`4.76 Å`) and `ASP662`/`ASP533` (`4.81 Å`) line the adjacent HD2 pocket. Despite strong consensus docking (`-9.414 kcal/mol`; conf1 `-9.43`, conf2 `-9.398`; implied $K_d = 125.7\text{ nM}$ at `298.15 K` / $232.5\text{ nM}$ at `310.15 K`), MD shows **`MARGINAL_BINDER`** stability (`RMSD mean = 4.283 Å`, interaction energy `-22.34 kcal/mol`), far weaker than anchor inhibitor MCC950 (`CHEMBL3183703`, `IC50 = 5.0–8.1 nM` on `CHEMBL1741208`).

---

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL3039531`)

Across `210` ChEMBL bioactivities (`76` unique targets) plus PubChem deposits:

| Target (`ChEMBL ID`) | Assay / Readout | Potency / Inhibition | Reference |
| :--- | :--- | :--- | :--- |
| **CXCR2** (`CHEMBL2434`) | NanoLuc-CXCR2 binding (`HEK293`) | `Ki = 1.95 nM` (`pChEMBL 8.71`) | `CHEMBL5365415` (`PMID:37523859`) |
| **CXCR2** (`CHEMBL2434`) | Fluorescent probe displacement | `Ki = 3.55–3.60 nM` (`pChEMBL 8.44–8.45`) | `CHEMBL6153129` (`PMID:39937529`) |
| **CXCR2** (`CHEMBL2434`) | CXCL2 binding / `[125I]`-CXCL8 CHO | `Kd = 6.31 nM`; `IC50 = 12.5 nM` (`pChEMBL 7.90`) | `CHEMBL5385884`, `PMID:28611093` |
| **CXCR2** (`CHEMBL2434`) | CXCL8 Ca²⁺ antagonism (`CHO-K1`) | `IC50 = 5.0 nM`; `KB = 6.5 nM`; `pA2 = 8.44` | `CHEMBL3882244`, `PMID:28611093` |
| **CXCR2** (whole blood) | CXCL1-induced neutrophil CD11b | `IC50 = 500 nM` in vitro; **`156 nM`** (`69 ng/mL`) ex vivo | `CHEMBL613416`, `PMID:26092545` |
| **CXCR1** (`CHEMBL4029`) | `[125I]`-IL-8 CHO binding | `78×` selective (`~975 nM` est.; `<30 µM` ChEMBL) | `PMID:28611093`, `CHEMBL3882244` |
| **CX3CR1** (`CHEMBL4843`) | PRESTO-Tango antagonist mode | **`EC50 = 800.53 nM`** (`pChEMBL 6.10`) | `CHEMBL5442687` (`AID 2039493`) |
| **HTR2B** (`CHEMBL1833`) | PDSP primary binding (`10 µM`) | `44.32%` inhibition (sub-threshold; cardiac flag) | `CHEMBL5442219` (`n=43` panel) |
| **DRD3 / HRH1 / CHRM3** | PDSP primary binding (`10 µM`) | `25.8%` / `25.7%` / `22.8%` inhibition | `CHEMBL5442219` |
| **ADRA2A** (`CHEMBL1867`) | PDSP secondary binding | `Ki > 10,000 nM` | `CHEMBL5442175` |
| **Cytotoxicity** | B-cell viability (`AID 2201886`); Vero | `101.89%` viability; `Inactive` (`AID 1645845`) | PubChem |
| **hERG / CYP panel** | Public `IC50` / `Ki` | **Not reported** in ChEMBL/PubChem | Data gap |

---

## 4. Human Oral PK, Delivery & Free-Concentration Analysis

### 4.1 Absorption, Metabolism, Elimination & Formulation
- **Absolute `%F`, `CL`, `Vd`, human `fu`, `B:P`, and CNS `Kp,uu`:** **Not publicly disclosed.** `NCT02169583` (Protocol `201022`, IV `10–100 mg` + PO `100 mg` absolute bioavailability, completed Aug 2014) has no posted results.
- **Metabolism & clearance (`PMID:22670830`, `PMC3579263`):** Human duodenal bile capture (`Entero-Test`, `100 mg` PO, `n=16` elderly) showed **biliary excretion is dominant** (`~80%` *O*-glucuronide via UGTs); **only `4%` excreted in urine**. Oxidative CYP metabolism is minor, lowering CYP victim DDI risk (UGT isoform IDs not published).
- **Food, pH & age effects:** Free base exhibits severe pH-dependent loss (`omeprazole 40 mg` drops `Cmax` **`-64%`**, `AUC(0-∞)` **`-56%`**, `PMID:26092545`), `50%` lower exposure in elderly (`CVb >100%`, `PMID:24504700`). HBr salt eliminates the PPI drop (`NCT03457727`: fasted `Cmax 2,317 → 2,293 ng/mL` with omeprazole), **but causes a strong negative food effect**: `-56% Cmax / -35% AUC` (low-fat, `NCT03136380`, `PMID:31056840`) and **`-72% Cmax / -46% AUC`** (high-fat, `NCT03457727`), attributed to micellar entrapment/ion-pairing (`PMID:33123802`).
- **Half-life:** `t1/2 ≈ 6 h` (young adults, single-dose FB; `+33%` at 50 mg and `+71%` at 200 mg by Day 14, `PMID:26092545`); `8.3–13.2 h` (elderly HBr tablets, `NCT03457727`, `NCT03136380`). `Tmax = 1.0–1.3 h` fasted; `3.0–4.2 h` fed.
- **BBB / CNS:** No human CSF or `Kp,uu` data. High TPSA (`116 Å²`), `4` HBDs, and zwitterionic/basic-phenolic character predict poor passive CNS penetration.

### 4.2 Quantitative Human Exposure vs Target Potency (`MW = 441.91 g/mol`)

Since human `fu` is unpublished, unbound `Cmax,u` is bracketed across `fu,b = 0.01–0.05` (central empirical `0.025` from `40×` CXCR2 buffer-to-whole-blood shift: `12.5/500 nM`; upper bound `0.08` from `12.5/156 nM` clinical ex vivo CD11b shift):

| Study / Regimen (Matrix) | Total `Cmax` (`ng/mL`) | Total `Cmax` (`µM`) | `AUC` (`h·ng/mL`) | Est. `Cmax,u` (`nM`, `fu 0.01–0.05`) | `Cmax,u / CXCR2 Ki` (`1.95 nM`) | `Cmax,u / NLRP3 Kd,pred` (`126–233 nM`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `NCT01209052` 100 mg FB fasted (blood) | `2,239` | `5.07` | `15,047` (0–∞) | `51–253` | `26–130×` | `0.22–2.0×` |
| `NCT01209052` 100 mg FB + OMP (blood) | `813` | `1.84` | `6,220` (0–∞) | `18–92` | `9–47×` | `0.08–0.73×` |
| `NCT03034967` 25 mg HBr BID D168 (DBS) | `821` | `1.86` | `4,170` (0–t) | `19–93` | `10–48×` | `0.08–0.74×` |
| **`NCT03034967` 50 mg HBr BID D168 (DBS)** | **`2,391`** | **`5.41`** | **`11,538` (0–t)** | **`54–270`** | **`28–139×`** | **`0.23–2.1×`** |
| `NCT03457727` 50 mg HBr fasted (elderly) | `2,708` | `6.13` | `11,395` (0–∞) | `61–306` | `31–157×` | `0.26–2.4×` |
| `NCT03457727` 50 mg HBr high-fat (elderly) | `762` | `1.72` | `6,167` (0–∞) | `17–86` | `9–44×` | `0.07–0.68×` |
| `NCT03136380` 50 mg HBr fasted (JP eld.) | `4,147` | `9.38` | `18,911` (0–∞) | `94–469` | `48–241×` | `0.40–3.7×` |

*Key PK takeaway:* At `50 mg` HBr BID (`Cavg,ss ≈ 962 ng/mL = 2.18 µM` total), `Cmax,u` saturates **CXCR2 (`28–139× Ki`)** and approaches **CX3CR1 (`EC50 = 801 nM`)** only on a total basis, while barely touching `Kd,pred` (`126–233 nM`) and sitting at **`0.01–0.05×`** of the `AID 2061109` (`5 µM`) assay concentration (`Cmax,total/5 µM = 1.08×`). Thus, **no therapeutic window exists** to separate putative NLRP3 engagement from potent CXCR2-driven neutrophil suppression.

---

## 5. Clinical Safety, Toxicology & Regimen Assessment

| Safety Domain | Evidence Summary | Risk Level |
| :--- | :--- | :--- |
| **Serious Infections / Pneumonia** | `NCT03034967` (26 wk, `n=614`): Pneumonia AEs **`5/102 (4.9%)`** at 50 mg vs **`1/102 (<1%)`** PBO; Pneumonia SAEs **`4/102 (3.9%)`** at 50 mg (`8/512 = 1.6%` pooled DNX) vs **`0/102 (0%)`** PBO (10/12 on ICS >7 d; 2 withdrawals, 1 drug-related). Septic shock SAE `1/102` (50 mg, fatal). | **HIGH (Dealbreaker)** |
| **Exacerbations & Mortality** | `NCT03034967`: `≥2` HCRU exacerbations `12–17/102` (DNX) vs `7/102` (PBO); Q1 time to 1st exacerbation `47–79 d` vs `110 d` PBO. Fatal SAEs: **`5/512 (0.98%)`** across DNX (`1@10, 2@25, 1@35, 1@50 mg`) vs **`0/102`** PBO (investigator-judged unrelated). `NCT03170232`: `1/27` death (35 mg) vs `0/27` PBO. | **HIGH (Program-ending)** |
| **Neutropenia / ANC Monitoring** | `NCT03034967`: Low neutrophils PCI `5/504 (1.0%)` vs `0/97` PBO; **0/12 pneumonia cases had neutropenia** — infection risk reflects *functional* trafficking blockade, **unmonitorable by ANC**. (1 transient reversible ANC `<1.5×10⁹/L` in FTIH `PMID:26092545`.) | **HIGH (Silent immune deficit)** |
| **Hepatotoxicity / DILI** | No Hy's law (`Bilirubin/ALT High = 0` all arms). One DNX `10 mg` subject (baseline `1.5–2× ULN`) hit Day 84 ALT `7× ULN`, AST `11× ULN` (normal bilirubin), normalized in `10 d` (`PMID:32532258`). | **LOW–MODERATE** |
| **Cardiac / QTc / hERG** | No QTcF signal in `NCT03136380` (`ΔQTcF −11.3 to +3.1 ms` up to `100 mg`); ECG clinically significant findings `1/102` (50 mg) vs `2/102` PBO (`NCT03034967`); 1 unrelated T-wave SAE (`NCT02469298`). Borderline `HTR2B` (`44.3% @ 10 µM`); **no public hERG IC50**. | **LOW–MODERATE (Data gap)** |
| **GI Perforation** | `NCT03034967`: `1/102` GI perforation (`5 mg`), `1/103` large intestine perforation (`25 mg`) vs `0/102` PBO. | **UNCERTAIN / WATCH** |
| **GHS / Repro / Organ Tox** | ECHA C&L (`EC: 815-095-1`, 1 notifier): **`H361` (`Repr. 2`, 100%)** — suspected fertility/embryofetal toxicity; **`H373` (`STOT RE 2`, 100%)** — repeated-dose target-organ damage. No public Ames/carcinogenicity dataset. | **HIGH (Hazard flag)** |
| **Influenza Trials** | `NCT02469298` (`n=45`, `75 mg` BID × 5 d): no viral clearance delay (`PMID:31024969`). `NCT02927431` (IV, `n=10`): halted for low enrollment; median TTCR `4.5–4.8 d` DNX vs `1.3 d` PBO (`PMID:31041358`). | **NEUTRAL / UNDERPOWERED** |

**Regimen Fit: `REJECTED_CLINICAL_SAFETY`** (vs `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`). Chronic daily dosing is explicitly precluded by GSK's termination for unfavorable benefit-risk (`NCT03250689`, `PMID:32532258`), pneumonia/mortality imbalances in an aging (`mean 66 y`) cohort, and `H361`/`H373` GHS hazards. Even intermittent pulse dosing lacks justification without proven direct NLRP3 selectivity over CXCR2 and carries acute pulmonary/infection vulnerability.

---

## 6. Commercial Access & Strategic Next Steps

- **Market status:** **NOT approved, NOT OTC, NOT a cheap generic.** Research-grade chemical only (CAS `954126-98-8`, `88` PubChem data sources including `MedChemExpress`, `AbMole`, `AbaChemScene`, `BLD Pharm`, `Ambeed`, `Combi-Blocks`, `Molport`, `abcr GmbH`, `DC Chemicals`).
- **Decision:** Reject **parent danirixin** from clinical/longevity repurposing (`REJECTED_CLINICAL_SAFETY`).
- **Optional med-chem follow-up only (if exploring scaffold):** (1) Run direct, cell-free human NLRP3 NACHT binding (SPR/MST/DSF vs `PDB 7ALV` / MCC950 control) and post-LPS-priming BMDM IL-1β/pyroptosis dose-response **comparing `(S)`-danirixin (`CID 24780598`), `(R)`-enantiomer (`CID 67984857`), and reparixin** to deconvolute `AID 2061109`; (2) proceed **only** if direct NLRP3 potency can be engineered `<50 nM` while eliminating CXCR2 antagonism (`>1,000×` selectivity), resolving `H361`/`H373` liabilities, and improving `t1/2` / *O*-glucuronidation clearance.