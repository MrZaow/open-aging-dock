<!-- task_key=deep_red_team:nlrp3_CHEMBL4436056:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `CHEMBL4436056` (`CID 155511578`) — NLRP3 (`CHEMBL1741208`)

**Verdict:** `DOWNGRADE_RISK` (prior verdict `PROMISING_NOVEL` **refuted**)  
**Compound:** `4-[3-(1-benzamidoethyl)-6,6-dimethyl-4-oxo-5,7-dihydroindazol-1-yl]benzamide`  
**Identifiers:** `CHEMBL4436056` | `PubChem CID 155511578` | InChIKey `POCTUQSAEGYQQP-UHFFFAOYSA-N` | Formula `C25H26N4O3`  
**SMILES:** `CC(NC(=O)c1ccccc1)c1nn(-c2ccc(C(N)=O)cc2)c2c1C(=O)CC(C)(C)C2`  
**In-silico input:** Consensus `-9.639 kcal/mol` | MD `STABLE_BINDER` (RMSD `1.306 Å`, E_int `-35.34 kcal/mol`) | Prior `max_tanimoto = 0.1829` (NLRP3-only) | `QED = 0.6446`

> **Search scope transparency:** Live Google Patents/web search returned HTTP 429; FTO, prior-art, analog, PK, and structural audits were executed via direct API queries against **ChEMBL**, **PubChem** (similarity, substructure, `PatentID` xrefs), **EuropePMC/PubMed**, **UniProt (`Q96P20`)**, **RCSB PDB**, and **ClinicalTrials.gov v2**. Formal Markush claim-scope clearance by patent counsel remains required before advancing.

---

## 1. Executive Red-Team Thesis

The prior `PROMISING_NOVEL` designation rested on an **artifactual novelty score** (`max_tanimoto = 0.1829` calculated strictly against known NLRP3 inhibitors) and an **incomplete safety view** (`MT4 CC50 = 118,700 nM` alone). Full chemotype auditing exposes five converging red flags:

1. **Non-novel, clinically burdened Hsp90 core:** `CHEMBL4436056` shares the exact `1-(4-carbamoylphenyl)-6,6-dimethyl-1,5,6,7-tetrahydro-4H-indazol-4-one` pharmacophore present in **59 ChEMBL compounds** (`121` for the 1-aryl core), including **Phase 2 Hsp90 inhibitor `SNX-5422` (`CHEMBL1195136`)** and its active metabolite **`SNX-2112` (`CHEMBL560895`, `CID 24772860`)**. Critically, **`CHEMBL401742`** (`50.0%` ChEMBL Tanimoto) *lacks the 2-amino group* on the benzamide ring—matching `CHEMBL4436056`—yet still binds Hsp90 at **`Kd = 750.0 nM`** (`PMID: 18511277`).
2. **Fatal mechanistic confounding:** Inactive NLRP3 is chaperoned by **Hsp90**, and Hsp90 inhibition blocks NLRP3 activation and promotes NLRP3 degradation (`PMID: 29712950`, `PMID: 33350984`, `PMID: 32954500`). Any cellular IL-1β/pyroptosis activity without direct biophysical target engagement risks being an **Hsp90 artifact**, carrying class-defining ocular, GI, and hematologic toxicities incompatible with chronic aging therapy.
3. **NLRP3 pocket–pharmacophore mismatch:** Docked residues verify to the canonical **MCC950/CRID3 allosteric NACHT cleft** (`UniProt Q96P20`, `PDB: 7ALV`/`7PZC`), which relies on an **anionic acidic anchor** to engage `ARG578` and the Walker A P-loop (`ALA227/ALA228`). `CHEMBL4436056` is **strictly neutral (`Charge = 0`)**.
4. **Stereochemical & primary-data anomalies:** `CC(NC(=O)c1ccccc1)-` is an **unassigned racemate** (`UHFFFAOYSA-N`), and its sole source paper (**Scala et al., *ACS Med Chem Lett* 2019**, `PMID: 30996769`, `PMC6466547`) reports HIV-1 `EC50 = 2.77 µM`, `CC50 = 118.7 µM`, yet **`SI = 68`** (`CHEMBL4321561`)—a **discrepancy vs `118.7 / 2.77 = 42.85`**.
5. **CoM novelty destroyed + Markush FTO burden + zero ADME/tox:** Open publication (`PMID: 30996769`) precludes broad CoM IP, while the parent chemotype sits in a **>1,600-patent Hsp90 estate** (`SNX-2112` `CID 24772860`). No experimental NLRP3, `hERG`, `AMES`, `DILI`, `CYP`, solubility, PPB, or PK data exist.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

