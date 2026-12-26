<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00167 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacokinetics & Target-Exposure Audit: Acalabrutinib (`BROAD_00167`) vs NLRP3

| Field | Value |
| :--- | :--- |
| **Candidate / Task** | `nlrp3_BROAD_00167` (`pk_cmax_audit:nlrp3_BROAD_00167`) |
| **Target** | NLRP3 (`UniProt:Q96P20`, `CHEMBL1741208`) |
| **Molecule** | Acalabrutinib (`ACP-196`, Calquence®), `CHEMBL3707348`, `CAS:1420477-60-6` |
| **SMILES / Physicochem.** | `CC#CC(=O)N1CCC[C@H]1c1nc(-c2ccc(C(=O)Nc3ccccn3)cc2)c2c(N)nccn12` (MW `465.52 g/mol`, ALogP `3.31`, TPSA `118.51 Å²`, HBD `2`, HBA `7`, Ro5 `0`) |
| **Development Stage** | Launched (`Max Phase 4`; FDA NDA `210259` oncology) |
| **Docking Consensus** | `-9.709 kcal/mol` (unvalidated direct NLRP3 docking) |
| **Final Verdict** | **`PK_SAFETY_BLOCK`** *(direct reversible NLRP3: `PK_LOW_EXPOSURE`; covalent BTK indirect axis: `PK_PULSE_ONLY` PD)* |

---

## 1. Executive Summary

At the approved clinical oral dose of **100 mg twice daily (BID)** (no OTC regimen), acalabrutinib exhibits **25%** absolute bioavailability, rapid clearance (`t1/2 = 1.4 h`), high reversible plasma protein binding (**97.5% FDA** vs **99.4% EMA**), and extensive CYP3A4 conversion to its active ring-opened metabolite **ACP-5862** (`M27`, MW `481.52 g/mol`, ~50% BTK potency, `t1/2 = 6.4 h`). Peak unbound parent plasma concentration (`Cmax,u`) is only **30.2 nM** (FDA `fu = 0.025`) or **7.3 nM** (EMA `fu = 0.006`)—well **below** standard direct-target potencies of `100 nM` (`0.073–0.30×`), `1 µM` (`0.0073–0.030×`), and `10 µM` (`0.00073–0.0030×`).

Although acalabrutinib *indirectly* suppresses NLRP3 inflammasome activation via covalent Cys481 blockade of upstream BTK (`IC50 = 3.0–5.1 nM`; **97–99% peak / ≥95% trough PBMC BTK occupancy**; `PMID:34554188`), **zero ChEMBL bioactivities** support direct stoichiometric NLRP3 binding (`CHEMBL1741208`). Crucially, **chronic geroprotective or inflammaging repurposing is hard-blocked on safety grounds** (`PK_SAFETY_BLOCK`): even at 100 mg BID, FDA pooled safety data (`N = 1,764`) report **32% serious/Grade ≥3 infections**, **4.4% major hemorrhage (0.2% fatal)**, **18% second primary malignancies**, **23% Grade 3/4 neutropenia** (`N = 1,029` pool), and **~7% atrial fibrillation/flutter**, precluding both chronic preventive dosing and any dose escalation toward direct NLRP3 concentrations.

---

## 2. Dosing, Formulations & Clinical PK Parameters

