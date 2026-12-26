<!-- task_key=deep_red_team:15pgdh_CHEMBL4435184:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `15pgdh_CHEMBL4435184` (Round 3)

**Verdict: `DOWNGRADE_RISK`** *(with **active literal `PATENT_BLOCK` in CNS/neurodegenerative aging indications** under `US12145922B2` / `EP3442955B1` Claim 15 and **zero composition-of-matter novelty** worldwide).*

---

## 1. Executive Summary & Chemical Identity

`CHEMBL4435184` (`CID 71725026`, `InChIKey: YFXKXPJODMVGSV-UHFFFAOYSA-N`; synonyms `KUC113711N`, `KSC-355-100-020`, `BDBM50528052`) is **`[4-[2-(4-ethylphenoxy)ethyl]piperazin-1-yl]-(1H-indol-2-yl)methanone`** (`C23H27N3O2`, MW `377.49`, `ALogP 3.57` / `XLogP 4.1`, `TPSA 48.57 Å²`, `HBD 1`, `HBA 3`, `RotB 6`, 3 aromatic rings, 0 Ro5 violations, `QED 0.71`).

The prior Round 2 rationale (`PROMISING_NOVEL`) substantially **understates four converging liabilities**:

1. **Zero IP novelty & active CNS method-of-use blocking**: `CHEMBL4435184` originates from the NIH/UNC/KU **ML417 dopamine D3R agonist program** (`PMID:32342685`, `DOI:10.1021/acs.jmedchem.0c00424`, *J. Med. Chem.* 2020) and is linked to granted patent `US11634404B2` (`CHEMBL5729677`). While `US11634404B2` Claim 1 narrows composition-of-matter (CoM) `R1` away from monocyclic phenyl, **active continuation `US12145922B2` Claim 1 (granted 2024-11-19) and `EP3442955B1` Claim 15 literally claim `CHEMBL4435184` for Alzheimer's, dementia, Parkinson's, and cognitive dysfunction**.
2. **Severe close-analog GPCR polypharmacology & poor ADMET/PK**: Across `22` ChEMBL analogs (`>= 70%` Tanimoto), **19/22 are active hD3R agonists** and **`0/73` analogs (`>= 55%` Tanimoto) have any `15-PGDH` bioactivity data**. The closest heavily profiled analog — **ML417 (`CHEMBL4476784`, `CID 27842480`, `4-OMe` swap, T = `81.5%`)** — exhibits **β1-adrenergic `Ki = 77.0 nM`**, **σ1 `Ki = 383.0 nM`**, **5-HT2B `Ki = 674.0 nM` (`80%` antagonism at `10 μM`)**, **`4.31×` brain/plasma accumulation** (`Cmax,brain = 73.8 μM` vs `Cmax,plasma = 17.1 μM`), **`21.2 min` liver microsomal `T1/2`**, and **`1.1 μg/mL` (`2.90 μM`) aqueous solubility**.
3. **Unvalidated target engagement missing catalytic triad contacts**: Although docking touches `10` canonical pocket residues shared with `8CWL` (`RLD`), it **omits catalytic proton acceptor `TYR151` and `SER138`** (UniProt `P15428`) plus clamp residues `PHE185`, `TYR217`, and `THR246`.
4. **Missing safety pharmacology & on-target malignancy ceiling**: No experimental hERG, CYP, DILI, QT, or `fu,p` data exist for `CHEMBL4435184` or ML417 despite a textbook **amphiphilic basic-amine hERG/CAD** motif and a **`4-ethylphenoxy` bioactivation soft spot**, compounded by chronic `15-PGDH` oncology risks (`PMID:30250298`, `PMID:36288851`).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

