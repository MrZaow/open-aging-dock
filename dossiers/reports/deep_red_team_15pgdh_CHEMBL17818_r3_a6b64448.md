<!-- task_key=deep_red_team:15pgdh_CHEMBL17818:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL17818` (`CHEMBL17818` / `CID 13912279`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD+] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, `UniProt: P15428`)  
**Candidate:** `N-[3-(naphthalen-2-ylmethoxy)phenyl]ethanesulfonamide` (`CCS(=O)(=O)Nc1cccc(OCc2ccc3ccccc3c2)c1`, `InChIKey: JJXHXICQNSSQHO-UHFFFAOYSA-N`, `SCHEMBL10751084`)  
**Prior Verdict:** `PROMISING_NOVEL` (Round 2) → **Tier 6 Verdict: `DOWNGRADE_RISK`**

> **Executive Summary:** `CHEMBL17818` is **not** blocked by an active composition-of-matter (CoM) patent (its sole PubChem-linked patent family, `US-4675405-A` / `EP-0232954-A2` from 1987, is expired). However, Tier 6 verification exposes major translational liabilities that overturn the prior `PROMISING_NOVEL` rationale: (1) its `"42% CysLT1"` record is an ***in vivo* guinea-pig bronchoconstriction readout at `50 mg/kg i.d.`**, not a mild *in vitro* IC50; (2) the parent Wyeth series (**ritolukast / Wy-48,252**, `CHEMBL17344`, Phase 2) and close naphthylmethoxy analog `CHEMBL285624` suppress **5-LOX, COX, and PGE2 synthesis (`IC50 = 2.0–9.1 µM`)**—directly antagonizing the pro-PGE2 mechanism of 15-PGDH inhibition; (3) the **unsubstituted 2-naphthylmethoxy ether** (`ALogP 4.18`, 3 aromatic rings, `fsp3 0.158`) flags metabolic epoxidation/DNA-adduct concerns, poor solubility/high PPB, and class off-target hits (GR/MR/AR/PR and CYP19A1); and (4) `CHEMBL17818` has **0 commercial vendors in PubChem**, **0 measured 15-PGDH `IC50`/`Ki`**, **0 ADMET/PK/safety data**, and **no CoM IP exclusivity**.

*Methodology note: `search_web` returned HTTP 429 quota exhaustion during this run; all evidence below was retrieved directly from live public APIs (ChEMBL, PubChem PUG REST/View, EuropePMC MED+PAT, ClinicalTrials.gov v2, UniProt, RCSB PDB, OpenTargets v4, and openFDA Drug Labels).*

---

## 1. Compound Identity, Physicochemistry & Structural Alerts

| Property / Metric | Verified Value (Source) | Medicinal Chemistry / Red-Team Assessment |
| :--- | :--- | :--- |
| Formula / MW | `C19H19NO3S`, `341.43 Da` (ChEMBL) / `341.4` (PubChem) | Within Ro5 (`MW < 400`); 24 heavy atoms |
| Lipophilicity | `ALogP = 4.18` (ChEMBL); `XLogP = 4.0` (PubChem) | Fails/borders **GSK 4/400** (`ALogP > 4.0`); drives high PPB & CYP risk |
| `TPSA` / `HBD` / `HBA` / `RotB` | `55.40 Å²` (ChEMBL) / `63.8 Å²` (PubChem); `1` / `3–4` / `6` | Ro5 = 0 violations; Veber pass (`RotB ≤ 10`), moderate polarity (`TPSA < 75 Å²`) |
| Flatness / Aromaticity | `3` aromatic rings; `fsp3 = 0.158` (3/19 C); `AP = 0.667` (16/24 HA) | **High aromatic flatness penalty**; elevated hERG, promiscuity, & crystal-packing risk |
| Pred. Solubility (`ESOL`) | `logS = −4.69` (`20.5 µM`, `7.0 µg/mL` via `ALogP`); `−4.57` (`26.7 µM` via `XLogP`) | Low-to-moderate kinetic solubility; compare `SW033291` (`0.3 µg/mL` / `0.73 µM`) |
| `QED` / NP-likeness | `0.73` (ChEMBL; `0.7316` task); `−1.42` | Purely synthetic legacy med-chem scaffold |
| Structural Alerts | `MLSMR Hetero_hetero` (`alert_id: 1064`, `*[N,S,O]-&!@[N,S,O][#6]`) | Flags sulfonamide `N–S` bond (benign drug motif, **not** a toxicophore) |
| Commercial Availability | PubChem sources: `ChemSpider`, `ChEMBL`, `SureChEMBL`, `PATENTSCOPE`, `Google Patents`, `IBM`, `DiscoveryGate`, `MolGenie` | **0 chemical vendors** registered in PubChem (`pug_view Chemical Vendors` → 404); custom resynthesis required |

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

| Patent / Family | Year / Assignee / Title | Relevance to `CHEMBL17818` | FTO & IP Risk |
| :--- | :--- | :--- | :--- |
| `US-4675405-A` (`US4675405`), `EP-0232954-A2`, `JP-S62190159-A`, `HU-198021-B` | 1987, Wyeth (Musser JH, Kubrak DM, Kreft AF III), *"Heterocyclic sulphonamides"* (LTD4 antagonists; allergic rhinitis/asthma) | **Only** patent family linked to `CID 13912279` in PubChem (5 total refs). Discloses `Ar–O–CH2–Ar'/Het–NH–SO2–R3` scaffold (`EP0232954` abstract in EuropePMC `SRC:PAT`) | **Expired CoM (~2006–2007).** Public domain: **no active CoM block** identified, but **zero CoM exclusivity** for investors |
| `US-9789116-B2` (`CHEMBL5726493`), `US-10301320-B2` (`CHEMBL5727011`), `US-10869871-B2` (`CHEMBL5728183`) | 2017–2020, *"Compositions and methods of modulating 15-PGDH / short-chain dehydrogenase activity"* | Covers SW033291-class thieno[2,3-b]pyridines AND active arylsulfonamides (`CHEMBL5889147`, `IC50 = 427 nM`; `CHEMBL6032172`, `5000 nM`) | **Moderate method-of-use FTO flag:** distinct CoM scaffold, but broad method claims for 15-PGDH inhibition require claim-chart review |
| `WO2005107687`, `US2008206320`, `FR2846232`, `FR2869224`, `FR2891543` | 2004–2008, L'Oréal (Rozot, Boulle et al.), 15-PGDH inhibitors for hair/keratin fibers | 2-oxy-acetamides, styryl-pyrazoles, thiazolidine-2,4-diones; distinct chemotypes | Low FTO conflict for systemic musculoskeletal aging; cosmetic/topical overlap check only |
| Modern bicyclic 15-PGDH series (`CHEMBL6115043`, `PMID:40104792`) | 2025, *ACS Med Chem Lett* 16(3):366–367 (Rong & Liang patent highlight) | 5,6-/6,6-fused bicyclics (`CHEMBL6151495`, `CHEMBL6170291`: cell `IC50 = 0.05 nM`, biochem `0.22–0.30 nM`) | Non-overlapping CoM, but sets an extreme competitive potency bar (`>1,000×` ahead of unvalidated hit) |

**FTO takeaway:** `PATENT_BLOCK` is **not** triggered, because `US-4675405-A`/`EP-0232954-A2` expired nearly 20 years ago. However, `CHEMBL17818` is **unpatentable as CoM**, and any future method-of-use claim for aging/muscle/OA faces crowded prior art around 15-PGDH inhibition (`PMID:26068857`, `PMID:33303683`, `PMID:41308124`) and requires external counsel review of `US-9789116-B2` / `US-10301320-B2` / `US-10869871-B2` claims. (Also note: `Wy-48,252`/`CID 60539` appears in **808** PubChem patent links—full-text Markush clearance in SureChEMBL/WIPO/Espacenet is mandatory before filing.)

---

## 3. ChEMBL Close-Analog Selectivity (`≥ 0.70` & `≥ 0.60` Tanimoto) & PubChem Off-Targets

Exact ChEMBL record for `CHEMBL17818` = **Compound 3** (`record_id: 20879`, *J Med Chem* 1989;32(6):1176–1183, `CHEMBL1124479`, `PMID:2498516`, `DOI:10.1021/jm00126a006`). Its sole bioactivity (`activity_id: 1188919`, `CHEMBL680880`, PubChem `AID:76253` [`SID:103181946`], linked to `CysLT2R Q9NS75` / `CysLT1R Q9Y271`) is **42.0% inhibition of LTD4-induced bronchoconstriction in guinea pigs at `50 mg/kg i.d.`**—an ***in vivo* dose-limited endpoint**, NOT a benign *in vitro* IC50.

| Analog ID | Sim. (%) | Key Structural Change | Verified Bioactivity (ChEMBL / PubChem / PMID) | Red-Team Implication |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL17818`** (`CID 13912279`) | 100.0 | Lead: `3-(2-naphthylmethoxy)Ph-NHSO2Et` | **42% inhib. *in vivo*** LTD4 bronchoconstriction, GP, `50 mg/kg i.d.` (`CHEMBL1124479`, `PMID:2498516`) | Uncharacterized *in vitro* CysLT1/2, 5-LOX, COX, 15-PGDH |
| `CHEMBL428514` | **79.5** | Phenyl core → 2,7-naphthyl core | **28% inhib. *in vivo*** LTD4, GP, `50 mg/kg i.d.` (`CHEMBL1124479`) | Confirms lipophilic `EtSO2NH` series retains *in vivo* eicosanoid activity |
| `CHEMBL277748` (`CID 14548138`) | **70.2** | `EtSO2` → `CF3SO2` (triflamide) | **`−63.0%` inhib. *in vivo*** LTD4, GP, `25 mg/kg i.d.` (`CHEMBL1124479`) | Unstable/opposing *in vivo* pharmacology or toxicity/bronchospasm sign reversal |
| `CHEMBL17782` | 67.3 | 2-Naphthyl → 2-quinolinyl | **83% inhib. *in vivo*** LTD4, GP, `50 mg/kg i.d.`; 0% ovalbumin (`CHEMBL1124479`) | Small isosteric swap doubles CysLT1R antagonism *in vivo* |
| `CHEMBL18009` | 64.0 | 2-Naphthyl → 2-benzothienyl | 13% LTD4 (`25 mg/kg i.d.`), 4% OVA (`50 mg/kg i.d.`) (`CHEMBL1124479`) | Modest baseline activity; lacks *in vitro* `Ki` |
| `CHEMBL285624` | 60.0 | `EtSO2` → `MeO2C-CO-` (keeps **2-naphthylmethoxy-Ph**) | **5-LOX `IC50 = 6.9 µM`** (`pChEMBL 5.16`); COX `<50% @ 10 µM`; LTD4 `−1%` (`CHEMBL1123502`, `PMID:3090264`) | **3-(2-naphthylmethoxy)phenyl** motif itself drives low-µM **5-LOX** inhibition |
| **`Wy-48,252` / ritolukast** (`CHEMBL17344`, `CID 60539`, Ph. 2) | Series lead | `CF3SO2` + `2-quinolinylmethoxy` | **CysLT1R `Ki = 35 nM`** (`pKB 7.6–7.8`); **5-LOX `IC50 = 2.0–4.6 µM`**; **LTC4 `4.4 µM`**; **COX/TxB2 `3.3–9.1 µM`**; **PGE2 synth. `4.3 µM`** (`PMID:2454830`, `PMID:2498516`, `PMID:1635053`) | **Critical conflict:** series suppresses **PGE2 synthesis** at low µM, directly opposing 15-PGDH inhibition! |
| `CID 9978625` / `24851053` | ≥85% (PC 2D) | Benzoxepin-substituted `Ph-NHSO2Me` | **GR `Ki = 0.146 / 0.257 nM`**, **MR `0.967 / 0.342 nM`**, **AR `9.74 / 5.98 nM`**, **PR `15.5 / 6.17 nM`** (`AID:1071636–1071639`, `PMID:24446728`) | Class off-target alert: lipophilic *m*-sulfonanilides can potently engage steroid NHRs |
| `CID 16124988` / `16125316` | ≥85% (PC 2D) | `2-(1/2-naphthylmethoxy)-4-NO2-Ph-NHSO2Me` | **Aromatase (CYP19A1) `IC50 = 2.17 / 5.74 µM`** (`AID:320936`, `PMID:18271519`) | Class CYP-inhibition flag on exact naphthylmethoxy-phenyl-sulfonamide core |

**Assay interference & docking-mode critique:** No PAINS match, and no fluorescence-quenching scaffold like rhodanine/coumarin, though low ESOL solubility (`20.5 µM`) + `ALogP 4.18` warrants dynamic light scattering / detergent (`0.01% Triton X-100`) counter-screening to rule out colloidal aggregation (`>10 µM`). Structurally, `CHEMBL17818`'s docked contact list (`ALA140_A, GLN148_A, GLY184_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A, SER138_A`) engages cofactor `NAD302_A` and `SER138`/`GLN148`, **but omits `P15428` catalytic proton-acceptor `pos 151` (`Tyr151`)**. Verified cryo-EM/crystal structures (`2GDZ` 1.65 Å, `8CVN` 2.4 Å/`SW209415`, `8CWL` 2.9 Å/`SW222746` [`PMID:36774348`], `9PFL` 1.65 Å, `9PFM` 1.88 Å) demonstrate that nanomolar 15-PGDH inhibitors rely on an **induced-fit closing loop and ordered water network** (`PMID:43097690`, 2026)—unreliable to predict via static docking alone.

---

## 4. Clinical PK, Unbound `Cmax` Math & Safety / Toxicity Liability Audit

### 4.1 Quantitative Free-Concentration (`Cmax,u`) Benchmark & Required Coverage Matrix

No experimental PK, `PPB`, `IC50`, or `Ki` exists for `CHEMBL17818`. Benchmarking against **SW033291** (`CHEMBL4061483`, `PMID:28398755`, `PMID:36322935`):
- `15-PGDH`: **`Ki = 0.1 nM`** (`pChEMBL 10.00`), **`IC50 = 2.2 nM`** (`pChEMBL 8.66`)
- Solubility `0.3 µg/mL` (`0.73 µM`), **`PPB = 99.98%` (`fu = 0.0002`)**, liver `t1/2 = 1.383 h`, `AUC = 1383.33 ng·h/mL`
- Mouse `Cmax = 1,500 nM` (`1.5 µM`) → **`Cmax,u = 1,500 × 0.0002 = 0.30 nM`** → **`Cmax,u / Ki = 3.0×`** (`Cmax,u / IC50 = 0.14×`); steady/post-peak `Cp = 0.26 µM` → `Cp,u = 0.052 nM`.
- **Series PK reference (`Wy-48,252` / ritolukast, `CHEMBL1125472`):** oral `F = 49–102%`, plasma `t1/2 = 0.5–17.7 h`.

Because `CHEMBL17818` shares high lipophilicity (`ALogP 4.18`, 3 aromatic rings), realistic `fu` lies between `0.002` and `0.05`. Below is the **total plasma `Cmax` (µM)** required for `CHEMBL17818` to achieve `Cmax,u = 1× IC50` (and **`3× IC50`**, matching `SW033291`'s `Cmax,u/Ki` target):

| Hypothetical `15-PGDH IC50` | `LE` / `LLE` (24 HA, `ALogP 4.18`) | Total `Cmax` (`fu = 0.002`) 1× / 3× | Total `Cmax` (`fu = 0.01`) 1× / 3× | Total `Cmax` (`fu = 0.02`) 1× / 3× | Total `Cmax` (`fu = 0.05`) 1× / 3× |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`10 nM`** | `0.46` / `3.82` | `5.0` / `15.0 µM` | `1.0` / `3.0 µM` | `0.50` / `1.50 µM` | `0.20` / `0.60 µM` |
| **`100 nM`** | `0.40` / `2.82` | `50.0` / `150 µM` | `10.0` / `30.0 µM` | `5.0` / `15.0 µM` | `2.0` / `6.0 µM` |
| **`1,000 nM`** | `0.34` / `1.82` | `500` / `1,500 µM` | `100` / `300 µM` | `50.0` / `150 µM` | `20.0` / `60.0 µM` |
| **`5,000 nM`** | `0.30` / `1.12` | `2,500` / `7,500 µM` | `500` / `1,500 µM` | `250` / `750 µM` | `100` / `300 µM` |

**Interpretation:** Unless `CHEMBL17818` achieves **≤100 nM potency AND `fu ≥ 0.01`**, achieving `Cmax,u ≥ 3× IC50` pushes **total plasma `Cmax` into `15–150+ µM`**, which collides squarely with (a) `ESOL` solubility (`~20.5 µM`), (b) **series COX/PGE2-suppression & 5-LOX liabilities (`2.0–9.1 µM`)**, and (c) **CYP19A1 (`2.2–5.7 µM`)** and likely hERG inhibition. Even at `100 nM`, `LLE = 2.82` is far below the medicinal-chemistry optimization bar (`LLE ≥ 5`).

### 4.2 FTO & Liability Summary Matrix

| Domain | Status / Risk Level | Verified Evidence & Regulatory Benchmarks | Required Gate / Counter-Screen |
| :--- | :---: | :--- | :--- |
| **Patent FTO / CoM IP** | **MEDIUM** (No block; 0 IP) | `US-4675405-A` / `EP-0232954-A2` (1987, expired); broad `15-PGDH` method patents `US-9789116-B2`, `US-10301320-B2`, `US-10869871-B2` | Legal claim-chart clearance + scaffold hop for new CoM IP |
| **Primary Target / Biology** | **HIGH** (unvalidated) | **0** interventional `15-PGDH` small-molecule clinical trials on ClinicalTrials.gov (`NCT01465113`, `NCT01769625`, `NCT07751263` are biomarker/vitamin D/celecoxib/observational); `HPGD` is a GI **tumor suppressor** (`PMID:15574495`, `PMID:24760190`, `PMID:27522468`) and biallelic loss causes **PHO / pachydermoperiostosis** (`PMID:18500342`, `PMID:37591693`) | Biochemical rh15-PGDH `IC50`/`Ki` (with/without detergent) + A549 PGE2 HTRF + NAD+-dependent SDR panel; **pulse/local dosing preferred** over chronic systemic (`PMID:33303683`, `PMID:41308124`, `PMID:43176735`) |
| **On-Series Off-Target / Mechanistic Conflict** | **HIGH** | `CHEMBL17818` `42%` *in vivo* LTD4 inhib. @ `50 mg/kg i.d.`; ritolukast (`CHEMBL17344`) `CysLT1 Ki 35 nM`, `5-LOX 2.0–4.6 µM`, `COX/PGE2 3.3–9.1 µM` (`PMID:2454830`); **FDA warnings:** montelukast (`CHEMBL787`) **Black Box (neuropsychiatric)**; zafirlukast (`CHEMBL603`) **Hepatotoxicity** | Human **CysLT1R/CysLT2R**, **5-LOX**, **COX-1/COX-2**, cellular **PGE2 net-flux** assay, **GR/MR/AR/PR**, and **CYP19A1** (`CID 9978625/24851053`, `16124988/16125316`) |
| **AMES / Genotoxicity / Bioactivation** | **HIGH** (structural) | **Unsubstituted 2-naphthylmethoxy ether**: CYP epoxidation → 1,2-dihydrodiol / 1,2-naphthoquinone. Naphthalene = MAK **Carcinogen Cat. 2 / Mutagen Cat. 3B** (`PMID:41586701`, 2025); persistent **DNA adducts** in mouse & primate airway explants (`77.8` vs `129 adducts/10⁸ nt`, `PMID:41730518`, 2026) | Ames (±S9), micronucleus, hepatocyte/microsome **GSH-trapping** (epoxide/quinone-imine + benzylic O-dealkylation to *m*-sulfonamidophenol) |
| **hERG / QT Liability** | **MEDIUM** (data gap) | Neutral/weakly acidic ethanesulfonanilide (lacks classic basic amine), **but** `ALogP 4.18` + `3` aromatic rings + `fsp3 0.158` elevate pore-binding risk; zero measured `I_Kr` data | Automated patch-clamp **hERG** (`IC50` target `> 30× Cmax,u`), Nav1.5 / Cav1.2 if advanced |
| **DILI / Hepatotoxicity** | **MEDIUM-HIGH** (data gap) | Naphthalene bioactivation + O-dealkylated *m*-sulfonamidophenol + zafirlukast CysLT1-class hepatotoxicity warning. *(Caveat: withdrawn sulfonanilide nimesulide [`CHEMBL56367`, WHO `2005`] carries a nitro group absent in `CHEMBL17818`, so risk is non-identical.)* | HepG2/primary human hepatocyte cytotoxicity, **BSEP**, reactive-metabolite adduct burden, TDI CYP3A4/2D6/2C9 |
| **Chronic vs. Pulse Feasibility** | **Pulse / Local Only** | Chronic systemic exposure compounds (i) naphthalene DNA-adduct risk, (ii) GI tumor-suppressor / PHO biology, and (iii) CysLT1 CNS/hepatic class effects | Prioritize intermittent or localized tissue-repair paradigms (muscle injury, intra-articular OA; cf. `PMID:41308124`, `PMID:40397680`) |

---

## 5. Final Verdict & Prioritized Action Plan

**Verdict: `DOWNGRADE_RISK`** (downgraded from `PROMISING_NOVEL`; **do not** nominate as a standalone progression lead).  
Before investing medicinal-chemistry effort on `CHEMBL17818`—especially given 0 PubChem vendors and expired CoM IP—compare directly against validated open/patent benchmark chemotypes (`SW033291`, `CHEMBL5889147` sulfonamide `427 nM`). Only advance this scaffold if **all** Stage-Gate 1 experiments pass:
1. Custom resynthesis + **rh15-PGDH `IC50`/`Ki` (±0.01% Triton X-100)** + A549 cellular **PGE2 accumulation** (verify **net PGE2 increase**, proving absence of COX antagonism) — Go criterion: **`IC50 ≤ 100 nM`**.
2. Counter-screen panel: **CysLT1R/2R, 5-LOX, COX-1/2, GR/MR/AR/PR, CYP19A1, and SDR selectivity** — Go criterion: `≥30×` free margin.
3. **Metabolic & safety gating:** HLM/MLM stability + **GSH trapping** (specifically monitoring 2-naphthyl epoxides/quinones & *m*-sulfonamidophenol), **plasma `PPB` (`fu`)**, **Ames (±S9)**, and **hERG**; if retained, **replace the unsubstituted 2-naphthyl** with a metabolically blocked heteroaromatic or saturated-ring bioisostere to reduce `ALogP < 3.5`, raise `fsp3 ≥ 0.30`, restore **CoM patentability**, and eliminate naphthalene DNA-adduct risk.