| Parameter | Acalabrutinib (Parent) | ACP-5862 / M27 (Active Metabolite) | Source / Notes |
| :--- | :--- | :--- | :--- |
| **Approved Oral Regimen** | `100 mg PO q12h` (BID); Rx only (no OTC) | Formed *in vivo* (~2× parent AUC) | FDA Calquence label (NDA `210259`) |
| **Absolute Bioavailability (`%F`)** | **25%** (geometric mean) | N/A (metabolite) | FDA label; EMA EPAR |
| **Formulation Equivalence** | Tablet (maleate) BE to capsule (free base): fasted `Cmax 537.2 vs 535.7 ng/mL`, `AUCinf 567.8 vs 572.2 ng·h/mL` | Maintained across formulations | `PMID:36029150` (`PMC9804870`) |
| **Food Effect (High-Fat Meal)** | `AUC` unchanged; `Cmax` **↓54%** (`259.0 ng/mL` / `556.3 nM`); `tmax` delayed `1–2 h` | Minimal AUC impact; take w/ or w/o food | FDA label; Health Canada PM |
| **Acid-Reducing Agents (PPI)** | Capsule: omeprazole ↓`AUC` **43%** (avoid). **Maleate tablet**: safe w/ PPIs/H2RAs/antacids (`Cmax 371.9 vs 504.9`, `AUCinf 694.1 vs 559.5–567.8 ng·h/mL`) | Preserved exposure w/ tablet | FDA label; `PMID:36029150` |
| **Steady-State `Cmax,total`** | **563 ng/mL** (CV 29%) = **1,209.4 nM** (`1.21 µM`) | **451 ng/mL** (CV 52%) = **936.6 nM** (`0.94 µM`) | FDA label (100 mg BID) |
| **Steady-State `AUC24h,total`** | **1,843 ng·h/mL** (CV 38%) → `Cavg,ss = 165.0 nM` | **3,947 ng·h/mL** (CV 43%) → `Cavg,ss = 341.5 nM` | FDA label (100 mg BID) |
| **Protein Binding (`PPB` / `fu`)** | **FDA:** `97.5%` (`fu = 0.025`) \| **EMA:** `99.4%` (`fu = 0.006`) | **FDA:** `98.6%` (`fu = 0.014`) \| **EMA:** `98.8%` (`fu = 0.012`) | Regulatory assay discrepancy; B:P = `0.8` (parent), `0.7` (ACP-5862) |
| **Volume of Distribution (`Vss`)** | `34 L` (IV microtracer); `~101 L` apparent `Vss/F` | N/A | FDA label; EMA EPAR |
| **Clearance (`CL/F`)** | `~159 L/h` (label; popPK models vary `≥70 L/h`) | Predominantly CYP3A4-cleared | FDA label; `PMID:30556110` |
| **Terminal Half-Life (`t1/2`)** | **1.4 h** (CV 50%; early capsule ~0.9 h) | **6.4 h** (CV 37%; ~6.9 h early summary) | FDA label |
| **Metabolism & Pathways** | Primary: **CYP3A4** oxidation (→ ACP-5862); minor: **GSH/cysteine conjugation** (butynamide) & **amide hydrolysis**; negligible UGT | Further CYP3A4 metabolism; ~50% BTK potency vs parent | `PMID:30442651` |
| **Excretion (100 mg `14C` Mass Balance)** | **84% feces**, **12% urine** (`<2%` unchanged overall; `<1%` unchanged in urine) | Biliary/fecal predominant | FDA label; `PMID:30442651` |
| **CYP3A4 DDIs & Organ Impairment** | **Itraconazole:** `Cmax` **↑3.9×**, `AUC` **↑5.1×**. **Rifampin:** `Cmax` **↓68%**, `AUC` **↓77%**. **Child-Pugh:** A `1.9×`, B `1.5×`, **C `5.3×`** AUC (avoid). **eGFR ≥30:** no adj. (`<30` unstudied) | Opposite formation/clearance shift | FDA label |

*Note on dose proportionality:* `Cmax` and `AUC` scale proportionally across `75–250 mg`. Population PK analyses across B-cell malignancies including MCL (`ECHO`, `PMID:43045861`) and CLL (`PMID:30556110`) confirm high clearance and minimal renal contribution.

---

## 3. Unbound Concentration Math & Target-Engagement Ratios

Using `MW(acalabrutinib) = 465.52 g/mol` and `MW(ACP-5862) = 481.52 g/mol` (`C26H23N7O3`):

- **Total molar `Cmax`:**
  - Parent: `(563 ng/mL × 1000) / 465.52 = 1,209.4 nM` (`1.209 µM`)
  - ACP-5862: `(451 ng/mL × 1000) / 481.52 = 936.6 nM` (`0.937 µM`)
- **Unbound `Cmax,u = Cmax,total × fu`:**
  - **Parent (FDA `fu = 0.025`):** `1,209.4 × 0.025 =` **`30.24 nM`** (`0.0302 µM`); `Cavg,ss,u = 4.12 nM`; `C12h,u ≈ 0.13 nM` (decaying from `tmax ≈ 1 h` at `t1/2 = 1.4 h`)
  - **Parent (EMA `fu = 0.006`):** `1,209.4 × 0.006 =` **`7.26 nM`** (`0.0073 µM`); `Cavg,ss,u = 0.99 nM`
  - **ACP-5862 (FDA `fu = 0.014`):** `936.6 × 0.014 =` **`13.11 nM`** (`0.0131 µM`); `Cavg,ss,u = 4.78 nM`
  - **ACP-5862 (EMA `fu = 0.012`):** `936.6 × 0.012 =` **`11.24 nM`** (`0.0112 µM`); `Cavg,ss,u = 4.10 nM`
- **Combined Free Pool (Direct-NLRP3 upper bound, assuming equipotent metabolite):**
  - FDA `fu`: `30.24 + 13.11 =` **`43.35 nM`** | EMA `fu`: `7.26 + 11.24 =` **`18.50 nM`**
