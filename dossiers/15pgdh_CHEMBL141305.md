# Primary Audit Dossier: CYCLOFENIL (`CHEMBL141305`) vs 15-PGDH (`CHEMBL1293255`)

**Task ID:** `15pgdh_CHEMBL141305` | **Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH` / `HPGD`, `UniProt: P15428`, EC `1.1.1.141`, `CHEMBL1293255`)  
**Verdict:** **`REJECTED_CLINICAL_SAFETY`** | **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(neither chronic daily nor intermittent pulse dosing is safe for geroprotective repurposing)*

---

## 1. Executive Summary

Cyclofenil (`CHEMBL141305`, CAS `2624-43-3`, PubChem CID `2898`, ATC `G03GB01`, codes `F-6066` / `ICI 48213` / `NSC 86464`) is a legacy non-steroidal selective estrogen receptor modulator (SERM) diacetate ester prodrug formerly marketed for anovulation and tested in systemic sclerosis. Despite a favorable consensus docking score against 15-PGDH (`-10.143 kcal/mol`; `max_tanimoto = 0.2542`), **cyclofenil is decisively rejected on clinical safety, regulatory withdrawal, prodrug-docking validity, and off-target pharmacology**:

1. **Disqualifying Human Hepatotoxicity & Withdrawal:** **Withdrawn in France in 1987 for hepatotoxicity** (ChEMBL `drug_warning` IDs `4443`/`4897`, DOI `10.1177/009286150103500134`; `withdrawn_flag = true`, `availability_type = -2`). Classified **`Most-DILI-Concern`** (`DILI_severity_class = 8.0`) in FDA DILIrank (`PMID:26948801`), with moderate ALT/AST elevations up to **55.6%** in clinical trials (`PMID:15646539`), **36.4–37.1%** hepatic dysfunction/withdrawal rates in scleroderma RCTs (`PMID:7039242`, `PMID:6360282`), and acute hepatitis with **positive rechallenge** even under **discontinuous dosing** (`PMID:3830805`).
2. **Severe Endocrine, Neurovascular & Organelle Off-Targets:** Circulating active diphenol **`F6060` (`CHEMBL6619`)** is a potent ERβ-preferring SERM (`RBA = 334%` ERβ / `68%` ERα vs estradiol) that drives MCF-7 breast-cancer cell proliferation at **`EC50 = 4.5 nM`** (`97%` efficacy, `PMID:2769681`). Cyclofenil also engages `ERα` (`IC50 = 27.0 nM`, SERD `EC50 = 26.0 nM`, `PMID:30940565`), **dopamine transporter `SLC6A3` (`AC50 = 150.0 nM`, `PMID:37468498`)**, carries prothrombotic neurovascular risk (`PMID:23264159`), and `F6060` **fragments the Golgi apparatus and suppresses chondrocyte proteoglycan/hyaluronate synthesis** (`PMID:6437390`, `PMID:1736900`, `PMID:9490639`).
3. **Zero Target Evidence & Prodrug Docking Artifact:** Neither `CHEMBL141305` nor active metabolite `CHEMBL6619` has **any** experimental 15-PGDH activity record in ChEMBL or published literature. Docking scored the **intact diacetate prodrug** (`HBD = 0`), not the circulating diphenol `CHEMBL6619` (`HBD = 2`).
4. **No OTC/Generic Repurposing Path:** Discontinued in most major markets, prescription-restricted/withdrawn, and **WADA Prohibited List S4.2** at all times since 2004 (`PMID:18576435`).

---

## 2. Target Biology, Structural Evaluation & Prodrug Artifact

Inhibition of `15-PGDH` elevates tissue `PGE2` and promotes muscle regeneration in aged mice (reference inhibitor `SW033291`, `CHEMBL4061483`: `Ki = 0.1 nM` [`pChEMBL = 10.00`], `IC50 = 2.2 nM` [`pChEMBL = 8.66`] vs `CHEMBL1293255`; `PMID:26068847`, `PMID:33303615`). Human holoenzyme reference structure is PDB `2GDZ` (`1.65 Å` with `NAD+`, `PMID:21072165`).

| Parameter | Docked Ligand: Cyclofenil (`CHEMBL141305`) | Active Metabolite: `F6060` (`CHEMBL6619`) | Benchmark: `SW033291` (`CHEMBL4061483`) |
| :--- | :--- | :--- | :--- |
| **Role** | Diacetate ester **prodrug** | Circulating **active diphenol** | Validated 15-PGDH inhibitor |
| **SMILES** | `CC(=O)Oc1ccc(C(=C2CCCCC2)c2ccc(OC(C)=O)cc2)cc1` | `Oc1ccc(C(=C2CCCCC2)c2ccc(O)cc2)cc1` | ChEMBL `CHEMBL4061483` |
| **Formula / MW** | `C23H24O4` / `364.44 Da` | `C19H20O2` / `280.37 Da` | Reference (not docked here) |
| **ALogP / PSA / QED** | `5.30` (1 Ro5 viol.) / `52.60 Å²` / `0.5453` | `4.86` (0 Ro5 viol.) / `40.46 Å²` / `0.82` | — |
| **HBD / HBA / RTB** | `0` / `4` / `4` | `2` / `2` / `2` | — |
| **Docking Score** | `-10.143 kcal/mol` (`-10.218`, `-10.068`) | **Not docked** | — |
| **Measured 15-PGDH** | **None** (`0` ChEMBL records) | **None** (`0` ChEMBL records) | **`Ki = 0.1 nM`**, **`IC50 = 2.2 nM`** |

**Structural Critique:** The docked pose shows `16` contacts (`3` polar) involving `GLN148_A, GLY184_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A, PRO183_A`. Although `GLN148`, `PHE185`, and `NAD302` lie in the substrate-binding tunnel near the active site, the reported residue list omits the canonical catalytic `TYR151`. More fundamentally, **unchanged cyclofenil is absent from human urine (`PMID:11921260`) and clinical PK tracks the active deacetylated metabolite (`PMID:7215420`)**. Docking the bis-acetate ester (`HBD = 0`) creates a classic **prodrug artifact** where acetyl carbonyl acceptors may generate spurious polar contacts (`polar = 3`) absent in the actual circulating diphenol (`CHEMBL6619`, `HBD = 2`). No MD simulation has been run (`md_verdict = null`).

---

## 3. Literature Novelty & Secondary Pharmacology (`ChEMBL` / `EuropePMC`)

### 3.1 15-PGDH Novelty Check
* **ChEMBL (`CHEMBL1293255`):** `0` records for `CHEMBL141305` and `0` records for `CHEMBL6619`.
* **EuropePMC:** `cyclofenil AND ("15-PGDH" OR HPGD OR "15-hydroxyprostaglandin" OR "hydroxyprostaglandin dehydrogenase")` returned `1` hit (`PMID:23949154`, DOI `10.1038/bjc.2013.480`, 2013), an unrelated prostate cancer platelet-activating factor/steroid study with no cyclofenil–15-PGDH biochemical evidence.
* **Adjacent anti-inflammatory finding (non-15-PGDH):** Feng et al. (`PMID:42667446`, *Mol Biol Rep* 2026, DOI `10.1007/s11033-026-12679-w`) reported cyclofenil suppresses **NLRP3 inflammasome assembly**, ASC oligomerization, caspase-1/IL-1β maturation, and pyroptosis *in vitro* independent of ER (without altering priming). This is an indirect inflammaging pathway unrelated to 15-PGDH inhibition and does not mitigate human DILI risk.
* **COX-1 (`PTGS1`) & antiviral screens:** `PTGS1` `AC50 > 30,000 nM` (`CHEMBL5291721`, `PMID:37468498`); anti-dengue NS1 activity reported (`PMID:30357482`, 2019); SARS-CoV-2 Vero E6 `IC50 > 20,000 nM` and `> 19,952.62 nM` (`CHEMBL4651402`). *(Database gap: PubChem BioAssay summary returned HTTP `429`, so presence of cyclofenil in any uncurated PubChem qHTS HPGD screen could not be electronically excluded.)*

### 3.2 Primary & Off-Target Pharmacology (`CHEMBL141305`: 71 records; `CHEMBL6619`: 40 records)

| Target (`ChEMBL ID`) | Species / Ligand Tested | Assay / Endpoint | Potency / Value | Source |
| :--- | :--- | :--- | :--- | :--- |
| **`15-PGDH` (`CHEMBL1293255`)** | `CHEMBL141305` & `CHEMBL6619` | Biochemical inhibition | **No data (0 records)** | ChEMBL API |
| **MCF-7 proliferation (`CHEMBL387`/`614328`)** | `CHEMBL6619` (`F6060`) | Agonism vs `[3H]`-E2 | **`EC50 = 4.5 / 4.51 nM`** (`pChEMBL = 8.35`, `97%` agonism) | `PMID:2769681` |
| **ERα (`CHEMBL206`)** | `CHEMBL141305` | HEK293 antag. / SERD | **`IC50 = 27.0 nM`** / **`EC50 = 26.0 nM`** (`Emax = 47%`) | `PMID:30940565` |
| **ERα (`CHEMBL206`)** | `CHEMBL6619` *(also mapped to parent)* | Radiometric RBA (E2=100) | **`RBA = 68%`** (`124%` in `PMID:16610793`*) | `PMID:12699377`, `PMID:20334372` |
| **ERβ (`CHEMBL242`)** | `CHEMBL6619` *(also mapped to parent)* | Radiometric RBA (E2=100) | **`RBA = 334%`** (`ERβ/ERα = 4.9`; `285%` in `PMID:16610793`*) | `PMID:12699377`, `PMID:20334372` |
| **SLC6A3 / DAT (`CHEMBL238`)** | `CHEMBL141305` | Cellular binding (`AC50`) | **`150.0 nM`** (`pChEMBL = 6.82`) | `PMID:37468498` |
| **ESR1 (`CHEMBL206`)** | `CHEMBL141305` | Cell-free binding (`AC50`) | **`250.0 nM`** (`pChEMBL = 6.60`) | `PMID:37468498` |
| **PGR (`CHEMBL208`) / AR (`CHEMBL1871`)** | `CHEMBL141305` | Cellular binding (`AC50`) | `1,320.0 nM` / `1,630.0 nM` | `PMID:37468498` |
| **ADORA3 (`CHEMBL256`) / CHRM2 (`CHEMBL211`)** | `CHEMBL141305` | Binding (`AC50`) | `2,470.0 nM` / `3,200.0 nM` | `PMID:37468498` |
| **SLC6A2 / NET (`CHEMBL222`) / CHRM1 (`CHEMBL216`)** | `CHEMBL141305` | Binding / antag. (`AC50`) | `9,970.1 nM` / `17,590.2 nM` | `PMID:37468498` |
| **Ferritin light chain (`CHEMBL1293254`)** | `CHEMBL141305` | PubChem qHTS potency | `28,183.8 nM` (`pChEMBL = 4.55`) | `CHEMBL1201862` |
| **PKC classical (`CHEMBL2097168`)** | `CHEMBL6619` | Enzyme mod. (single conc.) | `81–111%` inhibition/stimulation | `CHEMBL1126156` |

*\*Note: ChEMBL erroneously links `PMID:16610793` human ERα/ERβ RBA rows to `ERR1`/`ERR2` (`CHEMBL3429`/`CHEMBL3751`). Inactive (`AC50 > 30,000 nM`, `PMID:37468498`): `DRD1`, `DRD3`, `ACHE`, `SLC6A4`, `ADRA2A`, `ADRA1A`, `OPRM1`, `MAOA`, `HTR1A`, `HTR2B`, `PDE3A`, `PDE4A`, `F2`, `TBXA2R`, `HRH3`, `PTGS1`, rat `Gabra1`.*

---

## 4. Human Oral PK, Delivery & Free-Concentration Analysis

| PK / ADME Parameter | Verified Data / Estimate | Evidence & Caveats |
| :--- | :--- | :--- |
| **Historical oral dose** | `200 mg` QD (`548.8 µmol`); `400 mg/day`; `300 mg` BID (`600 mg/day`, `1,646 µmol`) | `PMID:7215420`, `PMID:6299050`, `PMID:6411113`, `PMID:504960` |
| **Aqueous solubility** | **`< 1 µg/mL` (`< 2.74 µM`)** in 0.067 M phosphate buffer | Poor dissolution from high symmetry/lattice energy (`PMID:34135380`: chiral `(R)-4c` analog gives `3.6×` solubility) |
| **Oral bioavailability (`%F`)** | **Not published** (pre-eCTD era drug) | Expected dissolution-limited absorption + heavy first-pass extraction; lipid/amorphous or prodrug redesign needed if pursuing |
| **Metabolism (Phase I/II)** | Esterase → **`F6060`** (`CHEMBL6619`) → hepatic CYP hydroxylation (2/3/4-cyclohexyl) → **UGT glucuronides** (+ expected phenolic sulfation) | No unchanged cyclofenil in human urine (`PMID:11921260`, `PMID:18576435`) |
| **Elimination `t1/2` (human)** | **`29 h`** (single `200 mg` PO) / **`18 h`** (Day 8, `200 mg/day` PO; NS diff.) | `n = 7` healthy women; plasma quantified **active metabolite** (`PMID:7215420`, DOI `10.1007/bf00561952`) |
| **Plasma protein binding (`fu`)** | **Exact human `fu` not published**; strong albumin binding demonstrated *in vitro* | `ALogP = 5.30` (parent) / `4.86` (`F6060`); excess albumin suppresses `F6060` activity (`PMID:6437390`). Likely `fu ≈ 0.01–0.05` (95–99% bound) |
| **Total & Unbound `Cmax`** | **Not reported** in `PMID:7215420` abstract / no FDA/EMA label | *Illustrative sensitivity range* at `200 mg` PO: total `100–1,000 nM`, `fu = 0.01–0.05` → **`Cmax,u ≈ 1–50 nM`** |
| **BBB / Placental transfer** | **Crosses both BBB and placenta** (mouse `[14C]-F6066`) | Highest brain uptake in **hypophysis/pituitary**; liver > pancreas > pituitary > lung > salivary > myocardium > blood > muscle > brain (`PMID:582917`) |

**Free-Concentration (`Cmax,u` vs `IC50`/`Kd`) Comparison:**  
Formally converting the uncalibrated docking score at `298.15 K` yields `Kd,app = exp(ΔG / RT) = 36.7 nM` (range `32.4–41.7 nM` across conformers) — **not** an experimental affinity. Using the illustrative unbound exposure envelope (`Cmax,u ≈ 1–50 nM` at `200 mg/day`):
* **MCF-7 ER agonism (`EC50 = 4.5 nM`):** `Cmax,u / EC50 ≈ 0.22–11.1×` (potent systemic estrogenic/mitogenic engagement).
* **ERα antagonist / SERD (`26–27 nM`):** `Cmax,u / IC50 ≈ 0.04–1.92×` (clinically relevant target engagement, matching endocrine activity).
* **DAT (`AC50 = 150 nM`):** `Cmax,u / AC50 ≈ 0.007–0.33×` (non-trivial CNS exposure plausible given BBB crossing, `PMID:582917`).
* **Hypothetical 15-PGDH (`IC50 = 100 / 1,000 / 10,000 nM`):** `Cmax,u / IC50 ≈ 0.01–0.50` / `0.001–0.05` / `0.0001–0.01`. Achieving robust 15-PGDH occupancy against any realistic unoptimized µM hit would force dose escalation straight into the established hepatotoxic range.

---

## 5. Clinical Safety, Toxicology & Clinical Trials

| Safety / Regulatory Domain | Finding / Quantitative Data | Key Citation |
| :--- | :--- | :--- |
| **Regulatory withdrawal** | **Withdrawn in France (1987) — Hepatotoxicity**; discontinued across most major markets | ChEMBL `drug_warning` `4443`/`4897`; DOI `10.1177/009286150103500134` |
| **FDA DILIrank / LTKB / DILIps** | **`Most-DILI-Concern`**, **`DILI_severity_class = 8.0`**; DILIps positive (`= 1.0`) | `PMID:26948801`, `PMID:21624500`, `PMID:22194678` |
| **Clinical trial liver toxicity** | Moderate (`ALT/AST` ≤6× ULN): **`55.6%`** max freq. (`8/13` refs); Acute (`>6×` ULN): **`1.3%`** (`5/13` refs). Cytolytic (`3/13`), cholestatic (`2/13`), granulomatous (`1/13`), vascular (`1/13`). Onset: **`1–5 months`**. Severe/fulminant/cirrhosis/steatosis/tumor: `0/13` *(Note: `REINT = Yes` in database, contrasting with positive rechallenge below)* | Biour et al. 2004, `CHEMBL3137667`, `PMID:15646539` |
| **Case series & rechallenge** | **30 cases** hepatic reactions (reversible metabolic idiosyncrasy); **2 adult acute hepatitis cases** (30 & 102 d, **discontinuous** dosing, **positive rechallenge** in both); additional biopsy-confirmed cases at 7 wk & 3 mo; pediatric withdrawal | `PMID:6826112`, `PMID:3830805`, `PMID:1576366`, `PMID:1857845`, `PMID:6197849` |
| **RCT hepatic withdrawals** | PSS crossover (`2×6 mo`, `n=38`): liver enzyme abn. **`13/35` (37.1%) active vs `5/30` (16.7%) placebo**; 3 high-transaminase dropouts. Scleroderma crossover (`4 mo`, `n=11`): **`4/11` (36.4%) withdrawn** for liver dysfunction | `PMID:7039242`, `PMID:6360282` |
| **Thrombotic / neurovascular** | Irreversible **non-arteritic anterior ischaemic optic neuropathy** (permanent hemifield defect) after catch-up double dose in 27-yr woman | `PMID:23264159` (DOI `10.1136/bcr-2012-007825`) |
| **Endocrine / repro / onco** | Mixed ERα/β ligand, `MCF-7` proliferative (`EC50 = 4.5 nM`), suppresses postpartum prolactin/E2 (`PMID:6411113`), crosses placenta (`PMID:582917`). **WADA S4.2 banned** (`2004–present`) | `PMID:2769681`, `PMID:18576435` |
| **Golgi / cartilage ECM toxicity** | `F6060` (`CHEMBL6619`) induces Golgi fragmentation & retrograde Golgi/TGN→ER trafficking; complete chondrocyte proteoglycan/hyaluronate inhibition at **`90 µg/mL` (`321 µM`)** in excess albumin (lower unbound) | `PMID:6437390`, `PMID:2777926`, `PMID:1736900`, `PMID:9490639` |
| **hERG / QT / CYP / Genotox** | Phospholipidosis: **Negative** (`CHEMBL1697821`). `black_box_warning = 0` (historical non-FDA drug). **Gaps:** no experimental hERG `IC50`, TQT study, CYP inhibition panel, or Ames data found | ChEMBL API / EuropePMC |

**ClinicalTrials.gov:** `0` registered trials. Historical pre-registry RCTs showed poor/inconsistent efficacy in scleroderma (`PMID:7039242`, `PMID:6360282`, `PMID:1439632`), Raynaud's phenomenon (Cochrane `PMID:10796397`), and oligomenorrhea/ovulation (`PMID:1551955`), with high hepatotoxicity attrition.

**Regimen Fit Justification:** Because idiosyncratic and hypersensitivity acute hepatitis with **positive rechallenge** occurs even during **discontinuous** therapy (`PMID:3830805`), alongside endocrine/thrombotic and Golgi/cartilage liabilities, cyclofenil cannot be salvaged as an `INTERMITTENT_PULSE_ONLY` regimen and is firmly **`REJECTED_CLINICAL_SAFETY`**.

---

## 6. CAS Number, Commercial & OTC Access

* **CAS:** `2624-43-3` | **InChIKey:** `GVOUFPWUYJWQSK-UHFFFAOYSA-N` | **PubChem CID:** `2898`.
* **Regulatory / OTC Status:** **NOT OTC** and **not a cheap widely available generic**. Withdrawn in France (1987) and discontinued in most major markets (former brands *Sexovid*, *Ondogyne*, *Fertodur*, *Rehibin*; historical niche availability only in select countries such as Italy, Brazil, Japan). Prohibited in sport (**WADA S4.2**).
* **Lab Research Suppliers (in vitro only):** Cayman Chemical (`#18676`: 5 mg USD 36, 10 mg USD 68, 50 mg USD 103), Selleckchem (`#S5393`), Sigma-Aldrich/Merck partner standard (~USD 83+/50 mg), MedChemExpress (custom mg packs). *If ever used purely as a negative/tool control in a biochemical 15-PGDH screen, test active diphenol `CHEMBL6619` (`F6060`), not the diacetate prodrug `CHEMBL141305`.*