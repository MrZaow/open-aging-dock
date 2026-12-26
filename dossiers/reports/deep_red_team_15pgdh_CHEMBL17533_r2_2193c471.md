<!-- task_key=deep_red_team:15pgdh_CHEMBL17533:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL17533` (`15pgdh_CHEMBL17533`)

- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `CHEMBL1293255`, `UniProt:P15428`, 266 aa)
- **Candidate:** `CHEMBL17533` | `O=S(=O)(Nc1cccc(SCc2ccc3ccccc3n2)c1)C(F)(F)F` | InChIKey `AGFZARUDZBXHDL-UHFFFAOYSA-N` | Formula `C17H13F3N2O2S2` (MW `398.43 Da`)
- **IUPAC Name:** 1,1,1-trifluoro-N-[3-[(quinolin-2-ylmethyl)sulfanyl]phenyl]methanesulfonamide
- **Round 1 Prior Verdict:** `PROMISING_NOVEL` (MD `STABLE_BINDER`, `consensus_kcal = -10.133`, `RMSD = 2.99 Å`, `interaction = -36.1 kcal/mol`, `max_tanimoto = 0.1481`, `QED = 0.6281`, `0` Ro5)
- **Round 2 Red-Team Verdict:** **`DOWNGRADE_RISK`** *(critical mischaracterization of prior pharmacology, missed Phase 2 oxa-isostere ritolukast below the 0.70 Tanimoto gate, experimentally verified OXPHOS mitochondrial uncoupling liability, self-opposing COX/PGE2-synthesis inhibition, zero experimental 15-PGDH potency, and MoU patent overhang)*

---

## 1. Executive Summary & Correction of Prior-Round Errors

`CHEMBL17533` is **not** a benign, pharmacologically silent scaffold. It is the exact **O → S thioether isostere** of **ritolukast (`Wy-48,252`, `CHEMBL17344`, CAS `111974-60-8`)**, a discontinued Phase 2 oral cysteinyl leukotriene receptor (CysLT1/LTD4) antagonist developed by Wyeth/American Home Products (Musser et al., *J Med Chem* 1989;32:1176–83, `PMID:2498516`, `DOI:10.1021/jm00126a006`).

**Three decisive errors invalidate the prior `PROMISING_NOVEL` rationale:**
1. **Inverted sibling attribution:** Prior notes cited *"benign CysLT1 (85% inhib) pharmacology vs sibling CHEMBL17809."* In `CHEMBL1124479` (`PMID:2498516`), `CHEMBL17809` (3-quinolinylmethoxy isomer) is the **inactive** sibling (`-3.0%` inhibition, `CHEMBL685980`), whereas **`CHEMBL17533` is the potent, orally active LTD4 antagonist**: **85.0%** intraduodenal (`CHEMBL685980`) and **97.0%** peroral (`CHEMBL680881`) inhibition of LTD4-induced bronchoconstriction, plus **59.0%** peroral inhibition of ovalbumin-induced bronchoconstriction (`CHEMBL879035`) at 25 mg/kg in guinea pig.
2. **Tanimoto blind spot at `≥ 0.70`:** ChEMBL circular fingerprint similarity returned `0` hits besides self at `≥ 0.70` only because the single-atom `O → S` linker swap drops similarity to **`0.6364`** (`CHEMBL17344`, ritolukast), while `CHEMBL440459` sits at **`0.6607`** and `CHEMBL17020` at **`0.6415`**. Low `max_tanimoto = 0.1481` reflects orthogonality to *15-PGDH* chemotypes (`SW033291`), not chemical novelty or safety.
3. **Class-defining mitochondrial & PD paradox flags:** Parent oxa-isostere ritolukast (`CHEMBL17344`) is **experimentally positive as an OXPHOS mitochondrial uncoupler** in isolated rat liver mitochondria (RST) (`PMID:30525499`, *Chem Res Toxicol* 2019;32:156–167; MitoTox `PMID:34266386`) and inhibits **COX/PGE2 synthesis (`IC50 = 3.3–4.3 µM`)** and **5-LOX (`IC50 = 2.0–4.6 µM`)** (`PMID:2454830`, `PMID:1635053`). Raising lipophilicity by `ΔALogP = +0.71` (`4.08 → 4.79`) via `O → S` substitution characteristically *amplifies* protonophoric uncoupling and DILI risk.

---

## 2. Patent / Freedom-to-Operate (FTO) & Competitive Landscape

| IP / Asset Layer | Identifier / Source | Assignee / Sponsor | Scope & Relevance to `CHEMBL17533` | FTO Risk Rating |
| :--- | :--- | :--- | :--- | :--- |
| **Legacy CoM / Prior Art** | `PMID:2498516` (`CHEMBL1124479`, 1989); `DOI:10.1021/jm00126a006` | Wyeth / American Home Products (historical) | Publicly discloses `CHEMBL17533`, ritolukast (`Wy-48,252`), and close analogs for LTD4 antagonism. Any 1980s CoM patents expired ~2005–2009; `patent_id` is null in ChEMBL. *(Note: `EP0349062A1` is a separate Merck Frosst Canada quinoline ether alkanoic acid filing, not ritolukast.)* | **Public Domain CoM** — no CoM block, **no novel CoM patentability** |
| **Aging / Tissue Rejuvenation MoU** | `WO2020252146A1` & `WO2021252936A1` | Leland Stanford Junior University | Broad method-of-use (MoU) filings covering rejuvenation of aged tissues/muscle (sarcopenia) via 15-PGDH inhibition (`PMID:33303683`, *Science* 2021). | **HIGH MoU Risk** — licensing/invalidity analysis needed if granted broadly |
| **15-PGDH Thienopyridine CoM** | `US-9790233-B2` (`CHEMBL5726509`, 2017) | Academic / Rodeo-derived series | `SW033291` / `SW209415` thienopyridine sulfoxides (`IC50 = 0.97–2.53 nM`). Structurally orthogonal to `CHEMBL17533`. | **Low CoM Risk** (distinct scaffold) |
| **15-PGDH Heteroaryl Amide CoM** | `US-11345702-B1` (`CHEMBL5729136`, 2022) | 15-PGDH inhibitor portfolio | Piperidine-amide bicyclics (`CHEMBL5915247`, `IC50 = 0.5 nM`). Structurally orthogonal. | **Low CoM Risk** (distinct scaffold) |
| **Clinical Benchmarks** | `NCT07613684` (Phase 1, `COMPLETED`, n=100); `NCT07921420` (Phase 2b, `NOT_YET_RECRUITING`, n=225) | Epirium Bio Inc. (`MF-300`) | Oral reversible 15-PGDH inhibitor targeting sarcopenia (24 weeks QD, age ≥ 65). First-in-class clinical precedent; `0` trials for ritolukast/`Wy-48252` on ClinicalTrials.gov. | **High Commercial Bar** (differentiation required) |

**Regulatory Footnote:** `CF3SO2–` contains a fully fluorinated methyl (`-CF3`), technically meeting the OECD 2021 chemical PFAS definition (EU ECHA universal PFAS restriction context). Human pharmaceuticals carry derogation pathways, but CMC/environmental persistence warrants tracking in EU filings.

---

## 3. ChEMBL Close-Analog SAR, Physicochemical & Structural Alert Audit

Querying ChEMBL similarity at `≥ 0.50`–`0.65` revealed the **entire `Wy-48,252` analog cluster missed by the `≥ 0.70` screen** (`CHEMBL1124479`, 48 compounds, 114 activities):

| ChEMBL ID | Relation / Structural Delta | Tanimoto (ChEMBL) | MW | ALogP | PSA (Å²) | QED | Known Experimental Pharmacology (`CHEMBL1124479` & refs) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL17533`** | **Query (`-S-CH2-`, meta, `-CF3`)** | **1.0000** | **398.43** | **4.79** | **59.06** | **0.63** | LTD4 GP bronchoconstriction: **85%** i.d., **97%** p.o.; OVA: **59%** p.o. (25 mg/kg). **15-PGDH: `0` records** |
| `CHEMBL440459` | `-S-CH2-`, meta, tosyl | `0.6607` | 420.56 | 5.64 | 59.06 | 0.41 | LTD4 GP i.d.: **10.0%** (1 Ro5 violation) |
| `CHEMBL17020` | `-S-CH2-`, **ortho**, `-CF3` | `0.6415` | 398.43 | 4.79 | 59.06 | 0.63 | LTD4 GP i.d.: **-5.0%** (strict meta regioselectivity) |
| **`CHEMBL17344`** | **`-O-CH2-`, meta, `-CF3` (Ritolukast / Wy-48,252, Phase 2)** | **`0.6364`** | **382.36** | **4.08** | **68.29** | **0.72** | CysLT1 `Ki = 35 nM`, `pKB = 7.7–7.8` (`Kd = 23.99 nM`); LTD4 GP **99%** i.d./**100%** p.o. (`ID50 = 0.1 mg/kg` i.g.); OVA `ID50 = 0.6 mg/kg` i.g.; **5-LOX `IC50 = 2.0–4.6 µM`**; **COX/TxB2 `IC50 = 3.3–9.1 µM`**; **LTC4 `IC50 = 4.4 µM`**; **PGE2 synth. `IC50 = 4.3 µM`**; `F = 49–102%`; `T1/2 = 0.5–17.7 h` |
| `CHEMBL17937` | `Wy-48,090` (naphthyl, `-O-CH2-`) | `0.5593` | — | — | — | — | LTD4 `pKB = 7.04`; **5-LOX `IC50 = 230 nM`**; COX `IC50 = 11.9 µM`; rat paw edema **63%** |
| `CHEMBL17809` | 3-quinolinylmethoxy isomer | `<0.50` | 382.36 | 4.08 | 68.29 | 0.72 | LTD4 GP i.d.: **-3.0%** (inactive sibling misread in R1) |
| `CHEMBL4061483` | `SW033291` (15-PGDH benchmark) | `0.1481`* | 412.61 | 6.18 | 61.97 | 0.38 | **15-PGDH `Ki = 0.1 nM`**, `IC50 = 2.2–2.53 nM` (`PMID:28398755`, `CHEMBL4049436`/`CHEMBL5726493`) |
| `CHEMBL4072253` | `SW209415` (15-PGDH benchmark) | — | 336.51 | 4.51 | 61.97 | 0.70 | **15-PGDH `IC50 = 0.97–1.0 nM`** (cryo-EM `PDB:8CVN`, 2.4 Å) |

*\*`max_tanimoto = 0.1481` from task payload against known 15-PGDH actives; modern 2025 bicyclic leads reach `IC50 = 0.05–0.3 nM` (`CHEMBL6151495`, `CHEMBL6115043`, `PMID:40104792`).*

### Structural & Binding-Site Assessment (`UniProt:P15428`, `PDB:2GDZ`, 1.65 Å, `PMID:21072165`)
All reported docking contacts (`ALA140`, `ASN95`, `GLN148`, `GLY184`, `ILE190`, `ILE194`, `LEU139`, `LEU191`, `MET143`, `NAD302`) map accurately onto the human `P15428` hydrophobic substrate-binding pocket adjacent to `NAD+`. Notably, **no direct contact with catalytic-triad residues `SER138`, `TYR151`, or `LYS155`** is listed, unlike the polar anchoring critical for `SW033291` enantioselectivity (`PMID:28398755`). Docking `-10.133 kcal/mol` without catalytic-triad H-bonds provides **zero confidence** of sub-micromolar 15-PGDH potency.

### Physicochemical, Structural-Alert & Reactive-Metabolite Profile
- **Rule violations:** `0` Ro5, **FAIL Pfizer 3/75** (`ALogP 4.79 > 3` AND `PSA 59.06 < 75` → elevated promiscuous tox risk), **FAIL GSK 4/400** (`ALogP 4.79 > 4`; MW `398.43 Da` at boundary).
- **Ionization / `LogD7.4` (Henderson–Hasselbalch, aryl triflamide `pKa ≈ 4.35`, lit. range `4.0–4.5`):** `LogD7.4 = 4.79 − log10(1 + 10^(7.4−4.35)) = 1.74` (`99.91%` anionic at pH 7.4). For `pKa = 4.0–5.0`, `LogD7.4 = 1.39–2.39`.
- **ChEMBL structural alerts:** `MLSMR: Hetero_hetero` (`*[N,S,O]-&!@[N,S,O][#6]`), **false positive** triggered by the benign sulfonamide `N–S` bond (identical alert on ritolukast). PAINS-free; low dye/fluorescence-quenching or classic aggregation alert, though high neutral `ALogP = 4.79` requires kinetic solubility & detergent-shift (`±0.01% Triton X-100`) counter-screening to rule out colloidal aggregation in any biochemical 15-PGDH assay.
- **TRUE Med-Chem Liabilities (missed by PAINS/MLSMR):**
  1. **Protonophoric mitochondrial uncoupler warhead:** Lipophilic aryl trifluoromethanesulfonanilide (`-NHSO2CF3`, `pKa ≈ 4.35`) sits dead-center in the classic `pKa 3–8` proton-shuttling window (same class as mefluidide/perfluidone).
  2. **Benzylic-like thioether (`Ar–S–CH2–quinolin-2-yl`):** Vulnerable to rapid CYP/FMO S-oxidation (chiral sulfoxide/sulfone metabolites, potentially shifting PK and target profile) and oxidative `S–C` cleavage yielding a **free thiophenol** (`3-triflamidothiophenol` → disulfides, GSH depletion, covalent protein adducts).
  3. **Quinoline core:** Potential CYP-mediated `N`-oxidation and arene epoxidation (check Ames `±S9`).

---

## 4. Quantitative PK, Free-Concentration (`Cmax,u`) Math & FTO/Liability Matrix

No experimental human PK or `15-PGDH IC50` exists for `CHEMBL17533`. Using its exact oxa-isostere **ritolukast (`CHEMBL17344`)** benchmark (`Cmax = 6.543 µM` cited in `PMID:30525499`; animal `F = 49–102%`, `T1/2 = 0.5–17.7 h` in `CHEMBL1125472`; guinea pig functional `t1/2 ≈ 5 h` in `PMID:2780767`) with expected albumin-bound acidic free fraction `f_u = 0.01–0.10`:

| Scenario (`Cmax,tot`, `f_u`) | Free `Cmax,u` (nM) | `Cmax,u` / CysLT1 `Ki` (35 nM) | `Cmax,u` / hyp. 15-PGDH `IC50` (100 nM) | `Cmax,u` / hyp. 15-PGDH `IC50` (1,000 nM) | Total `Cmax` / COX-PGE2 `IC50` (4.3 µM) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`6.543 µM`, `f_u = 0.01`** | **65.4 nM** | **1.87×** | 0.65× | 0.065× | **1.52×** (1.98× vs COX 3.3 µM) |
| **`6.543 µM`, `f_u = 0.02`** | **130.9 nM** | **3.74×** | 1.31× | 0.131× | **1.52×** |
| **`6.543 µM`, `f_u = 0.05`** | **327.2 nM** | **9.35×** | 3.27× | 0.327× | **1.52×** |
| `6.543 µM`, `f_u = 0.10` | 654.3 nM | 18.69× | 6.54× | 0.654× | 1.52× |
| `1.0 µM`, `f_u = 0.02` | 20.0 nM | 0.57× | 0.20× | 0.020× | 0.23× |

**Interpretation:** Even under optimistic `f_u = 0.02–0.05`, free `Cmax,u` (`131–327 nM`) **saturates CysLT1 (`3.7–9.4× Ki`)** while failing to cover a typical unoptimized `1 µM` docking hit (`0.13–0.33× IC50`). Pushing total `Cmax` to achieve `≥ 3× Cmax,u / IC50` for a `1 µM` 15-PGDH inhibitor would demand `60–150 µM` total plasma—**10–23× above ritolukast `Cmax` (`6.543 µM`)**, crashing directly into **OXPHOS uncoupling**, **COX/PGE2-synthesis inhibition (PD paradox)**, and **5-LOX/LTC4 blockade**.

### Structured FTO & Safety Liability Table

| Domain | Evidence / Finding | Severity | Required Mitigation / Go–No-Go Gate |
| :--- | :--- | :---: | :--- |
| **OXPHOS / Mitochondrial Tox & DILI** | Ritolukast (`CHEMBL17344`) **uncouples OXPHOS** in isolated rat liver mitochondria (RST) (`PMID:30525499`, `PMID:34266386`). Aryl triflamide (`pKa ≈ 4.35`) + higher `ALogP` (`4.79` vs `4.08`) worsen uncoupling. Class comparator **zafirlukast** carries FDA hepatotoxicity warnings. | **CRITICAL** | **No-Go if uncoupling `EC50 < 10× Cmax,u`**; run Seahorse/RST + HepG2 Glu/Gal ratio + primary hepatocyte ATP/BSEP assays |
| **On-Target PD Paradox (PGE2)** | Ritolukast inhibits **COX/TxB2 (`3.3–9.1 µM`)** and **PGE2 synthesis (`4.3 µM`)** (`PMID:2454830`, `PMID:1635053`), directly opposing 15-PGDH inhibition. | **HIGH** | Measure human whole-blood `PGE2`, `5-LOX`/`LTB4`, `COX-1/2` IC50; require `>30×` selectivity over COX/PGE2 synthesis |
| **Primary Off-Target (CysLT1)** | `CHEMBL17533` = **97% p.o. LTD4 blockade** (`CHEMBL680881`). Class comparator **montelukast** carries FDA **neuropsychiatric Boxed Warning**; elderly aging cohort heightened risk. | **HIGH** | Require human CysLT1 radioligand `Ki` + BBB Kp,uu; demand `>30–100×` 15-PGDH/CysLT1 selectivity (unlikely without scaffold redesign) |
| **AMES / hERG / QT / CYP DDI** | **No experimental data** for `CHEMBL17533`. No classical nitro/aniline Ames alert, but quinoline epoxidation/thiol cleavage risk. High lipophilicity (`ALogP 4.79`) + acidic sulfonamide risk **CYP2C9/2C8 DDI** (cf. zafirlukast warfarin DDI / montelukast CYP2C8) & hERG. | **HIGH** | Full panel: Ames (`±S9`, TA98/TA100/TA1535/TA1537), patch-clamp **hERG** (`IC50/Cmax,u ≥ 30×`), `CYP2C8/2C9/3A4` TDI, hepatocyte GSH trapping |
| **On-Target 15-PGDH Oncology Risk** | Chronic `PGE2` elevation drives colon cancer **EMT/metastasis** (`PMID:36288851`, *Anticancer Res* 2022;42:5385–96), balanced against tissue rejuvenation (`PMID:26068857`, `PMID:41308124`, `PMID:42398271`). | **MODERATE–HIGH** | **Pulse / intermittent dosing** or local delivery preferred over chronic systemic exposure; requires `t1/2` ~2–8 h & biomarker-guided (`PGE-MUM`) washout |
| **Patent / FTO** | Public domain CoM (`PMID:2498516`, 1989); Stanford aging MoU (`WO2020252146A1` / `WO2021252936A1`). | **MODERATE–HIGH** | Legal FTO opinion on Stanford MoU claims before any indication-specific investment; scaffold-hop to restore CoM IP |

---

## 5. Final Recommendation: `DOWNGRADE_RISK`

**Deprioritize `CHEMBL17533` from Tier C advancement** unless a single **cheap experimental gate** clears it (not recommended over orthogonal 15-PGDH scaffolds such as `SW209415`/bicyclics):
1. Biochemical human `15-PGDH` (`P15428`) `IC50` **± detergent (`0.01% Triton X-100`)** — kill immediately if `IC50 > 100 nM` (given `SW033291 Ki = 0.1 nM`, 2025 leads `0.05–0.3 nM`, and `CysLT1` liability ~`35 nM`).
2. Simultaneously run **RST/Seahorse mitochondrial uncoupling** + **HepG2 Glu/Gal**, **COX/PGE2-synthesis**, and **human CysLT1** counter-screens.
3. If pursuing medicinal chemistry instead, **eliminate the acidic aryl triflamide (`-NHSO2CF3`) protonophore** and replace the **metabolically labile benzylic thioether**, recognizing that doing so removes the entire pharmacophore of `CHEMBL17533`.

*Key Verified References: `PMID:2498516`, `PMID:2454830`, `PMID:2780767`, `PMID:3399681`, `PMID:1635053`, `PMID:2104935`, `PMID:2157010`, `PMID:1849993`, `PMID:8709092`, `PMID:30525499` (`DOI:10.1021/acs.chemrestox.8b00246`), `PMID:34266386`, `PMID:21072165` (`PDB:2GDZ`), `PMID:26068857`, `PMID:28398755`, `PMID:33303683`, `PMID:36288851`, `PMID:40104792`, `PMID:41308124`, `PMID:42398271`; `NCT07613684`, `NCT07921420`; `WO2020252146A1`, `WO2021252936A1`, `US-9790233-B2`, `US-11345702-B1`.*