- **BTK-Potency-Adjusted Free Pool (`parent + 0.5 × ACP-5862`):**
  - FDA `fu`: `30.24 + 6.56 =` **`36.79 nM`** | EMA `fu`: `7.26 + 5.62 =` **`12.88 nM`**
- **Stress Scenarios (Parent, FDA `fu = 0.025`):**
  - High-fat meal (`Cmax` ↓54%): `556.3 × 0.025 =` **`13.91 nM`**
  - Strong CYP3A inhibitor (itraconazole, `3.9× Cmax`): **`117.9 nM`** *(even extreme contraindicated DDI barely clears `100 nM`)*

| Free-Exposure Metric | `Cmax,u` (nM) | Ratio vs `3 nM` (BTK biochem.) | Ratio vs `100 nM` (NLRP3) | Ratio vs `1 µM` (NLRP3) | Ratio vs `10 µM` (NLRP3) | Time > `3 nM` (or `6 nM` M27) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Parent — FDA `fu=0.025`** | **30.24** | `10.1×` | **`0.302×`** | **`0.030×`** | **`0.0030×`** | `4.67 h` |
| **Parent — EMA `fu=0.006`** | **7.26** | `2.42×` | **`0.073×`** | **`0.0073×`** | **`0.00073×`** | `1.78 h` |
| **ACP-5862 — FDA `fu=0.014`** | **13.11** | `4.37×` *(2.19× eq.)* | `0.131×` | `0.013×` | `0.0013×` | `7.22 h` *(>6 nM)* |
| **ACP-5862 — EMA `fu=0.012`** | **11.24** | `3.75×` *(1.87× eq.)* | `0.112×` | `0.011×` | `0.0011×` | `5.80 h` *(>6 nM)* |
| **Sum (Parent+M27) — FDA `fu`** | **43.35** | `14.4×` *(12.3× eq.)* | **`0.434×`** | **`0.043×`** | **`0.0043×`** | Transient peak |
| **Sum (Parent+M27) — EMA `fu`** | **18.50** | `6.17×` *(4.29× eq.)* | **`0.185×`** | **`0.019×`** | **`0.0019×`** | Transient peak |

**Key takeaway:** For *any* reversible direct NLRP3 potency ≥`100 nM`, **clinical free concentrations never reach `IC50`**—not even summing parent + ACP-5862, and not even under maximal CYP3A4 blockade. Achieving `Cmax,u = 1 µM` directly would require ~**33×–138×** higher dosing (`~6.6–27.5 g/day`), which is catastrophically toxic.

---

## 4. Mechanistic Deconvolution & Kinase Selectivity (`CHEMBL3707348`)

1. **Direct NLRP3 Binding (`Q96P20`, `CHEMBL1741208`):** **0 bioactivity entries** in ChEMBL for acalabrutinib. Its **2-butynamide Michael acceptor** (`CC#CC(=O)N1...`) is engineered for irreversible covalent engagement of **BTK Cys481**; docking scores (`-9.709 kcal/mol`) against NLRP3 do not distinguish reactive warhead geometry or establish stoichiometric NACHT-domain binding.
2. **Indirect BTK → NLRP3 Axis (Validated Biology):** BTK physically interacts with NLRP3 and operates a **phospho-tyrosine switch** in the PYD–NACHT linker domain (`PMID:34554188`, `PMC8480672`). Covalent BTK inhibition by acalabrutinib blocks NLRP3 tyrosine phosphorylation, ASC speck assembly, and IL-1β release—underpinning preclinical efficacy in sepsis (`PMID:33162995`, `PMID:31552054`), hemorrhagic shock (`PMID:35129479`), cisplatin renal/testicular injury (`PMID:39938312`), and cardiovascular remodeling (`PMID:41662453`). However, BTK inhibitors can also blunt metabolic inflammation *independently of BTK* in obese mice (`PMID:39017678`), highlighting off-target confounding at high preclinical doses.
3. **Human Whole-Blood vs Biochemical Selectivity (ChEMBL verified):**

