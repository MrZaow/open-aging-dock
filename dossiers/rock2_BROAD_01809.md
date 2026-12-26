# Primary Scientific Audit — FK-866 (Daporinad / APO866) vs. ROCK2 (`rock2_BROAD_01809`)

**Overall Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (contraindicated for chronic daily **and** intermittent pulse anti-aging/geroprotective regimens)  
**Target Audited:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, `UniProt: O75116`, aa 1–1,388)  
**Compound Audited:** FK-866 / daporinad / APO866 / K 22.175 / NSC 751605 (`CHEMBL566757`, PubChem `CID 6914657`, UNII `V71TF6V9M7`)

---

## Executive Summary

FK-866 (`BROAD_01809`) is a **failed Phase 2 oncology cytotoxin** and canonical **sub-nanomolar NAMPT inhibitor** (`Ki = 0.2–0.3 nM`, `CHEMBL1744525`) — **not** a validated ROCK2 inhibitor. Zero experimental ROCK2/ROCK1 activity exists in ChEMBL (0/341 records) or PubMed/EuropePMC title/abstract records. Despite a favorable raw docking score (`-9.84 kcal/mol`; nominal `Kd ≈ 61 nM`, ±2–3 kcal/mol docking error), **five converging translational blockers mandate immediate rejection**:

1. **Direct anti-aging paradox (pro-senescent mechanism):** Potent NAMPT blockade depletes intracellular NAD⁺, the exact opposite of longevity biology. FK-866 is routinely used *in vitro* to **induce** premature senescence in human keratinocytes (`PMID: 30776433`) and endothelial cells (`PMID: 42159653`).
2. **Severe human dose-limiting cytotoxicity:** First-in-human 96-h continuous IV infusion (`PMID: 17924057`) produced DLT **thrombocytopenia**, lymphopenia, anemia, and grade 3 nausea; 0/104 objective responses occurred across four Phase I NAD-depleting drug trials (`PMID: 19789873`).
3. **Class-wide irreversible retinal & organ toxicity:** NAMPT inhibition drives rapid photoreceptor/outer nuclear layer degeneration in rodents **unrescued by nicotinic acid** (`PMID: 25505128`) and zebrafish (`PMID: 29378070`); tissue NAD⁺/NAMPT loss also triggers skeletal muscle degeneration (`PMID: 27508874`) and neurodegeneration (`PMID: 36441480`, `PMID: 39489186`).
4. **Insourmountable free-concentration (`Css,u`) selectivity deficit:** At the human RP2D (`0.126 mg/m²/h` × 96 h IV), modeled unbound steady-state plasma exposure (`Css,u = 0.045–1.49 nM`, `fu = 0.007`) already saturates NAMPT (`Ki = 0.2–0.3 nM`) yet remains **41× to 1,360× below** even the hypothetical ROCK2 docking `Kd` (`61 nM`).
5. **Unacceptable ADME/DDI & access profile:** IV-only clinical development (`oral: false`), rapid rodent clearance (`t1/2 = 0.37–0.83 h`), **potent CYP3A4 inhibition (`IC50 = 540 nM`)**, GHS `H302` acute oral toxicity, and no regulatory approval or OTC/generic availability.

---

