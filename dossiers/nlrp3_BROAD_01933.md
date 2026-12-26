# Tier 1 Primary Audit: GDC-0941 (Pictilisib) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for chronic daily or intermittent pulse geroprotective dosing in humans)*  
**Task / Mol ID:** `nlrp3_BROAD_01933` / `BROAD_01933` | **Source:** `BroadHub · windows-arm64`

---

## 1. Executive Summary

GDC-0941 (pictilisib, RG7321) is an abandoned Phase 2 oral pan-class I PI3K inhibitor (Genentech/Roche; **not FDA/EMA approved**). Although the docked pose convincingly occupies the canonical NLRP3 NACHT allosteric (CRID3/MCC950) cleft (`-9.361 kcal/mol`, MD `STABLE_BINDER`, RMSD `1.971 Å`) and represents a novel scaffold (`max_tanimoto = 0.2178`), repurposing intact pictilisib as an NLRP3 inhibitor fails on **safety, selectivity, novelty confounding, and PK**:

1. **Severe pan-PI3K toxicity & clinical abandonment:** `p110α/δ IC50 = 3.0 nM` (`PMID: 18754654`) is **~46–84× more potent** than the ΔG-implied NLRP3 `Kd` (`137.5 nM` at 298 K / `253.4 nM` at 310 K). In FERGI Phase 2 (`NCT01437566`, `PMID: 27155741`), 340 mg QD caused **61% Grade ≥3 AEs (vs. 28% placebo)**, **16% treatment-related SAEs (vs. 1%)**, **24% dose reductions**, and **34% non-progression discontinuations** (rash, diarrhea, transaminitis, hyperglycemia, pneumonitis). `NCT01918306` was explicitly terminated because *"company stopped production of study drug due to excessive toxicities, lack of efficacy."*
2. **Reactive metabolite alert:** Human/preclinical ADME (`NCT01474668`, `PMID: 33938357`) identified oxidative **GSH conjugates (M18, M19)** in rat bile, with M18 NMR-confirmed as an *N*-hydroxylated indazole adduct.
3. **Pathway-confounded novelty:** No direct NLRP3 binding assay exists (`0/2,478` ChEMBL records), **but GDC-0941 is already published to suppress NLRP3/IL-1β** in ox-LDL THP-1 cells (`0.25 μM`) and `ApoE⁻/⁻` mice via upstream PI3K/AKT inhibition (`PMID: 34162771`).
4. **Poor BBB penetration & pH-sensitive exposure:** Dual P-gp/BCRP efflux limits mouse brain-to-plasma ratio to **0.02–0.06** (`PMID: 20522663`, `24754926`), excluding CNS NLRP3 engagement, while BCS Class II weak-base solubility (`pKa 4.2, 1.5`) drives a **69% `Cmax` drop** with PPIs (`PMID: 24099279`).

---

## 2. Chemical Identity, Commercial Access & Physicochemical Profile

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Synonyms** | Pictilisib (USAN/INN), GDC-0941, RG7321, Pictrelisib | PubChem `CID: 17755052` |
| **CAS Registry No.** | **`957054-30-7`** (freebase); `957054-50-1` (monomesylate salt, `CID: 23650072` / `CHEMBL1922096`) | PubChem / ChEMBL |
| **ChEMBL ID** | **`CHEMBL521851`** *(note: avoid regioisomer `CHEMBL4643647`)* | ChEMBL API |
| **InChIKey** | `LHNIIDJUOCFXAP-UHFFFAOYSA-N` (exact match to task SMILES) | PubChem / ChEMBL |
| **Formula / MW** | `C23H27N7O3S2` / `513.65 g/mol` (1 Ro5 violation: MW > 500) | ChEMBL / PubChem |
| **LogP / TPSA** | `XLogP 1.6` (PubChem), `ALogP 2.15` (ChEMBL) / `TPSA 107.55 Å²` (ChEMBL; `144 Å²` PubChem) | PubChem / ChEMBL |
| **HBD / HBA / RotB / QED** | `1` / `9` (ChEMBL; `10` PubChem) / `5` / `0.4326` | Task / ChEMBL |
| **pKa / BCS Class** | `4.2` and `1.5` (weak base) / **BCS Class II** (high permeability, steep pH-dependent solubility) | `PMID: 28748626`, `24099279` |
| **Regulatory / OTC Status** | **Not FDA/EMA approved**; discontinued Phase 2 oncology candidate; **not OTC, no generic** | OpenFDA (404), ClinicalTrials.gov |
| **Lab Vendor Access** | Widely stocked as a **research chemical** (listed under PubChem Chemical Vendors; e.g., MedChemExpress used in `PMID: 34162771`) | PubChem / `PMC8614019` |

