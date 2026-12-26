# OpenAgingLab Tier 1 Primary Audit: Glasdegib (`BROAD_01961`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/geroscience repurposing)*  
**Primary Drug Class:** Oral Smoothened (SMO) receptor antagonist (Hedgehog signaling pathway inhibitor); FDA/EMA-approved oncology agent (**Daurismo**, Pfizer)

---

## 1. Executive Summary

Glasdegib (**PF-04449913**, `CHEMBL2043437`, PubChem `CID: 25166913`) is a potent, launched Hedgehog pathway antagonist (`SMO IC50 = 5.0 nM`, `PMID: 24900436`) approved in combination with low-dose cytarabine (LDAC) for newly diagnosed acute myeloid leukemia (AML) in older/unfit adults. Although virtual docking against **Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`, UniProt `O75116`)** produced a strong consensus score (`-9.838 kcal/mol`; theoretical `Kd ≈ 61.5 nM` at 298 K), glasdegib is **decisively rejected for translational repurposing** on five convergent grounds:

1. **Severe Clinical & Reproductive Safety Liabilities:** FDA **Boxed Warning** for embryo-fetal death/teratogenicity (malformations in rats at **0.6× human `Cmax`**), irreversible **hypospermatogenesis** in male rats (~8× unbound `AUC`), **narrow hERG safety margin** (`IC50 = 3.1 μM` vs. `Cmax,u = 300.9 nM` → **10.3×**, compressing to **7.4×** with CYP3A4 inhibition), and clinically observed **QTc > 500 ms in 5%** of AML patients.
2. **Real-World Non-AML Chronic Tolerability Failure:** In two Phase I/II trials in refractory **sclerotic chronic GVHD (scGVHD)**—a fibrotic niche directly analogous to the approved ROCK2 inhibitor belumosudil—daily glasdegib caused Grade ≥2 muscle cramps in **85%**, alopecia in **50%**, and dysgeusia in **35%** (`PMID: 37698881`, `NCT03415867`); **`NCT04111497` was closed early due to study-drug toxicity** (Grade 3 muscle cramps in **33%**).
3. **Complete Absence of Experimental ROCK2 Evidence & Non-Canonical Pose:** ChEMBL contains **0 records** for `CHEMBL2043437` against ROCK2 (`CHEMBL2973`) or ROCK1 (`CHEMBL3231`), and EuropePMC returns **0 experimental binding/inhibition papers**. Crucially, the docked pose **omits the canonical ROCK2 ATP-hinge residue `MET172`**.
4. **Massive Primary-Target Over-Engagement:** At the standard 100 mg QD clinical dose, `Cmax,u / IC50,SMO = 60.2×` (`Cavg,u / IC50,SMO = 34.5×`), eliminating any pharmacological window to engage a hypothetical off-target kinase without severe chronic Hedgehog blockade.
5. **Restricted Access & Cost:** Patented brand-only prescription oncology drug (~USD 22,700–23,000 per 30 × 100 mg tablets; key exclusivity into 2036), no generic/OTC path, and poor CNS penetration.

---

## 2. Compound Identity, Physicochemical Profile & Target Novelty

| Parameter | Verified Value | Source |
| :--- | :--- | :--- |
| **Name / Codes** | Glasdegib / PF-04449913 / `BROAD_01961` / Daurismo | Task / ChEMBL |
| **ChEMBL / PubChem** | `CHEMBL2043437` / `CID: 25166913` | ChEMBL API / PubChem |
| **CAS Registry Numbers** | Free base: **`1095173-27-5`**; Maleate salt: **`2030410-25-2`** | Chemical registries / Vendor catalogs |
| **Canonical SMILES** | `CN1CC[C@@H](NC(=O)Nc2ccc(C#N)cc2)C[C@@H]1c1nc2ccccc2[nH]1` | Task / ChEMBL |
| **InChIKey** | `SFNSLLSYNZWZQG-VQIMIIECSA-N` | ChEMBL API |
| **Formula / MW** | `C21H22N6O` / **`374.45 g/mol`** | ChEMBL API |
| **Lipophilicity / pKa** | `ALogP = 3.39`; measured `LogD = 2.48`; `pKa = 6.0` | ChEMBL (`CHEMBL2040751`) |
| **Polar Surface / Ro5** | `TPSA = 96.84 Å²` (ChEMBL) / `87.06 Å²` (alternate calc.); `HBA = 4`, `HBD = 3`, `RTB = 3`, `QED = 0.65`, `Ro5 violations = 0` | ChEMBL API |
| **Regulatory Status** | FDA approved **Nov 21, 2018**; EMA approved **Jun 26, 2020** (AML + LDAC); `max_phase = 4.0`, `black_box_warning = 1` | FDA / EMA / ChEMBL |

### PubMed / EuropePMC & ChEMBL Novelty Check vs. ROCK2 (`CHEMBL2973`)
* **Direct ChEMBL Pharmacology (`CHEMBL2043437`, 42 total records):**
  * **Primary target — Smoothened (`CHEMBL6080`, mouse C3H10T1/2 Gli-luciferase reporter w/ human rSHH):** **`IC50 = 5.0 nM`** (`pChEMBL = 8.30`, `CHEMBL2040751`, Munchhof et al. 2012, *ACS Med Chem Lett* 3(2):106–111, DOI `10.1021/ml2002423`, `PMID: 24900436`). Mechanism annotated on human SMO (`CHEMBL5971`) as `ANTAGONIST`.
  * **ROCK2 (`CHEMBL2973`, `O75116`):** **0 records.**
  * **ROCK1 (`CHEMBL3231`):** **0 records.**
  * **hERG (`CHEMBL240`):** **0 records** in ChEMBL (FDA Pharmacology Review reports `IC50 = 3.1 μM`; see Section 5).
  * **Other ChEMBL entries:** `CYP1A2` (`CHEMBL3356`), `CYP2C8` (`CHEMBL3721`), `CYP2C9` (`CHEMBL3397`), `CYP2C19` (`CHEMBL3622`), `CYP2D6` (`CHEMBL289`), `CYP3A4` (`CHEMBL340`) all **`IC50 > 30,000 nM`** (`CHEMBL2040751`); `HDAC6` (`CHEMBL1865`) inactive (`-9.46%`, `-6.7%`, `CHEMBL4808148`); SARS-CoV-2 cellular screens inactive at `10 μM` (`-0.13%` to `-1.6%`).
* **Literature Novelty (PubMed / EuropePMC):** Pre-fetched PubMed novelty query returned `0` hits. EuropePMC strict query `(glasdegib OR "PF-04449913") AND (ROCK2 OR "Rho-associated protein kinase 2" OR "O75116")` returned `9` hits—exclusively broad cGVHD/AML/medulloblastoma reviews and conference abstracts discussing SMO inhibitors alongside approved ROCK2 agents (e.g., `PMID: 42008224`, `PMID: 33636537`, `PMID: 38754066`, `PMID: 36714067`), **not direct ROCK2 binding or inhibition**. Glasdegib is a Class F GPCR/SMO antagonist, not a kinase inhibitor, and no kinome-panel `Kd`/`IC50` activity against ROCK2 has been published.

---

## 3. Structural / Docking Audit & ROCK2 Benchmark Comparison

* **Docking Outputs:** `consensus_kcal = -9.838 kcal/mol` (`conf1 = -10.319`, `conf2 = -9.356`); `contacts = 11`, `polar = 3`, `max_tanimoto = 0.3068`, MD validation `not performed` (`md_verdict = null`).
* **UniProt `O75116` Residue Mapping (1,388 aa):** Verified directly against canonical human ROCK2:
  * **P-loop (G-rich loop, `VKVIGRGAFGEVQL`, res. 95–108):** `ARG100`, `GLY101`, `ALA102`, `PHE103` (4 contacts).
  * **β3 catalytic lysine (`YAMK`, res. 118–121):** `LYS121`.
  * **Hydrophobic/αC back-pocket region (`DSAFFWE`, res. 133–139):** `PHE136`.
  * **Gatekeeper (`LYMVM`, res. 165–169):** `MET169`.
  * **Catalytic loop / DFG (`VKPDNMLL...ADFGTC`, res. 215–236):** `ASP218`, `LEU221`, `ASP232` (DFG-Asp).
  * **Critical Structural Red Flag:** **Canonical hinge residue `MET172` (motif `EYMPGG`, res. 170–175) is ABSENT from the contact list.** Virtually all validated ATP-competitive ROCK2 inhibitors anchor via key H-bonds to the backbone of `MET172` (and often `GLU170`). Rigid docking of a planar 3-HBD benzimidazole–urea without explicit hinge constraints or MD stability testing is highly prone to false-positive P-loop/DFG scoring.

### Approved / Clinical ROCK2 Comparator Benchmarks (Verified Live in ChEMBL)

| Compound | ChEMBL ID | ChEMBL Max Phase | Regulatory Context | ROCK2 Potency (`CHEMBL2973`) |
| :--- | :--- | :--- | :--- | :--- |
| **Belumosudil** | `CHEMBL2005186` | `4.0` | FDA approved (cGVHD, oral) | `Ki = 100–105 nM`; `IC50 = 60–105 nM` |
| **Netarsudil** | `CHEMBL4594250` | `4.0` | FDA/EMA approved (glaucoma, topical) | `Ki = 1.0–4.2 nM`; `IC50 = 11.2 nM` |
| **Ripasudil** | `CHEMBL3426621` | `3.0` *(JP approved)* | Topical ophthalmic (glaucoma) | `IC50 = 3.8–197 nM`; `Kd = 83 nM` |
| **Fasudil** | `CHEMBL38380` | `3.0` *(JP/CN approved)* | IV (cerebral vasospasm) | `IC50 = 400–1,900 nM` |
| **Glasdegib** | `CHEMBL2043437` | `4.0` *(for SMO/AML)* | Oral oncology (**Daurismo**) | **None measured (0 ChEMBL records)** |

---

## 4. Human Oral Pharmacokinetics & Free-Concentration Engagement Math

### Verified Human PK Profile (`100 mg PO QD`, Daurismo FDA/EMA Labels & Primary Studies)

| PK Parameter | Value | Notes / Source |
| :--- | :--- | :--- |
| **Absolute Oral Bioavailability (`%F`)** | **`77.12%`** (90% CI `71.83–82.81%`) | Fasting crossover (`NCT03270878`, `PMID: 30977980`); label states mean `77%` |
| **Steady-State `Cmax` (total)** | **`1,252 ng/mL`** (44% CV) = **`3,343.6 nM` (`3.344 μM`)** | Cancer patients, 100 mg QD (`MW = 374.45`) |
| **Steady-State `AUCτ` / `Cavg` (total)** | **`17,210 ng·h/mL`** (54% CV) → `Cavg = 1,915.0 nM` | 24 h dosing interval (`717.1 ng/mL`) |
| **Human Plasma Protein Binding / `fu`** | **`91%` bound (`fu = 0.09` label; `0.091` ChEMBL)** | No saturation noted clinically |
| **Unbound `Cmax,u` / `Cavg,u` (100 mg QD)** | **`300.9 nM`** / **`172.4 nM`** | `304.3 nM` if using `fu = 0.091` |
| **`Tmax` / `t1/2` / `Vz/F` / `CL/F`** | `1.3–1.8 h` / **`17.4 ± 3.7 h`** / `188 L` (20% CV) / `6.45 L/h` (25% CV) | Patients; HV `t1/2` `14.3 h` PO / `13.8 h` IV (`PMID: 30977980`) |
| **Metabolism & Excretion** | Major **`CYP3A4`**; minor `CYP2C8`, `UGT1A9`. Urine `49%` (`17%` unchanged); feces `42%` (`20%` unchanged) | FDA label / EMA EPAR; `HLM CLint = 6.3 mL/min/kg` |
| **Food Effect (High-Fat Meal)** | `Cmax -31%` (`Cmax,u ≈ 207.6 nM`), `AUCinf -16%` | Not clinically meaningful per FDA label |
| **CYP3A4 DDI (Ketoconazole / Rifampin)** | Keto: **`AUC 2.4×`**, **`Cmax 1.4×`** (`Cmax,u ≈ 421.3 nM`); Rif: **`AUC -70%`**, **`Cmax -35%`** (`Cmax,u ≈ 195.6 nM`) | FDA label |
| **Renal Impairment (`PMID: 33388951`)** | Moderate (eGFR 30–59) & Severe (15–29): **`AUC0-inf ≈ 2.1×`** (+110%) | Unstudied in ESRD; monitor QTc in severe RI |
| **Hepatic Impairment (`PMID: 33356019`)** | Child-Pugh B: `AUCinf,u GMR 118.1%`, `Cmax,u 101.1%`; Child-Pugh C: `AUCinf,u 116.3%`, `Cmax,u 89.2%` | Single 100 mg PO (`NCT03627754`) |
| **CNS / BBB Penetration** | **Minimal / Poor** | Caco-2 `Papp A→B = 5.98`, `B→A = 15.6 × 10⁻⁶ cm/s` (**efflux ratio `2.61`**); *in vitro* **P-gp/BCRP substrate**; GEINO 1602 glioblastoma trial (`NCT03466450`, `PMID: 41345097`) failed 60% 15-mo OS futility threshold (`52.1%` at RP2D `75 mg/day`) |

*(Preclinical reference: rat `F = 33%`, dog `F = 68%`, rat `CLint = 67 mL/min/kg`, `CHEMBL2040751`. Unlike polyphenols, oral absorption is NOT the limiting barrier—toxicity and target mismatch are.)*

### Free-Concentration (`Cmax,u`) vs. Target / Safety Potency Ratios

Using `Cmax,u = 300.9 nM` (`Cavg,u = 172.4 nM`) at 100 mg QD (note: hypothetical docking `Kd = exp(ΔG / RT)` assumes perfect rigid binding accuracy and routinely overstates kinase affinity by 10–1000× when hinge H-bonds are missing):

| Reference Endpoint | Concentration | Ratio (`Cmax,u / Endpoint` or `Margin`) | Translational Interpretation |
| :--- | :--- | :--- | :--- |
| **On-target Human/Mouse SMO (`IC50`)** | `5.0 nM` (`CHEMBL6080`) | **`60.2×`** (`Cavg,u / IC50 = 34.5×`) | **Massive Hedgehog pathway saturation** at clinical dose; drives on-target toxicity |
| **Hypothetical ROCK2 `Kd` (`-9.838`, 298 K)** | `61.5 nM` *(conf1 `27.3`, conf2 `138.7`)* | `4.9×` *(2.6× at 310 K, `Kd = 116.9 nM`)* | **Unvalidated artifact** — `MET172` hinge absent; 0 ChEMBL records |
| **Realistic Weak Off-Target Kinase (`IC50`)** | `1,000 nM` / `10,000 nM` | `0.30×` / `0.030×` | Insufficient free coverage even at toxic 100 mg QD |
| **hERG (`CHEMBL240`, FDA Review)** | **`3,100 nM`** | **`10.3×` safety margin** *(keto: **`7.4×`**; total `Cmax`: **`0.93×`**)* | **FAIL** vs. conventional `≥30×` cardiac repolarization margin |

**Key Pharmacologic Catch-22:** Lowering the dose 10-fold (e.g., to `10 mg QD`, `Cmax,u ≈ 30 nM`) would still engage SMO at **~6× `IC50`** (~86% theoretical receptor occupancy) while stripping away any plausible off-target kinase coverage. No dose yields selective ROCK2 engagement over SMO.

---

## 5. Comprehensive Clinical Safety & Toxicology Matrix

| Safety Domain | Verified Finding / Quantitative Data | Severity / Risk |
| :--- | :--- | :--- |
| **FDA Boxed Warning** | **Embryo-Fetal Toxicity** (`black_box_warning = 1`): severe birth defects & embryo-fetal death; mandatory pregnancy test, female & male condom contraception (incl. post-vasectomy), and **30-day post-dose ban on blood & semen donation** | **CRITICAL** |
| **Reproductive / Fertility Tox** | Rat malformations `≥10 mg/kg` (**0.6× human `Cmax`**); rat embryo-fetal lethality `50 mg/kg` (**4× unbound `Cmax`**); rabbit 100% resorption `≥5 mg/kg` (**3× human `AUC`**). Male rat **irreversible hypospermatogenesis** & reversible testicular degeneration `≥50 mg/kg/day` (**~8× unbound `AUC`**) | **CRITICAL** |
| **hERG / QT Prolongation** | *In vitro* hERG **`IC50 = 3.1 μM`** (20.4% @ 1 μM, 49.7% @ 3 μM, 78.5% @ 10 μM). Modeled `ΔQTc = +5.30 ms` (95% CI `4.40–6.24 ms`). BRIGHT AML 1003 (`n=98`): **`QTc > 500 ms` in 5%**, **`ΔQTc > 60 ms` in 4%**. Interrupt if `QTc > 500 ms` | **HIGH** |
| **Chronic Non-AML Tolerability (`PMID: 37698881`)** | Refractory scGVHD Phase I/II: GETH-TC (`NCT03415867`, `n=20`): **G≥2 muscle cramps 85%**, **alopecia 50%**, **dysgeusia 35%**, DLT = G3 cramps, **MTD dropped to 50 mg/day**. FHD (`NCT04111497`, `n=15`): **G3 muscle cramps 33%**; **terminated early due to drug side effects** | **CRITICAL (deal-breaker for aging)** |
| **AML Pivotal Trial (`BRIGHT AML 1003`, `PMID: 30555165`)** | Glasdegib + LDAC: anemia **43%** (G≥3 41%), febrile neutropenia **31%** (serious 29%), thrombocytopenia **30%**, dysgeusia **21%**, muscle spasms **15–22.6%**, alopecia `<10%`. Confounded by AML/LDAC background | **HIGH** |
| **Hepatic / LFTs (DILI)** | Within first 90 days of BRIGHT AML 1003: **AST↑ ~80% all-grade (G3–4 ~28%)**, **ALT↑ ~24% all-grade (G3–4 0–3%)**, with some late Grade ≥3 ALT progression | **MODERATE–HIGH** |
| **Genotoxicity / Carcinogenicity** | Negative in Ames, *in vitro* human lymphocyte chromosomal aberration, and *in vivo* rat bone marrow micronucleus assays. **Carcinogenicity studies not conducted** (oncology waiver) | **UNKNOWN (chronic)** |
| **DDI / CYP Liability** | Sensitive **`CYP3A4`** substrate (avoid strong inhibitors/inducers; azole antifungals & QT-prolonging drugs pose compounded torsadogenic risk). Not a potent direct CYP inhibitor (`IC50 > 30 μM` across 6 isoforms) | **MODERATE–HIGH** |

---

## 6. Commercial Access, Generic Status & Final Recommendation

* **Commercial / OTC Availability:** **Rx-only brand-name oncology drug** (Daurismo, Pfizer; 25 mg & 100 mg tablets). **No generic equivalent approved.** Key US patent/exclusivity protection (e.g., crystalline form US 11,168,066) runs until **April 13, 2036**. Benchmark retail/cash price for 30 × 100 mg tablets: **~USD 22,700–23,000/month** (~USD 750+/tablet).
* **Research Reagent Vendors (Preclinical In Vitro Use Only):** Widely available for laboratory validation only — e.g., MedChemExpress `HY-16391` (**USD 110 / 5 mg**, **USD 185 / 10 mg**, **USD 930 / 100 mg**); Selleckchem `S7160` (**USD 157 / 5 mg**, **USD 547 / 25 mg**).
* **Relevant Trials (ClinicalTrials.gov):** `NCT01546038` (BRIGHT AML 1003, `PMID: 30555165`), `NCT03416179`, `NCT01842646`, `NCT01286467`, `NCT02367456`, `NCT02430545`, `NCT03415867` / `NCT04111497` (scGVHD, latter terminated for toxicity, `PMID: 37698881`), `NCT03466450` (glioblastoma, `PMID: 41345097`).

**Final Auditor Disposition (`REJECTED_CLINICAL_SAFETY`):** Do **not** advance glasdegib for ROCK2 aging/fibrosis repurposing or intermittent pulse regimens. Even outside AML, Hedgehog-mediated musculoskeletal/cutaneous toxicities forced early termination of `NCT04111497`, and combined with embryo-fetal teratogenicity, irreversible male reproductive toxicity, narrow hERG margin (`10.3×`), absent `MET172` hinge docking contact, zero ROCK2 assay evidence, and 60× SMO over-engagement, the risk–benefit ratio is unequivocally unacceptable. Redirect OpenAgingLab resources toward bona fide, hinge-verified, isoform-selective ROCK2 scaffolds (e.g., belumosudil analogs, `CHEMBL2005186`).