## 1. Chemical Identity, Structural Match & Access

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Canonical Names** | FK-866, daporinad (INN), APO866, APO-866, K 22.175, NSC 751605 | PubChem `CID 6914657`, ChEMBL `CHEMBL566757` |
| **IUPAC Name** | `(2E)-N-[4-(1-benzoylpiperidin-4-yl)butyl]-3-(pyridin-3-yl)prop-2-enamide` | PubChem `CID 6914657` |
| **CAS Numbers** | **`658084-64-1`** (primary); aliases `658084-94-7`, `201034-75-5` (all resolve to `CID 6914657`) | PubChem PUG REST |
| **Formula / MW / InChIKey** | `C24H29N3O2` / `391.52 g/mol` / `KPBNHDGDUADAGP-VAWYXSNFSA-N` | ChEMBL & PubChem (exact match to docking SMILES) |
| **Physicochemical Profile** | `XLogP 3.7` (`ALogP 3.93`), `TPSA 62.3 Å²`, `HBD 1`, `HBA 3`, `RotB 8`, `QED 0.5477`, Ro5 violations `0` | PubChem / ChEMBL / Task JSON |
| **Regulatory Status** | Investigational Phase 2 (`max_phase = 2.0`), **not FDA/EMA-approved**, `oral: false`, `first_approval: null` | ChEMBL `CHEMBL566757`, FDA GSRS `V71TF6V9M7` |
| **GHS Classification** | **Warning — H302 (100%):** Harmful if swallowed (Acute toxicity, oral); `P264, P270, P301+P317, P330, P501` | ECHA C&L via PubChem |
| **Lab / OTC Availability** | **Research chemical only (NOT OTC, NOT generic)**; 176 PubChem sources (MedChemExpress, TargetMol, ApexBio, Axon Medchem, Santa Cruz, Combi-Blocks, Ambeed, Enamine, Alfa Chemistry) | PubChem xrefs |

---

## 2. Target Novelty, Structural Plausibility & ChEMBL Pharmacology

### PubMed / EuropePMC & ClinicalTrials.gov Verification
- **ROCK2 Novelty:** `0` PubMed/EuropePMC `TITLE_ABS` hits for `("FK866" OR "FK-866" OR "APO866" OR "daporinad") AND ("ROCK2" OR "ROCK1" OR "Rho kinase" OR "Rho-associated")`. The 89 full-text EuropePMC mentions occur exclusively inside multi-drug oncology screening panels or pathway reviews discussing NAD⁺/SIRT1 rather than ROCK inhibition.
- **Clinical Trials Correction:** The pre-fetch query returned `0` trials because it omitted the clinical code name **APO866**. ClinicalTrials.gov actually contains **3 completed Phase 1/2 oncology trials** (sponsor: Valerio Therapeutics; all `hasResults: false`, none progressed to Phase 3):
  - `NCT00432107` — Phase 2, advanced melanoma (`n = 25`, 2006–2009), `0.126 mg/m²/h` IV 96 h q28d × 3 cycles.
  - `NCT00431912` — Phase 2, refractory/relapsed CTCL (`n = 25`, 2007–2011), `0.126 mg/m²/h` IV 96 h q21d × 3 cycles (reported in `PMID: 27007550`, *JAMA Dermatol* 2016; 152(7):837–839; abstract paywalled/unindexed).
  - `NCT00435084` — Phase 1/2, refractory B-CLL (`n = 10`, 2007–2009), `0.126 mg/m²/h` IV 96 h.

### Primary Target & Off-Target Pharmacology (`CHEMBL566757`, 341 total records)
- **Validated primary mechanism:** Direct, noncompetitive inhibitor of **human NAMPT (`CHEMBL1744525`)** confirmed by co-crystal structures **`PDB: 2GVJ`** (`2.1 Å`, WT NMPRTase–FK866) and **`PDB: 4O1B`** (`1.65 Å`, G217R NAMPT–APO866) (`PMID: 19196867`, ChEMBL MoA ref).
- **ROCK2 / ROCK1 activity:** **None measured** (`CHEMBL2973` = 0 records; `CHEMBL3231` = 0 records).
- **Docking & pocket critique:** All 10 listed contact residues (`ILE98`, `ARG100`, `GLY101`, `ALA102`, `GLY104`, `ALA119`, `LEU123`, `GLU170`, `ALA231`, `ASP232`) match the canonical `UniProt: O75116` human ROCK2 kinase domain (aa `92–354`, active site proton acceptor `ASP214`; reference crystal `PDB: 6ED6`, `2.86 Å`). However, `max_tanimoto = 0.2353` confirms FK-866 lacks established ROCK2 hinge-binder pharmacophores (cf. FDA-approved **belumosudil** `CHEMBL2005186`, `IC50 = 60–119.5 nM`, `Ki = 100–105 nM`; **fasudil HCl** `CHEMBL541388`, `IC50 = 508.8 nM` on `CHEMBL2973`). Its flexible 8-rotatable-bond acrylamide/alkylpiperidine scaffold can nonspecifically pack into hydrophobic kinase ATP clefts (notice 4 unquantified EGFR `IC50` records in `CHEMBL4818995`). At 298.15 K, `-9.84 kcal/mol` translates formally to `Kd ≈ 61.3 nM` (`conf1: -9.75`, `conf2: -9.93`), ~200–305× weaker than measured NAMPT `Ki` (`0.2–0.3 nM`).