---

## 3. Target Novelty, Structural Fit & ChEMBL Pharmacology

### 3.1 Docking & Structural Context
- **Target:** Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`).  
- **Computational metrics:** Consensus ΔG = `-9.361 kcal/mol` (`conf1 -9.619`, `conf2 -9.102`), implying theoretical `Kd = 137.5 nM` (298 K) or **`253.4 nM` (310 K)** (range `166.7–385.8 nM` at 310 K); 9 contacts (5 polar); MD `STABLE_BINDER` (`RMSD = 1.971 Å`, `E_int = -40.05 kcal/mol`).
- **Pocket verification:** Contact residues `ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, LEU413_A, LEU628_A, PHE410_A, PHE575_A` map to the validated **NACHT domain sulfonylurea (CRID3/MCC950) allosteric site** (cf. PDB `7ALV` [2.84 Å], `7PZC` [3.9 Å]), confirming geometrically plausible pocket targeting—unlike CRID3 analogs (`max_tanimoto = 0.2178`).

### 3.2 PubMed & ChEMBL Novelty Check
- **Direct target binding:** **0 / 2,478** NLRP3 bioactivity records in ChEMBL (`CHEMBL1741208`) for `CHEMBL521851` or salt `CHEMBL1922096`. **NEK7** (`CHEMBL4849`), the essential NLRP3 licensing partner, is inactive (`Kd > 10,000 nM`, KINOMEscan; `> 30,000 nM`, Kinobeads). No cell-free direct NLRP3 binding/ATPase study was found in PubMed/EuropePMC.
- **Published pathway modulation (NOT novel phenotypically):** **Liu et al., 2021** (`PMID: 34162771`, `PMC8614019`) already tested **GDC-0941 (`0.25 μM`, 24 h)** in ox-LDL-stimulated (`100 μg/mL`) THP-1 macrophages and daily oral gavage in HFD-fed `ApoE⁻/⁻` mice (12 weeks): GDC-0941 suppressed **NLRP3**, p-p65/p65, mitoROS, **IL-1β**, IL-18, and aortic plaque area—more strongly than AKT inhibitor MK-2206, indicating PI3K-dependent plus partly AKT-independent regulation. **Casaravilla et al., 2020** (`PMID: 32571988`) similarly implicated PI3K upstream of particulate NLRP3 activation. Thus, intact GDC-0941 will register as a **pathway-confounded positive** in cellular inflammasome readouts.

### 3.3 ChEMBL Primary & Off-Target Potencies (`CHEMBL521851`, 1,570 records)
*(Primary values from Folkes et al., 2008, `PMID: 18754654` / `CHEMBL1140078`. Note: ChEMBL also contains secondary review entries—e.g. `CHEMBL5214883` listing `PI3Kα IC50 = 0.1 nM` and `CHEMBL4373732` listing `mTOR IC50 = 3.0 nM`—that are curation artifacts from reviews, superseded by the primary assay data below.)*

| Target (ChEMBL ID) | Assay / Readout | Potency | Ratio vs. Pred. NLRP3 `Kd` (253 nM) |
| :--- | :--- | :--- | :--- |
| **PI3Kα / p110α (`CHEMBL4005`)** | Human p110α/p85α (WT; E545K/H1047R) | **`IC50 = 3.0 nM`** (`Ki = 10.2 nM`) | **84× stronger on PI3Kα** |
| **PI3Kδ / p110δ (`CHEMBL3130`)** | Human p110δ/p85α | **`IC50 = 3.0 nM`** | **84× stronger on PI3Kδ** |
| **PI3Kβ / p110β (`CHEMBL3145`)** | Human p110β/p85α | `IC50 = 33 nM` (`Kd = 2.1 nM` KinomeScan) | **7.7× stronger** (`IC50`) |
| **PI3Kγ / p110γ (`CHEMBL3267`)** | Human p110γ/p85α | `IC50 = 75 nM` (`Ki = 1.4 nM` GST-p110γ) | **3.4× stronger** (`IC50`) |
| **Cellular p-AKT(Ser473)** | MDA-MB-361 / PC-3 / U87MG | `IC50 = 28 / 37 / 46 nM` | **5.5–9.1× stronger** |
| **Cancer cell cytotoxicity** | MCF7 / MM1.S / A2780 / PC-3 / U87MG | `IC50 = 70 / 100 / 140 / 280 / 950 nM` | Cytostatic/cytotoxic in range |
| **PI3KC2β / mTOR / DNA-PK** | Biochemical (`CHEMBL1140078`) | `IC50 = 670` / `Ki = 580` / `IC50 = 1,230 nM` | 2.3–4.9× weaker |
| **TrkA / Vps34 / NEK7** | Biochemical / Kinobeads | `IC50 = 2,850` / `>10,000` / `Kd >10,000–30,000 nM` | Inactive / weak |
| **hERG (`CHEMBL240`)** | Whole-cell patch clamp | **`IC50 = 64,000 nM` (64 μM)** | **~250× above `Kd`** |

---

## 4. Human Oral PK, ADME & Free-Concentration Exposure Math

### 4.1 Absorption, Metabolism, Excretion & BBB Penetration
- **Human absolute oral bioavailability (`%F`):** **Not disclosed** in retrieved open-access primary clinical papers. Preclinical `%F` (`PMID: 18754654`, `19584227`): **Mouse 77–78%**, **Dog 71%** (`CL = 11.9 mL/min/kg`, `t1/2 = 3.5 h`, `Vdss = 2.91 L/kg`), **Rat 30%**, **Rhesus monkey 20%**. Human liver microsome stability: **96% remaining** at 30 min (`10 μM`).
- **Human `[14C]` mass balance (`NCT01474668`, 60 mg oral, `PMID: 33938357`):** Rapid absorption (`Tmax < 2 h`); **unchanged pictilisib >86.6%** of circulating radioactivity; **95% total recovery** with **<2% urinary** and **~93%+ fecal/biliary excretion** (in rats/dogs, >40% biliary, primarily metabolized—rat major biliary metabolite: indazole *O*-glucuronide M20 [21%]; dog: piperazine ring-opened M7 [10.8%]). **No glucuronidation/sulfation collapse of parent systemic exposure** (parent dominates circulation), **but oxidative GSH adducts M18/M19 form in rat bile.**
- **Food & gastric pH / PPI DDI (`NCT00999128`, 40 mg crossover, n=31; `PMID: 24099279`, `28748626`):** PopPK `CL/F = 26.0 L/h` (BSV 23%), `Vc/F = 304.9 L`, `Vp/F = 175.9 L`, `Q/F = 13.9 L/h`, `Tlag = 0.47 h`. Median `AUC0-∞`: `1,760` (fasted), `2,070` (fed), `906` (fasted + rabeprazole), `1,180 ng·h/mL` (fed + rabeprazole) → `3.43, 4.03, 1.76, 2.30 μM·h`. High-fat meal delays `Tmax` (2→4 h; `Ka` −89%), GMR fed/fasted `AUC0-∞ = 1.28 (1.08–1.51)`, `Cmax = 0.87 (0.70–1.06)`. **Rabeprazole (PPI) cuts fasted `Cmax` by 69% (`GMR 0.31 [0.21–0.46]`) and `AUC0-∞` by 54% (`GMR 0.46 [0.35–0.61]`)**; fed + PPI GMR `AUC0-∞ = 0.57 (0.50–0.65)`, `Cmax = 0.43 (0.37–0.50)`. Relative `F` dropped from `100%` (fasted, BSV 27%) to **`42.9%` (BSV 64%)** with PPI. At 340 mg fasted, PBPK predicts **78% `Fa`** (dropping to **12%** at gastric pH 5).
- **CYP3A4 DDI:** `NCT01240226` (tablet relative BA + ketoconazole DDI, n=22, completed 2010) has **no posted results or peer-reviewed paper retrieved**; CYP3A4 DDI fold-change remains unverified.
- **CNS/BBB penetration (`PMID: 20522663`, `24754926`):** **Dual substrate of P-gp (ABCB1) and BCRP (ABCG2).** Mouse brain:plasma ratio = **`0.02–0.06`** (`<0.03` in non-tumor brain), **30× higher** in `Mdr1a/b⁻/⁻ Bcrp1⁻/⁻` knockout mice; **0% p-AKT suppression in wild-type brain**. Effectively CNS-excluded across an intact BBB.

### 4.2 Unbound Plasma `Cmax,u` vs. Potency & Predicted NLRP3 `Kd`
Human first-in-human PK from **Sarker et al., 2015** (`PMID: 25370471`, `PMC4287394`, Table 3, geometric means; `t1/2 = 13.1–24.1 h`). **Exact human `fu,p` is not reported in the open-access primary clinical papers retrieved**; Yang et al., 2022 (`PMID: 36014303`) measured HSA Sudlow Site I binding `Ka ≈ 10⁵ M⁻¹` (moderate-to-high binding). A sensitivity range (`fu = 0.02, 0.05, 0.10`) is shown below:

| Regimen (Sarker 2015) | Total `Cmax` (`μM` / `ng/mL`) | `AUC0-24` (`h·μM`) | `t1/2` (h) | `Cmax,u` (nM) at `fu = 0.02 / 0.05 / 0.10` | `Cmax,u / PI3Kα IC50` (3 nM) | `Cmax,u / Pred. NLRP3 Kd` (253 nM, 310 K) | hERG Margin (`64 μM / Cmax,u`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **15 mg QD (D1, low, n=4)** | `0.112` / `57.5` | `0.98` | `19.2` | `2.2 / 5.6 / 11.2` | `0.7 / 1.9 / 3.7×` | **`0.01 / 0.02 / 0.04×`** | `5,714–28,571×` |
| **330 mg QD (D1, RP2D, n=17)** | `1.52` / `781` | `14.4` | `15.7` | `30.4 / 76.0 / 152` | `10.1 / 25.3 / 50.7×` | **`0.12 / 0.30 / 0.60×`** | `421–2,105×` |
| **330 mg QD (D15, RP2D, n=17)** | `2.07` / `1,063` | `22.8` | — | `41.4 / 104 / 207` | `13.8 / 34.5 / 69.0×` | **`0.16 / 0.41 / 0.82×`** | `309–1,546×` |
| **340 mg QD (D15, FERGI P1, n=6)** | `1.95` / `1,002` | `16.5` | `20.9` (D1) | `39.0 / 97.5 / 195` | `13.0 / 32.5 / 65.0×` | **`0.15 / 0.39 / 0.77×`** | `328–1,641×` |
| **450 mg QD (D15, >MTD, n=3)** | `2.64` / `1,356` | `23.5` | `15.0` (D1) | `52.8 / 132 / 264` | `17.6 / 44.0 / 88.0×` | **`0.21 / 0.52 / 1.04×`** | `242–1,212×` |

**Quantitative interpretation:** Even at the toxic oncology MTD (`330–340 mg QD`), unbound `Cmax,u` barely approaches predicted NLRP3 `Kd` (`0.15–0.82×` at 310 K; `0.28–1.51×` at 298 K) while **saturating PI3Kα/δ at 13–69× their `IC50`**, driving systemic >90% p-AKT suppression (`AUC > 20 h·μM`, `PMID: 25370471`). A non-toxic sub-PI3K dose (`<15 mg QD`) leaves NLRP3 essentially unengaged (**<0.04× `Kd`**).

---

## 5. Clinical Safety & Toxicology Matrix

| Risk Domain | Finding / Clinical Incidence | Severity | Source |
| :--- | :--- | :---: | :--- |
| **Cutaneous / DLT Rash** | Gr 3 maculopapular rash covering 70–80% BSA (DLT: 2/3 at 450 mg, 1/7 at 330 mg, 1/6 Japanese 340 mg). FERGI P1: maculopapular 9% Gr3, rash 7% Gr3, generalised 3% Gr3; P2 (260 mg): rash 7% Gr3, 10% disc. | **HIGH (DLT)** | `PMID: 25370471`, `27565810`, `27155741` |
| **GI / Colitis** | FERGI P1: diarrhea **7% Gr3 + 1% Gr4** (10% dose red., 3% disc.); colitis **3% Gr3** (incl. infectious); P2: diarrhea **10% Gr3** (7% disc.). | **HIGH** | `PMID: 27155741` |
| **DILI / Hepatotoxicity & Reactive Metabolites** | FERGI P1: **ALT ↑ 4% Gr3 + 1% Gr4** (vs 1% placebo), **AST ↑ 3% Gr3 + 1% Gr4** (3% disc.); **GSH conjugates (M18/M19)** via *N*-hydroxylated indazole bioactivation in rat bile. | **HIGH** | `PMID: 27155741`, `33938357` |
| **Metabolic / Endocrine** | Mean **3.58× insulin** and **1.18× glucose** surge at 1 h post-dose (Ph1, n=1 Gr4 hyperglycemia); FERGI P1 hyperglycemia **18% all-grade vs 8%**, **3% Gr3 + 1% Gr4**. | **HIGH (on-target PI3Kα)** | `PMID: 25370471`, `27155741` |
| **Pulmonary (Pneumonitis)** | FERGI P1: **8% (7/89) vs 1% (1/79) placebo**, 3% discontinuation; Gr3 pneumonitis also in Phase 1 (340 mg). | **HIGH** | `PMID: 27155741`, `25370471` |
| **Immunosuppression / Infection** | Potent `PI3Kδ/γ` blockade; FERGI P1 SAEs included oral candidiasis, infectious colitis, bronchopneumonia, pneumonia, paratyphoid fever, Gr3–4 neutropenia (3%). | **MOD–HIGH** | `PMID: 27155741` |
| **hERG / Cardiac / QTc** | **hERG patch-clamp `IC50 = 64 μM`** (>300× free margin). Low intrinsic QT risk; combo SAEs (AF, cardiac arrest, stress cardiomyopathy) occurred with cobimetinib (`NCT00996892`). | **LOW** (monotherapy) | `CHEMBL240`, `NCT00996892` |
| **Trial Terminations & Combo Mortality** | `NCT01918306` terminated (*"excessive toxicities, lack of efficacy"*). `NCT00960960` (`PMID: 30185228`): 72.5% Gr≥3, 30.4% SAE, 2.9% fatal. `PMID: 28992562`: 86.4% Gr≥3, 84.8% SAE, 13.6% deaths (chemo combo). | **FATAL/DISCONTINUED** | ClinicalTrials.gov, `PMID: 30185228`, `28992562` |
| **Carcinogenicity / Repro** | No formal 2-yr carcinogenicity or reproductive label (never approved); mechanism-based teratogenicity/embryotoxicity risk for PI3K/AKT inhibitors. | **UNCHARACTERIZED** | OpenFDA (not approved) |

*Positive aging footnote:* Endicott et al. (`PMID: 33048163`) showed pictilisib boosts hepatic chaperone-mediated autophagy (CMA) in mice—again via class I PI3K inhibition, not an NLRP3-specific mechanism, and not rescuable from clinical toxicity.

---

## 6. Strategic Recommendation

- **Reject intact GDC-0941 (`REJECTED_CLINICAL_SAFETY`)** from all OpenAgingLab experimental aging/NLRP3 repurposing pipelines. It fails safety for chronic *and* intermittent dosing, lacks an FDA/EMA label or OTC route, cannot cross an intact BBB, has reactive indazole bioactivation, and is confounded in cell assays by published upstream PI3K→NLRP3 suppression (`PMID: 34162771`).
- **Only valid follow-up (medicinal chemistry, not repurposing):** Use the docked pose (`ALA227/228, ARG578, PHE575, GLU629`) purely as a **de novo starting hypothesis** after first proving direct cell-free engagement (recombinant NLRP3 ATPase/SPR/DSF); any redesign must **ablate the morpholine–thienopyrimidine PI3K hinge motif** and **replace the *N*-hydroxylation-prone indazole ring**, or pivot to clinical-stage selective NLRP3 inhibitors (e.g., CRID3/MCC950-class scaffolds).

**Key References:** `PMID: 18754654` (`10.1021/jm800295d`); `PMID: 19584227` (`10.1158/1535-7163.MCT-08-1200`); `PMID: 20522663` (`10.1124/dmd.110.034256`); `PMID: 24754926` (`10.1124/dmd.114.057513`); `PMID: 24099279` (`10.1021/mp4005595`); `PMID: 25370471` (`10.1158/1078-0432.CCR-14-0947`); `PMID: 27155741` (`10.1016/S1470-2045(16)00106-6`); `PMID: 27573562` (`10.1093/annonc/mdw320`); `PMID: 27565810` (`10.1007/s10637-016-0382-3`); `PMID: 28748626` (`10.1002/psp4.12228`); `PMID: 28992562` (`10.1016/j.ejca.2017.08.027`); `PMID: 30185228` (`10.1186/s13058-018-1015-x`); `PMID: 31020608` (`10.1007/s10637-019-00776-6`); `PMID: 32571988` (`10.1128/IAI.00190-20`); `PMID: 33048163` (`10.1083/jcb.202001031`); `PMID: 33938357` (`10.1080/00498254.2021.1923859`); `PMID: 34162771` (`10.1538/expanim.21-0002`); `PMID: 36014303` (`10.3390/molecules27165071`).