| Asset / Analog | Chemotype Relationship | Patent / Prior-Art Evidence | FTO & IP Implication |
| :--- | :--- | :--- | :--- |
| **`CHEMBL4436056`** (`CID 155511578`) | Exact candidate (racemate) | **0** PubChem `PatentID` xrefs; **0** ChEMBL patent links; published openly in `CHEMBL4316641` (`PMID: 30996769`, `PMC6466547`, 2019; cited 8×, none on NLRP3) | **No verified direct claim**, but **CoM novelty is destroyed** by 2019 prior art; only narrow NLRP3 method-of-use or single-enantiomer IP is conceivable |
| **`CHEMBL4515537`** (`CID 155539889`) | Synthetic nitrile precursor (`C#N` for `CONH2`; **77.4% Tanimoto**) | **0** PubChem `PatentID` xrefs; `CHEMBL4316641` (`PMID: 30996769`) | Academic prior art; nitrile-to-amide hydrolysis route openly disclosed |
| **`SNX-2112`** (`CHEMBL560895`, `CID 24772860`) | Exact `1-(4-carbamoylphenyl)-6,6-dimethyl-tetrahydroindazol-4-one` core (**PubChem 2D ≥85% sim**) | **1,647** PubChem `PatentID` links: e.g., `EP-1856057-A1/B1`, `EP-2380879-A1/B1`, `US-20060211737-A1`, `EP-1973917-A2`, `EP-2114948-B1`, `EP-2120579-B1`, `EP-2134685-B1`, `EP-2150553-B1` | **High Markush clearance burden** (Serenex/Pfizer Hsp90 estate). Original ~2005–2006 filings approach 20-yr statutory expiry (~2025–2026), **unverified** for term extensions/jurisdiction |
| **`SNX-5422`** (`CHEMBL1195136`, `CID 44195571`) | Glycine-ester prodrug of `SNX-2112` (Phase 2) | **1,336** PubChem `PatentID` links: `EP-1856057-B1`, `EP-2110377-A1`, `EP-2259800-B1`, `EP-2279187-B1` | Prodrug & formulation continuations extend beyond base filings |
| **`CID 24820800`** | `3,6,6-trimethyl` core analog | **681** PubChem `PatentID` links incl. later grants `EP-2879675-B1`, `EP-3007212-B1`, `EP-3334961-B1`, `EP-3395909-B1`, `EP-3399001-B1` | Secondary/method-of-use filings on the core persist into later years |
| **`CID 11856025` / `CID 24826946`** | Tetrahydroindol-4-one / `CF3`-tetrahydroindazol-1-yl-benzamide (**PubChem ≥85% sim**) | `57` links (`EP-1856057-B1`, `US-20060211737-A1`); `18` links (`US-7566735-B2`, `US-7642256-B2`) | Broad Markush families around `4-(tetrahydroindazol-1-yl)benzamides` |
| **Tetrahydroindazole patent** | Scaffold-class patent (`CHEMBL5728211`, 2021) | `US-10889564-B2` (*Tetrahydroindazoles and medical uses thereof*) | Active post-2020 patent; claim scope requires counsel review |
| **NLRP3 IP landscape** | Disease/target indication crowding | `PMID: 37470439` (2023) and `PMID: 41933486` (2026) patent reviews; `2,478` ChEMBL NLRP3 activity rows (`134` docs) | Crowded competitive landscape for NLRP3 aging/inflammatory use claims |