| Target / Assay | ChEMBL ID / Doc | Potency / Value | Source |
| :--- | :--- | :--- | :--- |
| Human **NAMPT** (SH-SY5Y NAD⁺ depletion, 16 h) | `CHEMBL1744525` / `CHEMBL3751665` | **`IC50 = 0.0301 nM`** | `doi:10.1039/C5MD00261C` |
| Human **NAMPT** (recombinant enzyme) | `CHEMBL1744525` / `CHEMBL5356961` | **`IC50 = 0.15 nM`** | ChEMBL bioactivity |
| Human **NAMPT** (OG488 displacement / binding) | `CHEMBL1744525` / `CHEMBL4311931` | **`Ki = 0.2 nM`** | `PMID: 31303996` |
| **NAMPT** (noncompetitive inhibition) | `CHEMBL1744525` / `CHEMBL2417540`, `5543134` | **`Ki = 0.3 nM`** | `PMID: 38580317` |
| Human **NAMPT** (A2780 / HepG2 cellular) | `CHEMBL1744525` / `CHEMBL3865840`, `3091343` | **`IC50 = 1.0–2.2 nM`** | `PMID: 27541271`, `24164086` |
| Mouse **NAMPT** (recombinant WT) | `CHEMBL3259474` / `CHEMBL4359872` | **`IC50 = 2.7 nM`** | `PMID: 31400709` |
| **ROCK2** / **ROCK1** | `CHEMBL2973` / `CHEMBL3231` | **No data (0 records)** | ChEMBL |
| Cytotoxicity: ML-2 / NAMALVA / Jurkat / RPMI-8226 / MIA PaCa-2 / SH-SY5Y | Cell panels | `IC50/EC50 = 0.24–2.5 nM` (SH-SY5Y 9.7% viable @ 1 µM) | ChEMBL / `PMID: 31400709` |
| Cytotoxicity: HUVEC (`CHEMBL5365405`) | HUVEC growth inhibition | `<0.001 nM`* | `PMID: 37369332` |
| Cytotoxicity: LX-2 hepatic stellate (120 h) | `CHEMBL5500370` | `IC50 = 210 nM` (`<32 nM` + JQ1) | `PMID: 38691889` |
| **CYP3A4** (midazolam / testosterone, HLM) | `CHEMBL3865840` | **`IC50 = 540 nM` / `1,500 nM`** | `PMID: 27541271` |
| **CYP2C9** (S-warfarin, HLM) | `CHEMBL3865840` | **`IC50 = 3,600 nM`** | `PMID: 27541271` |
| **CYP2D6** / **CYP2C19** (HLM) | `CHEMBL3865840` | `IC50 > 10,000 nM` | `PMID: 27541271` |
| **hERG** (`CHEMBL240`) | No records | **Not reported** | ChEMBL / EuropePMC |

*\*Flagged as curated verbatim from ChEMBL (`<0.001 nM`); verify original table in `PMID: 37369332` for potential sub-pM vs. assay-floor unit entry.*

---

## 3. Quantitative Pharmacokinetics, Free-Concentration Math & Delivery

### PK & Safety Parameter Matrix