| Patent / Pub | Status / Dates | Assignee(s) | Scope vs. `CHEMBL4435184` (`4-ethylphenyl`, `1H-indol-2-yl`, `W=O`, `R3=R4=H`) | FTO Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **`WO2017181004A1`** | Ceased (prio `2016-04-14`, pub `2017-10-19`) | Univ. of Kansas, US HHS | Broad Formula I (`R1` = aryl/heteroaryl; `R2` = 6,5-bicyclic heteroaryl). Prior art destroying global CoM novelty. | **Prior art (no CoM patentability)** |
| **`US20210323941A1`** | Pre-grant pub (`2021-10-21`) | UNC, KU, US HHS | Pre-grant version of `US11634404B2`; Claim 1 had broad `R1` = aryl/heteroaryl. | **Prior art (no CoM novelty)** |
| **`US11634404B2`** (`CHEMBL5729677`) | **Active** (grant `2023-04-25`, adj. exp `2039-11-23`) | UNC Chapel Hill, KU, US HHS | Claim 1 CoM narrows `R1` to *pyridyl or phenyl fused to 5-membered heterocycle* (**excludes monocyclic `4-ethylphenyl`**). Note: BindingDB/ChEMBL (`AID 1919400–1919401`, entry `1272395`/`1272396`) map `CHEMBL4435184` to this patent, though Google Patents HTML text shows 0 hits for `ethylphenoxy`/`4-ethyl` (likely inside embedded table images; requires formal counsel PDF audit). | **No literal CoM block; destroys novelty; high continuation risk** |
| **`US12145922B2`** | **Active** (filed `2023-02-17`, grant `2024-11-19`, prio `2016-04-14`) | UNC Chapel Hill, KU, US HHS | **Claim 1 (method of use)** explicitly restores **`R1 = optionally substituted phenyl`** (`C1–C6` hydrocarbyl = ethyl!), `W = O/S`, `R2 = 6,5-bicyclic heteroaryl` attached at 5-membered ring, `R3 = R4 = H`. Covers Parkinson's, dyskinesia, **Alzheimer's/dementia**, Huntington's, RLS, bipolar/depression, schizophrenia, **cognitive dysfunction**, addictions. | **LITERAL BLOCK (CNS / neurodegen. aging)** |
| **`EP3442955B1`** | **Active** (grant `2021-09-29`, prio `2016-04-14`) | UNC Chapel Hill, KU, US HHS | Claims 1–14 CoM exclude monocyclic `R1 = phenyl`, but **Claim 15 (2nd medical use)** expands `R1` to *optionally substituted phenyl, pyridyl, or indole* for identical CNS/neurodegenerative indications. | **LITERAL BLOCK (EU CNS / neurodegen.)** |
| **`US11891389B2`** | **Active** (prio `2020-01-23`, grant `2024-02-06`) | Myoforte Therapeutics Inc. | 15-PGDH inhibitors (Formula IIq, muscle disorder/atrophy); structurally unrelated core. | **Low literal risk** (orthogonal class) |
| **`AU2020291533B2`**, `EP4419658A1`, `US20260144801A1` | Active / Pending (`2020–2025` filings) | Stanford Univ. (Blau lab) | Broad **target/method-of-use** filings for rejuvenating aged muscle/NMJ by inhibiting 15-PGDH (compound-agnostic scope risk). | **FTO watch item (peripheral sarcopenia)** |
| **`AU2019202208B2`**, `AU2021200610B2`, `US20230355636A1`, `US20260007642A1` | Active / Pending (`2019–2025`) | UT System / Case Western | `SW033291`/`SW209415`-class 15-PGDH method-of-use claims (fibrosis, neurogenesis, steroid combos). | **FTO watch item (check US claim scope)** |
| `EP4558622A1` / `CN120051560A` / `US20240117303A1` | Pending (prio `2022-07-21`) | Trailhead Biosystems Inc. | iPSC midbrain dopaminergic differentiation media citing ML417 as an optional additive. | **Non-blocking noise** (false-positive PubChem patent xref) |

**IP Bottom Line**: `CHEMBL4435184` is **completely unpatentable as CoM** (35 U.S.C. §102 / Art. 54 EPC due to `PMID:32342685` and the `WO2017181004A1` family). Developing it for **neurodegenerative aging / PD** (where 15-PGDH inhibition is actively pursued, `PMID:42398271`) directly infringes **`US12145922B2` Claim 1** and **`EP3442955B1` Claim 15**. Even peripheral sarcopenia development faces zero CoM protection, ongoing UNC/KU/HHS continuation risk, and Stanford/CWRU target-level MoU landscape review.

---

## 3. Target Validation & Binding-Site Structural Audit (`15-PGDH`, `CHEMBL1293255`)