| Target (`ChEMBL ID`) | Assay Type | Potency (`IC50`, nM) | Selectivity Note |
| :--- | :--- | :---: | :--- |
| **BTK** (`CHEMBL5251`) | Recombinant human biochemical (IMAP / Z'-LYTE) | `3.0–5.1` (`19–23.5` full-length) | Covalent primary target; `97–99%` peak / `≥95%` trough PBMC occupancy at `100 mg BID` |
| **BTK** (`CHEMBL5251`) | THP-1 myeloid (FcγR IL-8) / Whole-blood B-cell CD69 / Basophil CD63 | `24.0` / `198.0` / `296.9–747.0` | Cellular matrix shift; whole-blood `IC50` exceeds `Cmax,u` (`7.3–30.2 nM`) but covalent binding accumulates |
| **ERBB4** (`CHEMBL3009`) | Recombinant catalytic domain | `16.0` | Notable Cys-bearing off-target |
| **TEC** (`CHEMBL4246`) / **BMX** (`CHEMBL3834`) | Recombinant Z'-LYTE | `29.0` (`126`) / `46.0` (`598`) | Moderate TEC-family cross-inhibition (platelet/bleeding relevance) |
| **TXK** (`CHEMBL4367`) / **ERBB2** (`CHEMBL1824`) | Recombinant Z'-LYTE | `368.0` / `1,000` | Spared at clinical `Cmax,u` |
| **EGFR** (`CHEMBL203`) / **ITK** (`CHEMBL2959`) / **JAK3** (`CHEMBL2148`) / **BLK** (`CHEMBL2250`) | Recombinant biochemical | `>1,000` (`>2,000–30,000`) | Improved selectivity vs ibrutinib |
| **GP6** (`CHEMBL3308912`) | Human whole-blood platelet aggregation | `1,210` | Partial contributor to bleeding risk |

---

## 5. BBB Penetration, Transporters & CSF Data

- **Transporters (FDA Label):** Both acalabrutinib and ACP-5862 are **P-gp (`ABCB1`) and BCRP (`ABCG2`) substrates** (weak intestinal BCRP inhibitor; **not** substrates/inhibitors of OAT1, OAT3, OCT2, OATP1B1, or OATP1B3).
- **Preclinical Distribution:** Rodent brain-to-plasma exposure ratio is **~3–4%** for parent drug due to active P-gp efflux at the BBB.
- **Human CSF Data (`NCT04462328`, Phase 1 PCNSL, acalabrutinib + durvalumab; Nizamuddin et al., ASH 2024):**
  - *Unit-reporting caveat:* Primary ASH/PMC abstract text prints median CSF values as **`4.6 ng/dL`** (range `2.75–10.6 ng/dL`) for parent and **`7.06 ng/dL`** for ACP-5862, while secondary summaries cite `ng/mL`. Exact conversions under both interpretations:
    - **If `ng/dL` (as printed):** Parent = **`0.099 nM`**, ACP-5862 = **`0.147 nM`** (negligible for any direct CNS NLRP3 target).
    - **If `ng/mL` (possible typo):** Parent = **`9.88 nM`**, ACP-5862 = **`14.66 nM`** (still **~7–10× below `100 nM`** and **~68–100× below `1 µM`**).
  - Additional PCNSL trials (`NCT04548648`, `NCT04688151`, `NCT04906902`, `NCT05256641`) and a case report (`PMID:41226558`, `PMC12609679`) explore CNS lymphoma activity where BBB integrity is pathologically disrupted—unlikely to generalize to intact aging brains.

---

## 6. ClinicalTrials.gov Landscape (Aging, Inflammation & Repurposing)

- **Total Registered Trials:** `203` studies on ClinicalTrials.gov (`acalabrutinib`).
- **Neurodegeneration (`Alzheimer`, `Parkinson`, `ALS`, `MS`, `dementia`):** **`0` trials**.
- **True Aging / Longevity / Healthspan:** **`0` trials**. The `15` keyword hits for `aging/longevity/frailty/elderly` are exclusively **elderly or frail oncology cohorts** (e.g., `NCT04963946` frail CLL, `NCT05952024` elderly/frail DLBCL, `NCT06846489` and `NCT05214183` elderly MCL).
- **Acute Hyperinflammation (COVID-19, `6` hits):** Following an uncontrolled observational series (`PMID:32503877`), randomized Phase 2 **CALAVI** trials **failed** primary endpoints of survival free of respiratory failure: **`NCT04346199`** (Global, Day 14: `83.1%` vs `90.9%` BSC alone) and **`NCT04380688`** (US, Day 28: `80.6%` vs `83.9%`); **`NCT04497948`** was terminated.
- **Other Non-Oncology / Safety Studies:** **`NCT05038904`** (Phase 2 peanut anaphylaxis prevention, completed), CV/arrhythmia monitoring (`NCT07283965`, `NCT07923162`, `NCT06211413`), and pivotal oncology benchmarks (`NCT02477696` ELEVATE-RR vs ibrutinib, `PMID:34310172`; `NCT05057494`; `NCT07024706`; `NCT02112526`).

---

## 7. Safety Profile & Final Verdict (`PK_SAFETY_BLOCK`)

Acalabrutinib carries **no FDA Boxed Warning**, yet its chronic Warnings & Precautions (FDA label updated pool **`N = 1,764`**; earlier pool **`N = 1,029`**) are prohibitive for preventive aging/inflammaging therapy:

| FDA Warning / Adverse Event | Incidence (`N = 1,764` / `N = 1,029` Pool) | Geroprotection / Chronic Risk Impact |
| :--- | :--- | :--- |
| **Serious / Grade ≥3 Infections** | **32%** (`N=1,764`; pneumonia `9%`, respiratory `19%`) / `19%` (`N=1,029`) | Opportunistic HBV, fungal, PJP, CMV, PML — unacceptable in older adults |
| **Hemorrhage (Major / Any excl. bruising)** | **4.4% major** (`0.2%` fatal) / `40%` any (`N=1,764`); `3.0%` major (`N=1,029`) | CNS & GI bleeding; worsened by anticoagulants/antiplatelets |
| **Second Primary Malignancies** | **18%** (`10%` NMSC, `9%` solid tumors; `N=1,764`) / `12%` (`N=1,029`) | Severe chronic oncology-grade liability |
| **Grade 3/4 Cytopenias** | Neutropenia **23%**, anemia **8%**, thrombocytopenia **7%** (`N=1,029`); ↓ANC up to `31%` | Requires routine CBC monitoring |
| **Atrial Fibrillation / Flutter** | **~7%** all-grade; **2.2–2.6%** Grade 3/4 | Lower than ibrutinib (`PMID:34310172`) but hazardous in elderly populations |
| **Hepatotoxicity / DILI** | Severe/life-threatening DILI reported; avoid Child-Pugh C (`5.3×` AUC) | Requires baseline & serial LFT surveillance |

**Verdict Rationale — `PK_SAFETY_BLOCK`:** Although covalent pulse engagement (`100 mg BID`) transiently exceeds BTK `IC50` (`2.4–10.1×`) and indirectly modulates NLRP3, **chronic repurposing for aging/NLRP3-driven inflammaging is unequivocally blocked by severe immunosuppression, bleeding, malignancy, cytopenia, and arrhythmia liabilities**—and simultaneously **cannot be dose-escalated** above sub-IC50 unbound plasma (`7.3–30.2 nM`) or CSF levels to engage NLRP3 directly. *Recommended pivot:* pursue selective, non-covalent, reversible **direct NLRP3 NACHT-domain inhibitors** without B-cell/platelet immunosuppression.

---

## 8. Verified References & Identifiers

- **Regulatory / DBs:** FDA Calquence Prescribing Information (NDA `210259`, `label/2017/210259s000lbl.pdf` & updated tablet/capsule labels); EMA EPAR/SmPC (Calquence); `CHEMBL3707348` (acalabrutinib), `CHEMBL5251` (BTK), `CHEMBL1741208` / `UniProt:Q96P20` (NLRP3), `CAS:1420477-60-6`.
- **PubMed / EuropePMC:** `PMID:30442651` (Podoll 2019, `10.1124/dmd.118.084459`); `PMID:30556110` (Edlund 2019, `10.1007/s40262-018-0725-7`); `PMID:36029150` / `PMC9804870` (Sharma 2022, `10.1002/cpdd.1153`); `PMID:26641137` / `PMC4862586` (Byrd 2016, `10.1056/nejmoa1509981`); `PMID:34310172` / `PMC8547923` (Byrd 2021, `10.1200/jco.21.01210`); `PMID:34554188` / `PMC8480672` (Bittner 2021, `10.1084/jem.20201656`); `PMID:32503877` (`10.1126/sciimmunol.abd0110`); `PMID:33162995`; `PMID:31552054`; `PMID:35129479`; `PMID:39017678`; `PMID:39938312`; `PMID:41226558` / `PMC12609679`; `PMID:41662453`; `PMID:41736301` / `PMC13141669`; `PMID:43045861` (`10.1002/bcp.70912`).
- **ClinicalTrials.gov:** `NCT04346199`, `NCT04380688`, `NCT04497948`, `NCT04462328`, `NCT04548648`, `NCT04688151`, `NCT04906902`, `NCT05256641`, `NCT05038904`, `NCT04963946`, `NCT05952024`, `NCT06846489`, `NCT05214183`, `NCT02477696`, `NCT05057494`, `NCT07024706`, `NCT02112526`, `NCT07283965`, `NCT07923162`, `NCT06211413`.