| Parameter | Value / Status | Species / Model | Primary Citation |
| :--- | :--- | :--- | :--- |
| **Human clinical regimen (RP2D)** | `0.126 mg/m²/h` × 96 h continuous IV infusion q28d (`12.1 mg/m²` ≈ `20.9 mg`/cycle at 1.73 m² BSA; tested `0.018–0.144 mg/m²/h`) | Human Phase 1 (`n = 24`) | `PMID: 17924057` |
| **Oral bioavailability (`%F`)** | **Not established in humans**; clinical trials are **100% IV infusion** (`oral: false`). No alternative delivery fixes systemic toxicity. | Human / Preclinical | ChEMBL, ClinicalTrials.gov |
| **Permeability** | PAMPA `39.5 × 10⁻⁶ cm/s`; MDCK `Papp 15.0 × 10⁻⁶ cm/s`; Caco-2 `20.5%` (30 µM, 4 h) | *In vitro* | `PMID: 31303996`, `23859118`, `31400709` |
| **Plasma protein binding (`fu`)** | **`fu = 0.007`** (99.3% bound, human, 5 µM); **`fu = 0.033`** (96.7% bound, mouse) | Human / Mouse plasma | `PMID: 23859118` (`CHEMBL2417368`) |
| **In vitro hepatic clearance & stability** | Human hep/HLM `CL = 15.0 mL/min/kg`; unbound HLM `CLint,u = 91.67 mL/min/kg`; HLM remaining 46.7% (30 min) / 92% (60 min, diff. assay); MLM `CLint,u = 258.33 mL/min/kg`, 7.7% remaining (30 min) | Human / Mouse / Rat | `PMID: 23859118`, `24405419`, `28610984`, `28165742` |
| **Metabolism (Met ID)** | **25 metabolites across 10 pathways** (*in vitro* & *in vivo* LC-qTOF-MS); nonlinear PK at 30 mg/kg IV | Mouse (5/10/30 mg/kg IV) | `PMID: 35335372` |
| **In vivo rodent IV PK** | NMRI 20 mg/kg IV: `AUC 12,337 ng·h/mL`, `CL 27.0 mL/min/kg`, `Vd 0.998 L/kg`, `Cmax 37,188 nM`, `t1/2 0.40 h`. Nu/Nu & BALB/c 10 mg/kg IV: `AUC 6,466 ng·h/mL`, `CL 22.8 mL/min/kg`, `Vd 0.80 L/kg`, `t1/2 0.37 h`. ICR 10 mg/kg IV: `t1/2 0.833 h`, `Cmax 14,000 nM`. SD rat 60 mg/kg IP: `Cmax 6,700 nM`. | Mouse / Rat | `PMID: 24164086`, `28165742`, `31400709`, `38580317` |
| **Human `t1/2` / `Css` numeric** | Dose-proportional `Css` reported qualitatively in abstract; **exact numeric `Css` & `t1/2` behind paywall** — bounded below via first principles | Human Phase 1 | `PMID: 17924057` |
| **CNS / BBB (`Kp,uu`)** | Not quantitatively reported; CNS neuronal vulnerability to NAMPT loss makes brain exposure a **liability** (`PMID: 36441480`, `39489186`) | Preclinical gap | EuropePMC |
| **Rodent MTD** | `<10 mg/kg` IP BID × 5 d (blood counts & body weight loss, NMRI); `15 mg/kg` monotherapy MTD (B6D2F1, rescued by oral nicotinic acid 50 mg/kg) | Mouse | `PMID: 24164086`, `20515945` |
| **Human DLT & Safety** | **Thrombocytopenia** (DLT: 2/5 at `0.144 mg/m²/h`, 1/6 at `0.126 mg/m²/h`), lymphopenia, anemia, grade 3 nausea; 0 OR / 4 SD ≥3 mo | Human Phase 1 (`n = 24`) | `PMID: 17924057`, `19789873` |
| **Retinal / Ocular Toxicity** | Rapid-onset photoreceptor & ONL degeneration; **NOT rescued by nicotinic acid**; class effect | Rodents, zebrafish | `PMID: 25505128`, `29378070`, `29054982` |
| **Cardiotoxicity / hERG / DILI / Repro** | hERG/QTc, formal DILI, and carcinogenicity/teratogenicity **not reported** in public abstracts; CYP3A4 `IC50 = 540 nM` drives severe DDI risk; hepatotoxic punctate liver necrosis assayed in CT26 mice (`CHEMBL5506040`) | Data gaps noted | ChEMBL / EuropePMC |