- **Target reference**: Human `15-PGDH` (`HPGD`, UniProt `P15428`, 266 aa). Catalytic proton acceptor = **`TYR151`**; substrate-binding = **`SER138`**, **`GLN148`**; `NAD(+)`-binding = `12–20`, `36–37`, `63–65`, `91`, `151–155`, `186–188`.
- **Co-structure contact comparison (`≤ 4.5 Å`)**:
  - `PDB 8CVN` (2.4 Å, `SW209415` / `SWL` + `NAI301`, 19 contacts): `ALA140, ASN95, GLN148, GLY184, ILE190, ILE210, LEU139, LEU191, MET143, MET213, NAI301, PHE185, PRO144, SER138, SER193, THR246, TYR151, TYR217, VAL145`.
  - `PDB 8CWL` (2.9 Å, `RLD` + `NAI301`, 20 contacts): identical core plus `ILE194, SER248, THR247`.
  - `CHEMBL4435184` pose (`10` residues): `ALA140, ASN95, GLN148, GLY184, ILE190, ILE194, LEU139, MET143, MET213, NAD302`. **10/10 overlap with `8CWL`**, confirming pocket placement against the cofactor edge, **but notably absent are `TYR151`, `SER138`, `PHE185`, `TYR217`, and `THR246`** — the polar catalytic/clamp anchor residues engaged by both `SW209415` (`8CVN`) and the quinoxaline-isoquinolinone `RLD` (`8CWL`).
- **Known 15-PGDH potency bar**: Benchmark inhibitors in `CHEMBL1293255` are **picomolar to sub-nanomolar** — e.g., `CHEMBL6151495` (`IC50 = 0.05 nM`, `pChEMBL 10.30`), `CHEMBL4070789` (`Ki = 0.06 nM`), `CHEMBL4061483` (`SW033291`-class sulfoxide, `Ki = 0.1 nM`; `SW033291` `CID 3337839`, MW `412.6`, `XLogP 5.7`, `TPSA 132 Å²`), `CHEMBL5915247` (`IC50 = 0.5 nM`). By contrast, `CHEMBL4435184` has **zero biochemical or cellular `15-PGDH` evidence** (`0` hits among `22` analogs `≥ 70%` and `73` analogs `≥ 55%` Tanimoto).

---

## 4. ChEMBL Close-Analog Selectivity (`≥ 0.70` Tanimoto) & SAR Cliff

Querying ChEMBL at `≥ 70%` Tanimoto returned **22 molecules** (`221` quantitative activity records, all originating from `CHEMBL4402608` / `CHEMBL5729677`). **19/22 are active hD3R full agonists** (`Emax 70–118%`). Note a database curation artifact: `AID 1919400` (`US11634404B2`) labels `1.6 μM` `EC50` under a radioligand binding description, duplicating the PathHunter β-arrestin `EC50` from `PMID:32342685` (`AID 1607335`).