**Verdict distinction:** Classified **`DOWNGRADE_RISK`** (not `PATENT_BLOCK`) because **no direct blocking claim on `CHEMBL4436056` itself** was verified, whereas Markush genus review (`EP-1856057-B1`, `EP-2380879-B1`, `US-10889564-B2`) for C3 `CH(Me)NHCOPh` / ortho-`H` substitution and 2019 CoM-destroying prior art remain material IP impairments.

---

## 3. ChEMBL Close-Analog Selectivity, SAR & Structural Audit

### 3.1 Exact & Close-Analog Bioactivity (`≥40%` ChEMBL Tanimoto + Core Substructure)

| Compound | Similarity to Candidate | Target / Assay | Potency / Value | Source | Selectivity / Risk Flag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL4436056`** | `100.0%` | HIV-1 (MT4, MTT) | `EC50 = 2,770 nM` (`pChEMBL 5.56`) | `CHEMBL4321559` / `PMID: 30996769` | Late RT block; **undesirable antiviral/host-factor activity** |
| **`CHEMBL4436056`** | `100.0%` | MT4 cytotoxicity | `CC50 = 118,700 nM` | `CHEMBL4321560` | Reported `SI = 68.0` (`CHEMBL4321561`) vs **`42.85` arithmetic ratio** |
| **`CHEMBL4436056`** | `100.0%` | HIV-1 integrase (IN) | Inactive (`%` no IC50) | `CHEMBL4321562–63` | Rules out IN strand transfer; mechanism remains **unidentified** |
| **`CHEMBL4515537`** | **`77.4%`** (only ≥70% analog) | HIV-1 (MT4) | Unquantified (`EC50` null) | `CHEMBL4321559` | Lipophilic nitrile precursor (`ALogP 4.39`, `MW 412.49`) |
| **`CHEMBL4596524` / `4449873`** | `62.3%` | HIV-1 (MT4) | Unquantified (`EC50` null) | `CHEMBL4316641` | Amino-acid (`CO2H` / free `NH2`) analog; no safety data |
| **`CHEMBL1901843`** | `51.6%` | VDR / Pol ι / Geminin | `70.8 / 100 / 6.51 µM` | ChEMBL PubChem assay | Weak multi-target promiscuity (`Geminin` 6.5 µM) |
| **`CHEMBL401742`** | `50.0%` (no 2-NH-R!) | **Hsp90** (pig spleen) / Her2 (SK-BR-3) | **`Kd = 750.0 nM`** / `IC50 >50 µM` | `CHEMBL923779–80` / `PMID: 18511277` | **Key red flag:** 2-unsubstituted benzamide core retains **sub-µM Hsp90 affinity** |
| **`CHEMBL560895` (`SNX-2112`)** | Core match (`59` hits; PubChem ≥85%) | **Hsp90** / HT-29 / HeLa / J774.A1 / HepG2 | **`Kd 14.1–16 nM`** / `3 nM` / `22 nM` / `<60 nM` / `<100 nM` | `PMID: 19552433`, `33855025` (`PDB: 6LTK`), `CHEMBL4118092`, `5303711` | **Severe cytotoxicity** across human/murine cell lines; MRC5 `21.3 µM`, Vero `13.3 µM` |
| **`CHEMBL561637` / `562037` / `561497` / `563500` / `561498`** | Core match (`NC(=O)Ph-indazol-4-one`) | **Hsp90** | **`Kd = 11–216 nM`** | `CHEMBL1158466` | Confirms **deep, permissive Hsp90 SAR** across C3 (`Me, Et, CF2H, CF3`) |

*Note on **Hsp90 structural risk**:* In `PDB: 6LTK` (`2.14 Å`, `PMID: 33855025`), the `4-carbamoylphenyl` anchors SNX-2112 inside Hsp90's ATP-site Asp93/water network while `6,6-dimethyl-tetrahydroindazol-4-one` fills the adenine pocket. Replacing C3 `CF3` with bulky `CH(Me)NHCOPh` and removing the 2-aminocyclohexyl may *attenuate* potency from `14 nM` toward high-nM/low-µM (cf. `CHEMBL401742` `Kd = 750 nM`), **not eliminate it**—especially since `W-H4` (2025, `PMID: 40578939`) and eHsp90 analogs (`PMID: 39290382`) confirm tolerance for benzamide modification.

### 3.2 NLRP3 Binding-Site Verification (`UniProt Q96P20`) & Pharmacophore Mismatch

| Residue(s) Docked | UniProt `Q96P20` Domain / Verification | Known Functional Role (`Q96P20` / `PDB: 7ALV`, `7PZC`) |
| :--- | :--- | :--- |
| **`ALA227_A`, `ALA228_A`** | Verified `A227, A228` in **Walker A P-loop (`226–234: GAAGIGKTI`)** | Mutagenesis at **`A228` abolishes MCC950 binding** & nigericin activation |
| **`PRO352_A`** | Verified `P352` (NACHT / HD1) | Adjacent to **`351` mutagenesis site** abolishing MCC950 binding |
| **`ILE411_A`** | Verified `I411` (NACHT / WHD) | Canonical MCC950/CRID3 (`7PZC`) / NP3-146 (`7ALV`) hydrophobic pocket wall |
| **`PHE575_A`, `ARG578_A`** | Verified `F575, R578` (HD2) | Mutagenesis at **`R578` abolishes MCC950 binding**; cationic anchor for acidic inhibitors |
| **`GLN624_A`, `LEU628_A`, `GLU629_A`, `ASP662_A`** | Verified `Q624, L628, E629, D662` (HD2–LRR interface) | Frames the polar/exit edge of the allosteric NACHT cleft (`PMID: 36669831`, `40374417`) |

**Critical discrepancy:** Every validated clinical binder in this cleft—**MCC950** (`PMID: 25686105`), **selnoflast** (`CHEMBL5095423`, `PMID: 37962000`), **DFV890**, and **NT-0796 → NDT-19795** (`CHEMBL5370650`, `PMID: 37874905`)—possesses an **anionic acidic group** (sulfonylurea, sulfoximine urea, or carboxylate) forming ionic H-bonds to **`ARG578`** and Walker A backbone NHs. `CHEMBL4436056` is **neutral (`Charge = 0`)**; rigid/semi-rigid docking routinely over-scores neutral diamides in charged pockets via empirical H-bond terms, explaining how a putative Hsp90/HIV scaffold scored `-9.639 kcal/mol` without experimental confirmation.

### 3.3 Physicochemical, Structural Alert, Reactive-Metabolite & Assay-Interference Audit

| Property / Alert | `CHEMBL4436056` (`CID 155511578`) | `SNX-2112` (`CID 24772860`) | Assessment |
| :--- | :--- | :--- | :--- |
| MW / Formula | `430.51 Da` / `C25H26N4O3` | `464.5 Da` / `C23H27F3N4O3` | Ro5 = 0; acceptable size |
| `ALogP` / `XLogP` | `3.62` (ChEMBL) / `2.9` (PubChem) | `3.8` (PubChem) | Moderate lipophilicity; **risk of high PPB (`fu` ~0.05–0.10)** |
| `TPSA` / HBD / HBA / RotB | **`107.08 Å²`** / `2` / `5` (`4` PC) / `5` | `110 Å²` / — / — / — | **Poor BBB/CNS exposure** (`TPSA >90 Å²`); limits AD/PD aging utility |
| Stereocenters | **1 undefined chiral center** (racemate) | 2 defined (achiral core + *trans*-cyclohexyl) | **Eutomer/distomer split mandatory**; active conc. may be 2× higher |
| Tautomerism / Stability | `1,5,6,7-tetrahydro-4H-indazol-4-one` | Same core | Ring tautomerism/polarity sensitivity (`PMID: 17962774`); `C4=O` is pyrazole-stabilized (**not** a reactive Michael acceptor) |
| PAINS / Aggreg. / Quenching | 0 canonical PAINS (manual check; RDKit absent) | 0 PAINS; PBS sol **`6 µM`** (`CHEMBL1158466`) | **Low-solubility precipitation/aggregation risk** (`>5–10 µM`) in cellular/SPR assays; **no fluorescence-quenching alert** (mild UV-absorbing benzamide chromophore) |
| Reactive Metabolites | N1-aryl primary benzamide; benzylic `CH(Me)-NHCOPh` | N1-aryl-2-aminobenzamide | Amide hydrolysis → carboxylic acid (`cf. CHEMBL4596524`) & benzylic oxidation; **GSH-trapping + CYP TDI assays required** |

---

## 4. Clinical PK, Unbound `Cmax` Math & Safety Liability Assessment

### 4.1 Class Toxicity Benchmarks (`SNX-5422` Clinical + `NLRP3` Peer Comparison)

| Drug / Benchmark | Clinical Status & Dose | Verified PK / Exposure | Verified Safety / Toxicity Signals |
| :--- | :--- | :--- | :--- |
| **`SNX-5422` (`PF-04929113`)** (Hsp90 prodrug of `SNX-2112`) | 13 CT.gov Phase 1/2 trials (`NCT01848756` terminated, *business reasons*) | Mouse `SNX-2112` `25 mg/kg PO`: `Cmax = 3,711.6 nM` (`1.724 µg/mL`), `AUC = 8,517 ng·h/mL`, `t1/2 = 2.9 h`, `F = 40%`; **`HLM CL = 54`, `RLM = 54`, `MLM = 301 mL/min/kg`** (`CHEMBL2203093`) | **Ocular toxicity/nyctalopia** (Gr 1–3, `n=4/56`, `PMID: 25262379`; blurred vision `1/15` in `NCT01848756`; **Pfizer discontinued PF-04929113 for ocular tox**, `PMID: 21908572`); **diarrhea** (`64%` overall; **`13/15`** `NCT01848756`; Gr 3/4 `26%` combo / `15%` mono, `PMID: 34655925`); **AST↑ (`3%`), thrombocytopenia (`3%`), nonseptic arthritis (`3%`)** (`PMID: 21908572`); **`NCT01848756` SAEs `8/15` incl. jaundice (`1/15`), atrial fibrillation (`1/15`)** |
| **Selnoflast (`RO7486967`, `CHEMBL5095423`)** | Phase 1b/2 (`NCT07448038`), `450 mg QD` (MW `391.54`) | `Tmax = 1 h`; `Ctrough` D1 `2.55 µg/mL` (**`6.51 µM`**), D5 `2.66 µg/mL` (**`6.79 µM`**); `F = 76.7%` (`PMID: 37962000`) | Well-tolerated short-term (7 d); **no robust colonic PD separation** despite plasma >`IC90` |
| **DFV890 / VTX3232 / NT-0796 / Dapansutrile** | Ph 1/2 (`NCT04868968`, `NCT06771115`, `NCT07055516`, `NCT05658575`) | High oral exposure; `NT-0796` is brain-penetrant ester prodrug (`PMID: 37874905`); `VTX3232` `30 mg QD` 12 wk | Active clinical benchmark bar is **clean chronic tolerability + verified target engagement** (e.g., `VTX3232` `1/44` SAE vs `0/43` placebo in `NCT06771115`) |

*Note on NLRP3 safety class:* First-generation MCC950 exhibited off-target/translational liabilities driving second-generation optimization (`PMID: 40374417`), and chronic innate-immune suppression demands monitoring for infection risk (`PMID: 33707781`).

### 4.2 Explicit Free-Concentration Margin Analysis (`Cmax,u` vs `IC50` / `Kd`)

Because **`CHEMBL4436056` has 0 PK, 0 `fu`, and 0 NLRP3 `IC50` data**, translational feasibility is bounded using `fu = 0.05–0.10` (neutral `ALogP 3.62`) and `SNX-2112` oral mouse `Cmax = 3,711.6 nM` (`CHEMBL2203093`):

**A. Off-target & cytotoxicity exposure ratios (modeled):**

| Modeled `Cmax,tot` (`ng/mL`) | `Cmax,u` (`fu = 0.05–0.10`) | `Cmax,u / Hsp90 Kd` (`750 nM`*) | `Cmax,u / HIV EC50` (`2,770 nM`) | `MT4 CC50 / Cmax,u` (`118,700 nM`†) |
| :--- | :--- | :--- | :--- | :--- |
| `500 nM` (`215 ng/mL`) | `25.0–50.0 nM` | `0.03–0.07×` | `0.009–0.018×` | `2,374–4,748×` |
| `1,000 nM` (`431 ng/mL`) | `50.0–100.0 nM` | `0.07–0.13×` | `0.018–0.036×` | `1,187–2,374×` |
| **`3,711.6 nM`** (`1,598 ng/mL`, `SNX-2112` mouse PO eq.) | **`185.6–371.2 nM`** | **`0.25–0.49×`** (~20–33% occ.!) | `0.067–0.134×` | `320–640×` |

*\*`CHEMBL401742` Hsp90 `Kd` (`750 nM`). †MT4 viability is **NOT** a surrogate for hepatotoxicity (DILI), hERG/QTc, retinal photoreceptor toxicity, or primary human cardiomyocyte safety.*

**B. Required total plasma `Cmax` to achieve `3×` unbound target coverage (`Cmax,u = 3 × IC50`):**

| Hypothetical NLRP3 `IC50` | Required `Cmax,tot` (`fu = 0.05–0.10`) | Equivalent Mass Conc. | `MT4 CC50 / Cmax,tot` Ratio | Chronic Dosing Feasibility |
| :--- | :--- | :--- | :--- | :--- |
| `50 nM` (elite) | `1,500–3,000 nM` | `646–1,292 ng/mL` | `39.6–79.1×` | Viable *only* if Hsp90/ocular/hERG/DILI clean |
| `100 nM` (clinical bar) | `3,000–6,000 nM` | `1,292–2,583 ng/mL` | `19.8–39.6×` | Marginal; **Hsp90 risk active at `≥2–4 µM`** |
| `1,000 nM` (typical hit) | `30,000–60,000 nM` | `12.9–25.8 µg/mL` | **`2.0–4.0×`** | **Unviable** (poor solubility + Hsp90/tox collapse) |
| `3,000 nM` (weak hit) | `90,000–180,000 nM` | `38.7–77.5 µg/mL` | **`0.7–1.3×`** | **Cytotoxic / impossible** |

**Chronic vs pulse dosing:** **Chronic daily aging dosing is NOT supported** unless direct NLRP3 `IC50 ≤50 nM` and `>100×` Hsp90 selectivity are demonstrated, because `SNX-5422` required **intermittent QOD 3-wk-on/1-wk-off oncology schedules** even at MTD (`PMID: 25262379`). Pulse dosing for acute flares faces inferior efficacy vs clinical benchmarks (`selnoflast`, `VTX2735`, `dapansutrile`).

---

## 5. Master FTO & Liability Matrix

| Risk Domain | Status | Evidence Summary | Severity |
| :--- | :--- | :--- | :--- |
| **FTO / Patent Encumbrance** | **Unresolved** | `0` direct patents on `CHEMBL4436056`; **1,647** patents on `SNX-2112` core (`EP-1856057-B1`, `EP-2380879-B1`, `US-20060211737-A1`) + `US-10889564-B2` (2021) | **HIGH** |
| **CoM Novelty / Prior Art** | **Blocked** | Openly disclosed in Scala et al. 2019 (`PMID: 30996769`, `PMC6466547`) | **HIGH** |
| **Primary Target Evidence** | **Missing** | **0** biochemical/cellular NLRP3 assays; neutral scaffold lacks `ARG578` anionic anchor | **CRITICAL** |
| **Hsp90 Off-Target / Confounding** | **Active Risk** | `CHEMBL401742` `Kd = 750 nM` w/o 2-amino group; Hsp90 blockade inhibits NLRP3 (`PMID: 29712950`) | **CRITICAL** |
| **Ocular / GI / Heme Class Tox** | **Active Risk** | `SNX-5422` discontinued for ocular tox (`PMID: 21908572`); nyctalopia `n=4/56`; diarrhea `64%–87%` | **HIGH** |
| **hERG / QTc / AMES / DILI** | **Untested** | **0** data; `NCT01848756` logged AFib (`1/15`) & jaundice (`1/15`); `PMID: 21908572` AST↑ `3%` | **HIGH (gap)** |
| **Stereochemistry / Data Integrity** | **Flagged** | Unassigned racemate (`UHFFFAOYSA-N`); `SI = 68` vs `118.7/2.77 = 42.85` mismatch | **MODERATE** |
| **ADME / PK / CNS Exposure** | **Untested** | Analog `HLM CL = 54 mL/min/kg`, PBS sol `6 µM`, `t1/2 = 2.9 h`; `TPSA 107 Å²` (low CNS) | **HIGH (gap)** |
| **HIV-1 Antiviral Activity** | **Confirmed** | `EC50 = 2.77 µM` in MT4 (`CHEMBL4321559`); host-factor target uncharacterized | **MODERATE** |

---

## 6. Mandatory Go / No-Go De-Risking Gate

**Do NOT advance to in vivo aging studies.** Terminate immediately unless all Tier-1 gates pass:

1. **Chiral Separation & Direct NLRP3 Engagement (SPR/ITC/DSF):** Test pure *(R)*- and *(S)*-enantiomers on recombinant NLRP3 NACHT (`Q96P20`) ± `R578A`/`A228V` mutants; require **`Kd ≤ 100 nM`** with mutant loss-of-binding confirming the pocket (plus `ATPase` and `LPS+nigericin` THP-1/hPBMC IL-1β `IC50` vs `AIM2`/`NLRC4` counter-screens).
2. **Hsp90 Family Counter-Screen (Mandatory):** Measure **`Hsp90α`, `Hsp90β`, `Grp94`, `TRAP1`** `Kd`/`IC50` and cellular **Hsp70 induction / Her2 degradation** (`PMID: 19552433`); require **`>100×` selectivity** over Hsp90 (`≥10 µM` Hsp90 `Kd` if NLRP3 `IC50 = 100 nM`) to rule out mechanistic confounding and retinal/GI class risk.
3. **Safety Pharmacology & ADME Gate:** Manual patch-clamp **`hERG` (`IC50 >30 µM` or `>30× Cmax,u`)**, **AMES (±S9)**, **primary human hepatocyte cytotoxicity + BSEP + GSH trapping** (DILI), **`CYP` inhibition/TDI (`3A4`, `2D6`, `2C9`, `2C19`)**, kinetic **PBS solubility (`≥50 µM`)**, **`HLM`/`MLM` `CLint`**, and plasma `fu`.
4. **HIV Host-Factor & Legal Gate:** Deconvolute the `2.77 µM` HIV-1 late-RT host target (`PMID: 30996769`), reconcile the `SI = 68` vs `42.85` discrepancy, and obtain **patent counsel Markush FTO clearance** covering `EP-1856057-B1`, `EP-2380879-B1`, `US-20060211737-A1`, and `US-10889564-B2`.