### Free-Concentration (`Css,u`) vs. Potency Analysis
For a 70 kg, `1.73 m²` adult at the human RP2D (`0.126 mg/m²/h` = `0.218 mg/h` = `0.0519 µg/min/kg`; `MW = 391.52 g/mol`; `fu,human = 0.007`), `Css,total = R0 / CL` and `Css,u = Css,total × fu`:

- **Restricted well-stirred model** (`Q_H = 20.7 mL/min/kg`, `CLint,u = 91.67 mL/min/kg` → `CL_h = 0.622 mL/min/kg`): `Css,total = 83.4 ng/mL (213 nM)` → **`Css,u = 1.49 nM`**.
- **Direct scaled hepatocyte/HLM `CL`** (`15.0 mL/min/kg`): `Css,total = 3.46 ng/mL (8.84 nM)` → **`Css,u = 0.062 nM`**.
- **Hepatic blood-flow ceiling** (`CL = Q_H = 20.7 mL/min/kg`): `Css,total = 2.51 ng/mL (6.40 nM)` → **`Css,u = 0.045 nM`**.

**Translation Verdict on Exposure:** Across the entire plausible clearance bracket, human **`Css,u` (`0.045–1.49 nM`)** directly brackets FK-866's **on-target NAMPT `Ki` (`0.2–0.3 nM`) and cellular NAD⁺ depletion `IC50` (`0.0301 nM`)** — confirming why hematopoietic toxicity already limits human dosing — while leaving a **41× to 1,360× exposure deficit** below even the hypothetical ROCK2 docking `Kd` (`61.3 nM`). Liposomal, phytosome, or sublingual delivery **cannot** decouple ROCK2 engagement from lethal/blinding systemic NAMPT ablation; only total scaffold redesign eliminating the exposed 3-pyridyl NAMPT/CYP3A4 pharmacophore would be rational, which yields an entirely different chemical entity.

---

## 4. Aging Biology Paradox & Regimen Classification

**Classification: `REJECTED_CLINICAL_SAFETY`** (unfit for chronic daily **and** intermittent pulse dosing).

Beyond clinical thrombocytopenia and unrescuable retinal toxicity, NAMPT suppression directly accelerates multiple aging hallmarks:
- **Premature senescence induction:** FK-866 drives keratinocyte differentiation/senescence (`PMID: 30776433`), endothelial senescence with pro-inflammatory p38/COX2 prostanoid signaling (`PMID: 42159653`), and mirrors age-related RPE NAMPT decline driving retinal senescence (`PMID: 29905535`).
- **Tissue degeneration:** Genetic NAMPT loss reduces muscle NAD⁺ by 85% causing fiber degeneration and weakness (`PMID: 27508874`), impairs BMSC osteogenesis/fracture repair (`PMID: 35193674`), and induces dopaminergic/hippocampal neurodegeneration (`PMID: 39489186`, `PMID: 36441480`).
- **Note on intermittent pulse dosing:** Even single 96-h oncology cycles spaced 21–28 days apart caused DLT thrombocytopenia without efficacy (`PMID: 17924057`, `19789873`). Intermittent dosing does not rescue the **~200–1,360× inverted selectivity** favoring NAMPT over ROCK2.

**Key Open Data Gaps (non-blocking for rejection):** Exact numeric human `Css`/`t1/2` (paywalled `PMID: 17924057`), `NCT00432107`/`NCT00435084` clinical results, human oral `%F`, hERG `IC50`, and CNS `Kp,uu`. None could overturn the proven clinical DLT, retinal class toxicity, and anti-aging NAD⁺-depletion paradox.

**Recommendation:** Permanently **reject** `rock2_BROAD_01809` (FK-866 / daporinad) from experimental follow-up against ROCK2. Benchmark future ROCK2 geroprotective screens against validated, non-NAMPT-depleting scaffolds such as belumosudil (`CHEMBL2005186`) or fasudil (`CHEMBL541388`).