| ChEMBL ID (Substituent) | Tanimoto | `ALogP` | hD3R (`CHEMBL234`) `EC50` (nM) | hD2R (`CHEMBL217`) `IC50` (nM) | Key Red-Team Flag |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL4435184`** (`4-Et`, **candidate**) | `100.0%` | `3.57` | **`1,600`** (`Emax 98%`) | `> 50,000` | Full D3R agonist; **highest lipophilicity** among potent analogs |
| `CHEMBL4442016` (`4-OEt`) | `84.9%` | `3.40` | `> 100,000` | `> 100,000` | Steric para-OEt cliff (only inactive para analog) |
| **`CHEMBL4476784`** (`4-OMe`, **ML417**) | `81.5%` | `3.01` | **`0.18–86`** (Go/β-arr) | `> 10,000` | **`β1 Ki = 77 nM`; `σ1 Ki = 383 nM`; `5-HT2B Ki = 674 nM`** |
| `CHEMBL4461237` (`4-Me`) | `81.5%` | `3.31` | **`151`** (`Emax 91%`) | `> 100,000` | `10×` more potent D3R agonist than `4-Et` |
| `CHEMBL4574338` (`4-H`, des-ethyl) | `80.8%` | `3.00` | **`9.2`** (`pChEMBL 8.04`) | **`535`** (`EC50 1,800`) | **Metabolic de-alkylation risk → nM D3R + sub-μM D2R!** |
| `CHEMBL4456795` / `4574586` / `4581907` (`4-F/Cl/Br`) | `78.2%` | `3.14–3.77` | `105–126` | `9,700` / `>50k` / `>100k` | Tight pan-series D3R agonism |
| `CHEMBL4550539` (indol-5-yloxy) | `72.4%` | `3.49` | `60.9` | **`440`** (`Imax 100%`) | Sub-μM D2R antagonism |
| `CHEMBL4472566` (`3-OMe`) | `72.4%` | `3.01` | `33.8` | `>100k` (`EC50 2,300`) | D2R partial agonist activity |
| `CHEMBL4442293` (C3 linker, `4-OMe`) | `73.7%` | `3.40` | n/a | **`691`** (`Imax 97%`) | Linker extension drives D2R antagonism |

**Extended off-target profile of closest analog ML417 (`CHEMBL4476784`, T = `81.5%`, `CHEMBL4402608`)**:
- **β1-adrenergic (`CHEMBL213`)**: **`Ki = 77.0 nM`** (`pChEMBL = 7.11`; >50% displacement at `10 μM`). *Severe cardiovascular/heart-rate/blood-pressure liability.*
- **σ1 (`CHEMBL287`)**: `Ki = 383.0 nM` (`σ2`: `Ki = 2,750.0 nM`).
- **5-HT2B (`CHEMBL1833`)**: **`Ki = 674.0 nM`** (`pChEMBL = 6.17`; **`80%` antagonist inhibition** of 5-HT-induced IP1 at `10 μM`). Even as an antagonist (lower valvulopathy risk than agonism), sub-μM 5-HT2B engagement requires functional confirmation (partial agonism vs pure antagonism) for chronic dosing.
- **Additional `10 μM` GPCR hits**: **GPR183/EBI2 (`CHEMBL3259470`) `88%`**, **S1P5/EDG8 (`CHEMBL2274`) `77%`**, **CCK-A (`CHEMBL1901`) `63%`**, 5-HT1A (`Ki = 2,108 nM`), α2C (`Ki = 2,841 nM`), 5-HT2C (`Ki = 5,997 nM`; *note ChEMBL maps this assay description to `CHEMBL1833`*). D1/D5/D4 `IC50 > 50,000 nM`.

---

## 5. PK, Unbound `Cmax,u` Math, Structural Alerts & Safety Audit

### 5.1 Proxy PK (`ML417`, `CHEMBL4476784`, T = `81.5%`, C57BL/6 mice, `20 mg/kg` IP)
- **`Cmax,plasma` = `17,129.61 nM` (`17.1 μM`)**, `Tmax = 0.5 h`, **`T1/2 = 3.44 h`**
- **`Cmax,brain` = `73,789.07 nM` (`73.8 μM`)**, `Tmax = 0.25 h`, **`T1/2 = 4.23 h`** → **`Kp,brain/plasma = 4.31×`** *(massive CNS accumulation; undesirable for a peripheral sarcopenia drug!)*
- **Liver microsomal `T1/2` = `0.3533 h` (`21.2 min`)** *(rapid first-pass clearance; species unspecified in ChEMBL record)*
- **Aqueous solubility = `1.1 μg/mL` (`2.90 μM`)** — `5.9×` **below** observed plasma `Cmax` (`17.1 μM`), indicating high plasma protein binding (PPB) / supersaturation / IP suspension effects. `CHEMBL4435184` (`XLogP 4.1`, `ALogP 3.57`) is **+0.56 to +0.80 log units more lipophilic** than ML417 (`XLogP 3.3`, `ALogP 3.01`), predicting **lower solubility (`< 1 μg/mL`), tighter PPB (`fu,p` likely `≤ 0.01–0.03`), and greater CNS sequestration**.
- **Tox screens (ML417 only)**: Ames (`CHEMBL4406580`) = `Non-Toxic` (qualitative); HepG2 HCS (6 endpoints, `CHEMBL395`) = `AC50 > 50,000 nM`. **Missing**: hERG (`0/73` analogs ≥55%), Nav1.5/Cav1.2, CYP1A2/2C9/2C19/2D6/3A4 inhibition & TDI, DILI (BSEP/GSH trapping), oral bioavailability (`%F`), `fu,p` / `Kpuu,brain`.

### 5.2 Unbound `Cmax,u` Sensitivity & Off-Target Margin Table
Because `fu,p` is unreported, `Cmax,u = Cmax,plasma × fu,p` is modeled from ML417's `17,129.61 nM` mouse plasma `Cmax` (note: actual `Kpuu` for CNS D3R/5-HT1A/σ1 could be even higher given `Kp = 4.31×`):

| Assumed `fu,p` | `Cmax,u` (nM) | `Cmax,u / D3R` (`1,600 nM`, self) | `Cmax,u / β1` (`77 nM`, ML417) | `Cmax,u / σ1` (`383 nM`, ML417) | `Cmax,u / 5-HT2B` (`674 nM`, ML417) | `Cmax,u / 5-HT1A` (`2,108 nM`, ML417) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`0.01`** | `171.3` | `0.11×` (`9.3×` margin) | **`2.22×` (FAIL)** | `0.45×` (`2.2×`) | `0.25×` (`3.9×`) | `0.08×` (`12.3×`) |
| **`0.03`** | `513.9` | `0.32×` (`3.1×` margin) | **`6.67×` (FAIL)** | **`1.34×` (FAIL)** | `0.76×` (`1.3×`) | `0.24×` (`4.1×`) |
| **`0.05`** | `856.5` | `0.54×` (`1.9×` margin) | **`11.12×` (FAIL)** | **`2.24×` (FAIL)** | **`1.27×` (FAIL)** | `0.41×` (`2.5×`) |
| **`0.10`** | `1,713.0` | **`1.07×` (FAIL)** | **`22.25×` (FAIL)** | **`4.47×` (FAIL)** | **`2.54×` (FAIL)** | `0.81×` (`1.2×`) |

**QT/hERG implication**: At the ICH S7B / Redfern benchmark (`hERG IC50 / Cmax,u ≥ 30×`, ideally `≥ 100×` for non-lethal aging therapy), `Cmax,u = 171–514 nM` would require `hERG IC50 ≥ 5.1–15.4 μM` (for `30×`) or `17–51 μM` (for `100×`). Lipophilic tertiary piperazines (`Ar-O-CH2CH2-N(pip)-CO-HetAr`, `XLogP 4.1`) routinely hit hERG in the `0.2–5 μM` range — a **high QT/Torsades risk** pending patch-clamp testing.

### 5.3 Structural Alerts, Reactive Metabolites & Assay Interference
- **PAINS / Fluorescence / Aggregation**: Low PAINS risk (prior screen `0` alerts), but **`XLogP 4.1` + solubility `< 2.9 μM` raises high colloidal-aggregation false-positive risk** at `> 1–5 μM` in enzymatic `15-PGDH` screens unless non-ionic detergent (`0.01%` Triton X-100/Tween-20) is included; indole-2-carboxamide emits weak UV/blue fluorescence (counter-screen NADH `340 nm` readout!).
- **Reactive Metabolite / Soft-Spot Liabilities**: (i) **`4-ethylphenoxy` group** undergoes **benzylic hydroxylation/oxidation** (→ alcohol/ketone) and **O-dealkylation** to *4-ethylphenol*, a classic CYP precursor to electrophilic ***p*-quinone methides** (hepatotoxicity/GSH-trapping DILI risk!); (ii) **`N`-dealkylation** at the `2-phenoxyethyl-piperazine` linker (consistent with ML417's `21.2 min` microsomal `T1/2`); (iii) potential indole C3 epoxidation (attenuated by C2 amide).
- **CAD / Phospholipidosis & CYP2D6**: Basic tertiary piperazine + `XLogP 4.1` satisfies classic cationic amphiphilic drug (CAD) and CYP2D6 competitive-inhibition pharmacophores.

### 5.4 Clinical Benchmark (`MF-300`) & On-Target Chronic vs. Pulse Feasibility
- **Clinical landscape**: Epirium Bio's **`MF-300`** completed Phase 1 SAD/MAD/FE (`NCT07613684`, `n=100`, completed `2025-10-09`, oral `75–800 mg` SAD / `75–200 mg` MAD in adults & elderly `>65–75 y`) and initiated Phase 2b sarcopenia prep (`NCT07921420`, Not Yet Recruiting, est. `n=225`, oral `75 mg` / `200 mg`, primary endpoint 5xCST, `2027–2028`).
- **On-target neoplastic ceiling**: `15-PGDH` is a colonic **tumor suppressor**; `SW033291` **promotes colon cancer EMT/metastasis** (`PMID:36288851`) and **accelerates Kras-driven pancreatic ductal adenocarcinoma via PGE2–ALDH1** (`PMID:30250298`). Thus **chronic systemic dosing is disfavored**; **pulse/intermittent dosing** or tissue-restricted exposure with a high-selectivity, low-CNS-penetration, sub-10 nM inhibitor is required. `CHEMBL4435184` fails this profile (`4.3×` predicted CNS accumulation, rapid `21 min` clearance proxy, unverified `15-PGDH` potency).

---

## 6. Consolidated FTO & Liability Matrix + Required Gate Experiments

| Risk Dimension | Rating | Key Quantitative / Verified Anchor | Mandatory Go/No-Go Gate |
| :--- | :---: | :--- | :--- |
| **CoM Patentability** | **CRITICAL** | Destroyed by `PMID:32342685`, `WO2017181004A1`, `US20210323941A1` | None — **do not invest** without novel scaffold hopping |
| **FTO (CNS / AD / PD)** | **BLOCKED** | Literal infringement: `US12145922B2` Claim 1 & `EP3442955B1` Claim 15 (prio `2016-04-14`) | Deprioritize CNS; peripheral sarcopenia requires counsel review of Stanford (`AU2020291533B2`) & `US11634404B2` table images |
| **Primary Target Potency** | **UNVALIDATED** | `0` `15-PGDH` data across `73` analogs; pose lacks `TYR151`/`SER138` H-bonds (`8CVN`/`8CWL`) | Recombinant h15-PGDH biochemical `IC50` (+ `0.01%` Triton X-100, orthogonal LC-MS vs NADH readout) |
| **GPCR / Cardiac Off-Target** | **HIGH** | Self: D3R `EC50 = 1.6 μM` (`Emax 98%`). ML417: `β1 Ki = 77 nM`, `5-HT2B Ki = 674 nM`, `σ1 = 383 nM` | Full Safety44/PDSP panel + β1, 5-HT2B functional (agonist vs antagonist), D3R/D2R on `CHEMBL4435184` |
| **hERG / QT / CYP / DILI** | **HIGH (GAP)** | `0` hERG/CYP/DILI data; `XLogP 4.1` basic piperazine + `4-ethylphenoxy` quinone-methide risk | Automated patch-clamp hERG (`IC50/Cmax,u ≥ 100×`), Nav1.5/Cav1.2, CYP panel + TDI, GSH trapping, `Ames` (self) |
| **PK / Solubility / CNS** | **HIGH** | ML417 proxy: `T1/2,mic = 21.2 min`, Sol `2.90 μM`, **`Kp,brain = 4.31×`** | Kinetic solubility, `fu,p`/`fu,brain`, human/mouse hepatocyte `CLint`, oral `%F` PK, P-gp/BCRP |
| **On-Target Safety (Aging)** | **MODERATE–HIGH** | `15-PGDH` loss promotes PDAC (`PMID:30250298`) & colon metastasis (`PMID:36288851`) | Pulse/intermittent PD protocol; CRC/Kras exclusion criteria; compare vs `MF-300` (`NCT07921420`) |

**Recommendation**: **Downgrade from `PROMISING_NOVEL` → `DOWNGRADE_RISK` (HOLD / do not advance to in vivo).** Only justify re-opening this chemotype if a cheap (`<$1k`) **detergent-buffered h15-PGDH biochemical assay** proves **`IC50 < 100 nM`** *and* medicinal chemistry immediately replaces both the **`4-ethylphenoxy`** (bioactivation/D3R/lipophilicity) and **`basic aryloxyethyl-piperazine`** (hERG/β1/CNS/IP) motifs to generate a **polar, peripherally restricted, CoM-patentable scaffold** outside `US12145922B2` and `EP3442955B1`.