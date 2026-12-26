<!-- task_key=deep_red_team:15pgdh_CHEMBL18864:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL18864` (Round 2)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / *HPGD*, `CHEMBL1293255`, UniProt `P15428`, 266 aa)  
**Candidate:** `CHEMBL18864` (`SCHEMBL9212940`, InChIKey `ASTFJODCVHJWJI-UHFFFAOYSA-N`; no verified public CAS)  
**Systematic Name:** 5-[3-(quinolin-2-ylmethoxy)phenyl]-1*H*-tetrazole / 2-((3-(1*H*-tetrazol-5-yl)phenoxy)methyl)quinoline  
**SMILES:** `c1cc(OCc2ccc3ccccc3n2)cc(-c2nn[nH]n2)c1`  
**Prior Verdict:** `PROMISING_NOVEL` (Round 1) -> **Red-Team Verdict: `DOWNGRADE_RISK`**

---

## 1. Executive Summary & Rebuttal of Prior Verdict

`CHEMBL18864` must be **downgraded from `PROMISING_NOVEL` to `DOWNGRADE_RISK`**. The Round 1 rationale—describing it as a clean scaffold *"with safe CysLT1 (Ki 115 nM)"*—is translationally indefensible. `CHEMBL18864` is a **1990 Rorer/Wyeth leukotriene D4 (CysLT1) antagonist** (`PMID:2157009`, `PMID:2104935`) with **zero measured biochemical activity on 15-PGDH**, **15 closer analogs (`>= 0.70` Tanimoto) exhibiting `2.2–85 nM` CysLT1 potency**, **no AMES/hERG/DILI/CYP/PPB data**, and **severe chemotype-level liabilities** inherited from direct siblings (`RG-7152`, `RG-12525`) including **peroxisome proliferation, PPARγ-driven 15-PGDH transcriptional self-antagonism, CYP3A4 inhibition, extreme plasma protein binding (`>99%–99.9%`), and metabolic soft-spot alerts**.

While **composition-of-matter (CoM) patent blocking is NOT established** (1986–1990 Rorer/Wyeth CoM prior art is public domain/expired), that same prior art **precludes standalone CoM IP protection** for the unmodified hit, while active **15-PGDH aging/sarcopenia method-of-use (MoU) filings** create commercial FTO overhang. Chronic systemic aging use is further constrained by 15-PGDH's colorectal **tumor-suppressor role** (`PMID:15574495`, `PMID:36288851`) and the **FDA Boxed Warning** for neuropsychiatric toxicity on the clinical CysLT1 antagonist montelukast.

---

## 2. Chemical Identity, Physicochemical Profile & Structural Biology Audit

| Property / Metric | `CHEMBL18864` | Sibling `CHEMBL19136` | Assessment |
| :--- | :--- | :--- | :--- |
| Formula / MW | `C17H13N5O` / `303.32 Da` | `C18H15N5O` / `317.35 Da` | Lead-like MW; `XFZHNLAPVOHWLM-UHFFFAOYSA-N` for sibling |
| `ALogP` / `PSA` | `2.99` / `76.58 Å²` | `2.92` / `76.58 Å²` | Neutral ALogP masks anionic tetrazole ionization at pH 7.4 |
| `HBA` / `HBD` / `RTB` | `5` / `1` / `4` | `5` / `1` / `5` | `Ro5 = 0`; `Ro3 = N`; `QED = 0.6269` |
| Aromatic Rings / `Fsp3` | `4` / `0.0588` (`1/17` C) | `4` / `0.111` (`2/18` C) | **Flatness alert**: extreme sp2 density drives poor solubility & PPB |
| NP-Likeness | `-1.45` | `-1.39` | Fully synthetic flat heterocycle |
| Docking / MD | `-10.027 kcal/mol`, `1.23 Å`, `-35.8 kcal/mol` | Matched sibling | **No wet-lab 15-PGDH assay**; `max_tanimoto = 0.2029` vs known PGDHi |

**Active-Site & Crystallographic Reality Check (`P15428`, PDB `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`, `12YV`):**  
UniProt `P15428` defines catalytic proton acceptor **`TYR151`**, substrate-binding **`SER138`** and **`GLN148`**, and NAD(+) contacts **`12–20`, `36–37`, `63–65`, `91`, `151–155` (`LYS155`), `186–188`**. Cryo-EM structures of potent inhibitors `SW209415` (`8CVN`, 2.4 Å) and `SW222746` (`8CWL`, 2.9 Å) prove sub-nanomolar affinity depends on exploiting an induced-fit closing lid hinged at **`PHE185` and `TYR217`** (`PMID:36774348`). The `CHEMBL18864` docking pose contacts `SER138_A`, `GLN148_A`, `PHE185_A`, `GLY184_A`, `LEU139_A`, `MET143_A`, `MET213_A`, `THR246_A`, `SER248_A`, and `NAD301_A`, **omitting verified catalytic `TYR151`, `LYS155`, and lid hinge `TYR217`**. Flat 4-ring aromatics frequently earn favorable rigid/docking scores (`-10 kcal/mol`) in hydrophobic NAD(+)-adjacent clefts without achieving induced-fit lid trapping. Note benchmark `SW033291` (`Ki = 0.1 nM`, `IC50 ~ 1.5 nM`; `PMID:26068857`, `PMID:28398755`) requires H-bonding from its chiral sulfoxide to `SER138`/`TYR151` (`PMID:34641449`).

---

## 3. Patent / Freedom-to-Operate (FTO) & Prior-Art Table

| Filing / Publication | Assignee / Source | Scope / Relationship | Status & FTO Risk |
| :--- | :--- | :--- | :--- |
| `PMID:2157009` / `2157010` / `2104935` (1990) | Rorer / Wyeth-Ayerst | `(2-quinolinylmethoxy)phenyl` tetrazoles as LTD4 antagonists (`CHEMBL18864` & series) | **Anticipating prior art**: destroys CoM novelty for `CHEMBL18864` |
| `WO1987005510` / `CA1334092` / `DE3783105` / `AU612569` | Rorer International (Overseas) Inc. | Quinolinyl ether/thioether tetrazoles for hypersensitivity ailments | **Expired (>20 yr statutory term)**: historic CoM public domain (verify national PTEs) |
| `US4874769` (cited in PrepChem for `3-(2-quinolylmethyloxy)benzonitrile` + `NaN3`) | Conflicting web index hit | Synthesis of `SCHEMBL9212940` (`ASTFJODCVHJWJI-UHFFFAOYSA-N`) | **Unverified citation conflict**: automated USPTO snippet mapped nearby record; formal counsel lookup required |
| `WO2013158649` / `WO2015065716` / `WO2016168472` | Case Western Reserve / Rodeo -> **Amgen** (acq. Mar 2021) | Small-molecule 15-PGDH inhibitors (`SW033291` class) & tissue-regeneration MoU | **Low CoM risk** (distinct scaffold); **moderate MoU overlap** on regeneration |
| `WO2020252146` (Blau, Palla, Ho) | Stanford University | Broad MoU: rejuvenating aged tissue / muscle / mitochondrial function by inhibiting 15-PGDH (`PMID:33303683`, `PMID:41308124`) | **HIGH commercial MoU overhang** for aging/sarcopenia/OA claims |
| `WO2021151014` (`MF-300`: `NCT07613684` Ph1, `NCT07921420` Ph2) | Epirium Bio Inc. | Oral 15-PGDH inhibitors for sarcopenia & neuromuscular indications | **Low CoM risk**; **moderate MoU/competitive risk** in sarcopenia |

**FTO Conclusion:** No verified CoM patent blocks `CHEMBL18864` (`DOWNGRADE_RISK`, not `PATENT_BLOCK`). However, **zero CoM exclusivity** exists on the hit, and **Stanford `WO2020252146`** requires formal claim-charting prior to any commercial aging/sarcopenia development.

---

## 4. ChEMBL Close-Analog Selectivity & SAR Trap (`>= 0.70` Tanimoto)

ChEMBL similarity search returned **16 analogs `>= 0.70` Tanimoto** (and 29 `>= 0.60`), originating exclusively from `CHEMBL1124743`, `CHEMBL1124744`, and `CHEMBL1124940` (1990 LTD4 antagonist papers; **58 activity records total**). **CRITICAL FINDING:** **0/16 analogs** (`>=0.70`), **0/13** (`0.60–0.69`), and **0/4 reference LTRAs** (`CHEMBL418551` RG-7152, `CHEMBL21333` pranlukast, `CHEMBL787` montelukast, `CHEMBL603` zafirlukast) have **any** recorded 15-PGDH (`CHEMBL1293255`), hERG (`CHEMBL240`), CYP3A4 (`CHEMBL340`), CYP2C9 (`CHEMBL3397`), CYP2C8 (`CHEMBL3622`), or PPARγ (`CHEMBL235`) data—except zafirlukast CYP2C9 (`Ki = 2,500 nM`, `IC50 = 2,257.5 nM`).

| ChEMBL ID | Tanimoto | Key Structural Delta vs `CHEMBL18864` | gpCysLT1 `Ki` (`CHEMBL5645`) | Functional `IC50` / *In Vivo* `ED50` |
| :--- | :---: | :--- | :---: | :--- |
| **`CHEMBL18864`** | **100.0%** | Parent (`m`-tetrazolyl-phenyl) | **115.0 nM** (`p=6.94`) | `200 nM`*; `90%` ID / `<89%` IG @ `25 mg/kg`; `13%` IG @ `3 mg/kg`; oral anaphylaxis `ED50 = 145 mg/kg` |
| `CHEMBL18833` | 89.6% | `+` benzyloxy-phenyl extension | **5.3 nM** (`p=8.28`) | `20 nM`; oral `ED50 = 28 mg/kg` |
| `CHEMBL18564` | 85.7% | Regioisomeric `-OCH2-` aryl | **16.0 nM** (`p=7.80`) | `45%`/`83%` inh. |
| `CHEMBL279770` | 84.0% | Ethane-linked diaryl analog | **17.0 nM** (`p=7.77`) | `20 nM`; oral `ED50 = 24 mg/kg` |
| `CHEMBL18381` | 82.4% | Stilbene-linked diaryl (`Ro5=1`) | **8.5 nM** (`p=8.07`) | `20 nM`; `15%` inh. |
| `CHEMBL18918` | 80.0% | `p`-phenoxybenzyl extension | **2.2 nM** (`p=8.66`) | **`2.0 nM`**; oral **`ED50 = 2.0 mg/kg`** |
| `CHEMBL418002` | 80.0% | `m`-core / `p`-tetrazole benzyloxy | **10.0 nM** (`p=8.00`) | `12 nM`; oral `ED50 = 6.5–10 mg/kg` |
| `CHEMBL276136` | 76.9% | `m`-core `-CH2O-` `p`-tetrazole | **2.9 nM** (`p=8.54`) | `14 nM` |
| `CHEMBL81578` | 76.6% | *para*-isomer of `CHEMBL18864` | NT | `<28%` inh. |
| `CHEMBL279849` | 74.5% | `+ OMe` diaryl analog | **7.0 nM** (`p=8.15`) | `6.3 nM`; oral `ED50 = 38 mg/kg` |
| `CHEMBL18589` | 73.2% | `+ OMe` isomer | **4.3 nM** (`p=8.37`) | `9.0 nM` |
| `CHEMBL18413` | 73.1% | *ortho*-tetrazole benzyloxy | **20.0 nM** (`p=7.70`) | `19 nM` |
| `CHEMBL18081` | 71.4% | `-OCH2-` tetrazole spacer | **85.0 nM** | `140 nM`* |
| `CHEMBL277831` / `18339` / `18600` | 70.6–73.2% | Extended diaryl ethers | **10–31 nM** | `36–44 nM`; oral `ED50 = 8.0 mg/kg` (`18339`) |

*Data Integrity Catch:* `CHEMBL685586` (`IC50 = 200 nM` for `CHEMBL18864`, `140 nM` for `CHEMBL18081`) is misannotated as **`Homo sapiens` (`CHEMBL2094254`)** in ChEMBL despite explicitly reading *"guinea pig parenchymal strips."* **True human CysLT1 (`CHEMBL1945`) affinity is unmeasured across all 16 analogs.**

**SAR Selectivity Trap:** `CHEMBL18864` is the *weakest* CysLT1 binder (`115 nM`) solely because it is truncated. Virtually every lipophilic/aromatic expansion intended to occupy the 15-PGDH hydrophobic tunnel (`+1` phenyl ring) pushes **CysLT1 `Ki` down to `2.2–17 nM` (7–52× tighter!)**—and the `para`-truncated isomer `CHEMBL81578` lacks potency verification.

---

## 5. Free-Concentration PK Math & Class Safety Liabilities

### 5.1 Hypothetical `Cmax,u` & Off-Target CysLT1 Occupancy (`CHEMBL18864`, MW `303.32`)

Acidic 1*H*-tetrazoles (`pKa ~ 4.5–5.0`) linked to lipophilic `(2-quinolinylmethoxy)aryl` scaffolds are typically **>99% plasma-protein bound** (cf. comparators below). Requiring `Cmax,u = 1×` 15-PGDH `IC50` (unknown) yields:

| Assumed 15-PGDH `IC50` | Required `Cmax,tot` @ `fu = 0.01` | Required `Cmax,tot` @ `fu = 0.001` | gpCysLT1 Occupancy (`Ki = 115 nM`) | Selectivity (`CysLT1/15-PGDH`) |
| :---: | :---: | :---: | :---: | :---: |
| `10 nM` (optimistic) | `1,000 nM` (`0.30 µg/mL`) | `10,000 nM` (`3.03 µg/mL`) | `8.0%` | `11.5×` (borderline) |
| `100 nM` | `10,000 nM` (`3.03 µg/mL`) | `100,000 nM` (`30.3 µg/mL`) | **`46.5%`** | **`1.15×` (dual drug)** |
| `1,000 nM` (realistic hit) | `100,000 nM` (`30.3 µg/mL`) | `1,000,000 nM` (`303 µg/mL`) | **`89.7%`** | **`0.12×` (8.7× inverted)** |
| `10,000 nM` | `1,000,000 nM` (`303 µg/mL`) | `10,000,000 nM` (`3,033 µg/mL`) | **`98.9%`** | **`0.01×` (87× inverted)** |

Guinea pig oral potency (`ED50 = 145 mg/kg` anaphylaxis; `25 mg/kg` ID/IG acute LTD4) allometrically scales (`Km_gp/Km_hu ≈ 0.216`) to **`HED ≈ 31.3 mg/kg` (`~2.2 g` per 70 kg adult)** and **`5.4 mg/kg` (`~378 mg`)**, respectively—implying **high drug-body burden and elevated idiosyncratic DILI risk** (>50–100 mg/day rule-of-thumb) if potency is sub-optimal.

### 5.2 Class Comparator PK, DDI & Toxicology Matrix

| Compound (Chemotype) | Clinical Dose / `Cmax` | PPB (`fu`) | `Cmax,u` & Key Liabilities | Verified Ref |
| :--- | :--- | :---: | :--- | :--- |
| **Montelukast** (`CHEMBL787`, 7-Cl-quinoline) | `10 mg` QD; `353 ng/mL` (`602 nM`; range `307–935 nM`) | `>99%` (`<=0.01`) | `Cmax,u <= 6.0 nM` (`12×` gpCysLT1 `Ki=0.5 nM`); **CYP2C8 `Ki = 9.2–150 nM`** (`Cmax,u/Ki <= 0.65×`); **Mar 2020 FDA Boxed Warning: neuropsychiatric events / suicidality** | FDA label; `CHEMBL787` |
| **Pranlukast** (`CHEMBL21333`, tetrazole) | `225 mg` BID; `~350–650 ng/mL` (`727–1,350 nM`) | `>99%` (`<=0.01`) | `Cmax,u <= 7.3–13.5 nM`; CYP3A4 substrate, rare transaminitis | `CHEMBL21333` |
| **Zafirlukast** (`CHEMBL603`) | `20 mg` BID | `>99%` (`<=0.01`) | **CYP2C9 `Ki = 2.5 µM` / `IC50 = 2.26 µM`**; **severe idiosyncratic DILI / liver failure** | `CHEMBL603` |
| **RG-7152** (`CHEMBL418551`, CAS `107813-63-8`) | Discontinued (`gpKi = 38–42 nM`) | NR | **Peroxisome proliferator**: induces hepatic peroxisomal β-oxidation & PBE (rat/mouse >> gp/monkey, none in dog; clofibric-acid-like *in vitro*) | `PMID:2157009`, `PMID:7982537` |
| **RG-12525** (CAS `120128-20-3`, discontinued) | `100–600 mg` QD Ph1 | **`>99.9%`** (`<0.001`) | **PPARγ agonist (`IC50 ~ 60 nM`)**; **CYP3A4 `Ki = 0.5 µM`** (midazolam AUC ratio `110.6%`/`98.4%` buffered solely by `fu < 0.001`); rodent **hepatocellular hypertrophy, BAT proliferation, reversible estrous arrest, male mouse nephrotoxicity** | `PMID:11269571`, `PMID:8566477` |

**Mechanistic Self-Antagonism Flag:** Because **PPARγ agonism directly induces 15-PGDH transcription** (`PMID:34485865`, rosiglitazone), any residual PPARγ activity shared with `RG-12525`/`RG-7152` would **upregulate 15-PGDH protein expression**, directly opposing enzymatic inhibition *in vivo*.

---

## 6. Structural Alerts, Assay Interference, Toxicity & On-Target Aging Risk

- **Structural Alerts** (manual med-chem audit; local RDKit unavailable; Round 1 reported `PAINS 0`):
  - **`2-Quinolinylmethoxy` benzylic ether**: CYP O-dealkylation soft spot liberating `3-(1H-tetrazol-5-yl)phenol` + **`quinoline-2-carboxaldehyde`** (reactive electrophile -> GSH adducts/DILI); quinoline C2/C4 susceptible to aldehyde oxidase/CYP oxidation.
  - **1*H*-Tetrazole**: **UGT1A3/1A1/2B7-mediated `N2`-glucuronidation** (`PMID:18674515`) driving species-variable clearance and biliary excretion; energetic-safety DSC screening needed before scale-up (not explosive at MW 303, but standard process-safety check).
  - **Flat 4-ring polyaromatic (`Fsp3 = 0.059`)**: high risk of **colloidal aggregation** (false-positive enzymatic inhibition), **fluorescence quenching / optical interference** in NADH 340 nm / coupled 15-PGDH assays, **phototoxicity**, and **DNA intercalation / AMES** (untested!).
- **Missing Safety Battery (All 100% Untested):** **AMES / micronucleus**, **hERG (`KCNH2`) / QTc** (note: anionic tetrazole lowers hERG risk relative to basic amines, but lipophilic planar quinoline mandates patch-clamp confirmation), **DILI / reactive metabolite GSH trapping**, **CYP3A4 / 2C8 / 2C9 IC50 + TDI**.
- **On-Target 15-PGDH Carcinogenesis Constraint:** *HPGD* is a validated **colorectal tumor suppressor** (`PMID:15574495`, *PNAS* 2004); systemic 15-PGDH inhibition accelerates **colon cancer metastasis via EMT upregulation** (`PMID:36288851`, *Anticancer Res* 2022). Any geroscience translation requires **intermittent/pulse or local delivery** (e.g., intra-articular cartilage, `PMID:41308124`, or short-course sarcopenia cycles, `PMID:43176735`), *not* chronic high-dose daily exposure.

---

## 7. Mandatory Gatekeeper De-Risking Plan (Before Advancing)

1. **Biochemical 15-PGDH Assay (Kill Gate):** Test `CHEMBL18864` (plus truncated `para`-isomer `CHEMBL81578`) in orthogonal **detergent-containing (0.01% Triton X-100)** + LC-MS **PGE2->15-keto-PGE2** human `P15428` assay alongside `SW033291` positive control (eliminates aggregation/NADH artifacts). **Stop if `IC50 > 500 nM` or detergent-sensitive.**
2. **Primary Off-Target Counter-Screen:** Measure **human CysLT1 (`CHEMBL1945`)**, **PPARα/γ reporter** (check enzyme-induction self-antagonism), and **SLCO2A1/PGT** (known LTRA off-target). Require **`hCysLT1 / 15-PGDH >= 100×`** and **no PPARγ agonism (`EC50 > 10 µM`)**.
3. **ADMET & Genotox Gate:** Human/rat PPB (`fu`), kinetic solubility pH 7.4, HLM/hepatocyte `t1/2` + **GSH trapping** (monitor `quinoline-2-carboxaldehyde`), **CYP3A4/2C8/2C9 + TDI**, **UGT1A3** phenotyping, **AMES ± S9**, and manual **hERG** patch-clamp.
4. **FTO Gate:** Formal patent counsel verification of `US4874769` mapping and **claim-chart review of Stanford `WO2020252146`** national-phase claims covering aging/sarcopenia MoU. (PubChem returned HTTP 429 during both pre-fetch and retry; confirm CID/Tox21 records once rate limit clears.)