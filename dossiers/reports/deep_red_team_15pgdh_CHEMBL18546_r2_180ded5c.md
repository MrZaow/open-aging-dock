<!-- task_key=deep_red_team:15pgdh_CHEMBL18546:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL18546` (`CHEMBL18546`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`, 266 aa)  
**Candidate:** `CHEMBL18546` (`2-hydroxy-N-phenylquinoline-3-carboxamide`; dominant physiological lactam tautomer: `2-oxo-N-phenyl-1,2-dihydroquinoline-3-carboxamide`)  
**SMILES (input enol / lactam tautomer):** `O=C(Nc1ccccc1)c1cc2ccccc2nc1O` / `O=C(Nc1ccccc1)c1cc2ccccc2[nH]c1=O`  
**Standard InChIKey:** `DZOOMZBMCVCDDF-UHFFFAOYSA-N` (tautomer-invariant mobile-H layer)  
**Formula / Physicochemistry (ChEMBL):** `C16H12N2O2` | MW `264.28` | ALogP `3.19` | TPSA `62.22 Å²` | HBA `3` | HBD `2` | RTB `2` | Aromatic rings `3` | Heavy atoms `20` | **`Fsp3 = 0.00` (0/16 `sp³` carbons)** | QED `0.75` (`0.7468`) | Ro5 violations `0` | ChEMBL alerts `0`  
**In Silico Baseline:** Consensus `-9.872 kcal/mol` | MD `STABLE_BINDER` (RMSD `1.261 Å`, interaction `-35.55 kcal/mol`) | Prior verdict: `PROMISING_NOVEL` (Round 1)  
**Round 2 Verdict:** **`DOWNGRADE_RISK`** *(no confirmed CoM `PATENT_BLOCK`, but severe translational, tautomer-SAR, class-toxicity, assay-interference, and MoU-FTO liabilities)*

---

## 1. Executive Red-Team Summary (Why Round 1 `PROMISING_NOVEL` Fails Audit)

Round 1 treated `CHEMBL18546` as a "clean, compact catalog scaffold" with "clean cell tox (`>100 µM` PC-3)" and `0` close ChEMBL analogs. Multi-source verification overturns four core assumptions:

1. **Disguised Legacy Drug Class (`PMID:12643940`):** `CHEMBL18546` is not an uncharacterized catalog singleton—it originates from Shi et al. (*Bioorg Med Chem Lett* 2003, `13(6):1187–1189`, `CHEMBL1136663`) as a des-4-hydroxy, des-*N,N′*-dimethyl analog of **roquinimex/linomide (`CHEMBL11672`)**, placing it squarely in the quinoline-3-carboxanilide family whose clinical precedents suffered Phase III termination for **cardiopulmonary toxicity/MI/death** (`PMID:10802775`) and **EMA CHMP refusal** for preclinical carcinogenicity, hepatotoxicity, and CV signals (`PMID:27042003`).
2. **Tautomer Blind Spot Masked ≥0.70 ChEMBL Analogs:** Querying ChEMBL with the minor 2-hydroxyquinoline enol tautomer returns only self (`1` hit ≥0.70). Querying the **dominant physiological 2-quinolone lactam tautomer** retrieves **3 missed analogs ≥0.70 Tanimoto** (`CHEMBL4855645`, `0.756`; `CHEMBL4875412`, `0.714`; `CHEMBL4861522`, `0.714` from `PMID:34269579`). Moreover, enol similarity ≥0.50 hits **salicylanilide (`CHEMBL82970`, `0.514`)**, a classic protonophoric mitochondrial uncoupler scaffold.
3. **Unestablished Target Potency vs Non-Clean Primary-Cell Cytotoxicity:** `CHEMBL18546` has **zero experimental `15-PGDH` bioactivity** (vs picomolar–nanomolar clinical/tool benchmarks `0.05–3 nM`). Round 1 cited `PC-3 >100 µM` while omitting **`HUVEC IC50 = 22.26 µM` (`pChEMBL 4.65`, `CHEMBL691555`)** in primary human endothelial cells—only 1.6× weaker than roquinimex (`13.95 µM`).
4. **High Assay-Artifact & Chronic On-Target Risk:** Standard `15-PGDH` HTS assays (`US11345702B1`, `CHEMBL5729136`) monitor **NADH fluorescence at ex/em `340/485 nm`**, directly overlapping 2-quinolone/carbostyril absorption (`~330–340 nm`) and blue emission (`380–460+ nm`). Chronically inhibiting `15-PGDH` (a GI tumor suppressor, `PMID:15574495`) also enhances colon cancer metastasis via EMT induction (`PMID:36288851`).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

Exact **composition-of-matter (CoM)** of `CHEMBL18546` is **public-domain prior art** (explicitly published in 2003, `PMID:12643940`, and synthetically derivative of roquinimex chemistry). No exact CoM patent claiming `CHEMBL18546` as a `15-PGDH` inhibitor was identified, so this is **not** a hard CoM `PATENT_BLOCK`. However, **aging/sarcopenia/OA method-of-use (MoU) FTO is crowded** and adjacent bicyclic lactam chemotypes are actively patented:

| Patent / Publication | Assignee / Origin | Scope & Relevance to `CHEMBL18546` | FTO Risk |
| :--- | :--- | :--- | :--- |
| `PMID:12643940` (`CHEMBL1136663`, 2003) | Shi et al., *BMCL* | Direct public disclosure of `CHEMBL18546` (CAM/HUVEC/PC-3 SAR vs linomide). Destroys CoM novelty; prevents CoM patenting of unmodified hit. | **No CoM exclusivity** |
| `WO2020252146A1` (2020) | Stanford University | *Methods of rejuvenating aged tissue by inhibiting 15-PGDH* (covers aging/sarcopenia/muscle rejuvenation via `15-PGDH` blockade). | **HIGH (MoU FTO)** |
| `US20240100027A1` (2024) | Stanford University | *Inhibition of 15-PGDH to improve joint structure and function* (cartilage/OA small-molecule MoU claims). | **HIGH (MoU FTO)** |
| `WO2021151014A1` / `US11345702B1` (`CHEMBL5729136`, 2021–22) | Myoforte Therapeutics / Univ. licensors | Broad heterocyclic `15-PGDH` inhibitor Markush claims (`IC50` down to `0.5 nM`, e.g., `CHEMBL5915247`). Also discloses `340/485 nm` NADH fluorescence HTS assay. | **MOD–HIGH (Markush check required)** |
| `US9790233B2` (2017) & `US10301320B2` (2019) | Case Western / UT System / Univ. Kentucky | First-generation `SW033291` family (`CHEMBL4061483` `0.76 nM`, `CHEMBL4072253` `0.97 nM`), thieno[2,3-b]pyridine sulfoxides—structurally distinct core. | **LOW (CoM) / MOD (indication)** |
| `PMID:36322935` (*J Med Chem* 2022) | UT Southwestern / Case Western | Quinoxaline amides (`SW222746`, `IC50 ~3 nM`); **explicitly explores 2-oxo-1,2-dihydroquinoline / isoquinolone rings** as "northwest" `15-PGDH` substituents. | **MOD (prior art on quinolone motif)** |
| `WO2017103851` | Prostaglandin-pathway filing | Quinoline-3-carboxamides claimed for **H-PGDS** (not `15-PGDH`), highlighting off-target cross-screening liability across PG enzymes. | **LOW (FTO) / MOD (selectivity)** |

**IP Strategy Implication:** Unmodified `CHEMBL18546` is **unpatentable for CoM** and likely encumbered by Stanford MoU claims for muscle/joint aging. Advancement requires a chemically differentiated, `sp³`-enriched analog series with novel `15-PGDH` contacts and formal Markush clearance against `WO2021151014A1` / `US11345702B1`.

---

## 3. Structural Biology, ChEMBL Close-Analog SAR & Assay-Interference Risks

### 3.1 Binding-Mode Critique vs `PDB:2GDZ` (`1.65 Å`, `PMID:21072165`) & `15-PGDH` Benchmarks
- Human `15-PGDH` (UniProt `P15428`) catalytic base is **`Tyr151`**, substrate binding includes residue **`138`** and **`Gln148`**, and `NAD(+)` contacts residues `12–20, 36–37, 63–65, 91, 151–155, 186–188`.
- `CHEMBL18546` contacts `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`—engaging `Gln148` and `NAD(+)` plus hydrophobic tunnel residues, **without engaging catalytic `Tyr151` or `138`**. While plausible for an uncompetitive/substrate-tunnel π-stacker onto `NAD302_A`, docking `-9.872 kcal/mol` and MM/MD `-35.55 kcal/mol` frequently over-reward **flat, neutral, `Fsp3 = 0.00` aromatics** (`3` rings) stacking on the nicotinamide ring.
- **Potency bar (`CHEMBL1293255`: `26,086` records, `783` IC50, `3` Ki):** Leading ligands achieve `IC50 = 0.05–0.97 nM` (`CHEMBL6151495` `0.05 nM`, `CHEMBL6170291` `0.05 nM` [`PMID:40104792`]; `CHEMBL5915247` `0.5 nM` [`US11345702B1`]; `CHEMBL4061483` `0.76 nM` [`US9790233B2`]; `SW033291` `Ki = 0.1 nM` [`PMID:26068857`]; `SW222746` `~3 nM` [`PMID:36322935`]). No experimental `15-PGDH` value exists for `CHEMBL18546`.

### 3.2 ChEMBL Close Analogs (Tautomer-Corrected ≥0.70 Tanimoto) & Linomide SAR (`CHEMBL1136663`)

| Compound (`ChEMBL`) | Relationship / Key Change | Source | Key Measured Bioactivity | Selectivity / Risk Readout |
| :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL18546`** | Parent hit (`2-OH / 2-oxo` anilide) | `PMID:12643940` | `HUVEC IC50 = 22.26 µM`; `PC-3 >100 µM`; `CAM >100 µg/embryo` | Primary endothelial antiprolif. flag; **0 `15-PGDH` data** |
| `CHEMBL4855645` | Keto `3-Cl` anilide (`0.756` Tanimoto) | `PMID:34269579` | `hMAO-A 2.65%`, `hMAO-B 8.9%` inhib. (`10 µM`) | Clean vs MAO-A/B; missed by enol query |
| `CHEMBL4875412` | Keto `2,4-diMe` anilide (`0.714`) | `PMID:34269579` | `hMAO-A 1.32%`, `hMAO-B 8.1%` inhib. (`10 µM`) | Clean vs MAO-A/B; missed by enol query |
| `CHEMBL4861522` | Keto `3,4-diCl` anilide (`0.714`) | `PMID:34269579` | Phosphate-buffer solubility `>10 µM` | Flat quinolinone-anilide solubility flag |
| `CHEMBL11672` (**Roquinimex**) | Same-paper `1-Me, 4-OH, N-Me` congener | `PMID:12643940` / `10802775` | `HUVEC 13.95 µM`; `CAM 60.1 µg/embryo`; `PR AC50 29 µM`; luc `25.1 µM` | Phase III MS **terminated** (MI, serositis, death) |
| `CHEMBL17368` | Same-paper `2,4-diOH` anilide | `PMID:12643940` | `HUVEC 4.0 µM`; `CAM 0.87 µg/embryo`; `PC-3 >100 µM` | 69× linomide CAM potency; endothelial tox scales up |
| `CHEMBL66092` (**Laquinimod**) | `5-Cl, 4-OH, 1-Me, N-Et` drug analog | `PMID:27042003` / `28243182` | Phase III RRMS (`0.6 mg/d`); AhR modulator (`PMID:42211725`) | **EMA CHMP refused (2014)**: preclinical liver/cancer/CV |
| `CHEMBL2107784` (**Tasquinimod**) | `5-OMe, 4-OH, N-Me-p-CF3` drug analog | `PMID:25193858` / `27298414` | **`HDAC4 Kd = 10 nM`**, S100A9 binder; Phase III mCRPC | Off-target **HDAC4/S100A9** class liability |
| `CHEMBL82970` (**Salicylanilide**) | Enol-form analog (`0.514` Tanimoto) | ChEMBL ref | Classic anthelmintic protonophore | Mitochondrial uncoupling alert (intramol. H-bond) |

### 3.3 Structural Alerts, Reactive Metabolites & Assay Interference
- **In-silico filter blind spot:** `0` ChEMBL structural alerts (PAINS/Brenk clean), yet **real medicinal-chemistry liabilities** exist: (i) **anilide hydrolysis → free aniline** via hepatic amidases/carboxylesterases (risk of N-hydroxylation to phenylhydroxylamine/nitrosobenzene: methemoglobinemia, hepatotoxicity, Ames mutagenicity); (ii) **`Fsp3 = 0.00` planar polyaromatic-like topology** (crystal packing, colloidal aggregation, DNA intercalation, CYP/hERG binding); (iii) **salicylanilide-mimic intramolecular H-bond** (`2-OH···O=C` or `C=O···HN`) risking weak-acid mitochondrial protonophore activity; (iv) **C-4 / C-6 quinolinone oxidation** (aldehyde oxidase / CYP3A4).
- **Direct Fluorescence Interference:** `CHEMBL5729136` (`US11345702B1`) runs at **`ex/em = 340/485 nm`** (NADH readout). Unsubstituted 2-quinolones absorb at **`~330–340 nm`** and emit **`380–460+ nm`**, posing severe inner-filter / autofluorescence false-signal risk. **Mandatory primary confirmation:** orthogonal **LC-MS/MS** (`PGE2 → 15-keto-PGE2`) with `0.01–0.05%` Tween-20 detergent sensitivity test and DLS aggregation check.

---

## 4. Quantitative PK, Unbound Exposure (`Cmax,u`) & Safety-Margin Analysis

**Data gap:** `CHEMBL18546` has **zero human or preclinical PK, `fu`, AMES, hERG, or DILI data**. Class comparators establish the realistic translational envelope:
- **Roquinimex (`0.2 mg/kg` PO, `PMID:9171853`):** `Cmax = 4.0 µM` (`~1,233 ng/mL` at MW `308.34`), `tmax = 1.2 h`, **`t1/2 = 42 h`**.
- **Laquinimod (`0.6 mg/d` PO, `PMID:27042003` & EMA CHMP):** **PPB `>98%` (`fu < 0.02`)**, `t1/2 ≈ 71–80 h`, rapid `tmax ~1 h`, CYP3A4 substrate, low `Vss ~10 L`.
- **Tasquinimod (`0.5–1 mg/d` PO, `PMID:25193858`):** total plasma `<1 µM`, albumin Sudlow Site I `Kd <35 µM`, `t1/2 ≈ 40 ± 16 h`, CYP3A4-cleared.
- **Clinical `15-PGDH` comparator (`MF-300`, Epirium Bio):** Phase 1 `NCT07613684` (n=100, completed Oct 2025); Phase 2b sarcopenia `NCT07921420` (n=225, `75` & `200 mg` QD × 24 wks, not yet recruiting).

### Free-Concentration Feasibility Math (`MW = 264.28`; reversible 80% occupancy = `Cmax,u ≥ 4 × IC50`)

| Safety / Efficacy Constraint | Target `Cmax,u` Ceiling | Implied Total `Cmax` (`fu = 0.02` / `fu = 0.10`) | Required `15-PGDH` `IC50` (80% TE, `4×`) |
| :--- | :--- | :--- | :--- |
| **`100×` margin vs `HUVEC` (`22.26 µM`)** | `≤ 222.6 nM` | `11.13 µM` (`2.94 µg/mL`) / `2.23 µM` (`588 ng/mL`) | **`≤ 55.7 nM`** (`≤ 24.7 nM` for 90% TE) |
| **Redfern `30×` vs hypothetical hERG `10 µM`** | `≤ 333.3 nM` | `16.67 µM` (`4.41 µg/mL`) / `3.33 µM` (`881 ng/mL`) | **`≤ 83.3 nM`** |
| **If hit `15-PGDH IC50 = 1,000 nM` (typical docking)** | Needs `4,000 nM` | `200 µM` (`fu=0.02`) / `40 µM` (`fu=0.10`) | **Margin vs HUVEC = `5.6×` (FAIL)** |
| **If roquinimex-like `Cmax = 4.0 µM` (`fu 0.02–0.10`)** | `80–400 nM` (est.) | `4.0 µM` (`1,057 ng/mL`) | Needs **`IC50 ≤ 20–100 nM`** at `Cmax` (`≤ 2–10 nM` at `Cmin`) |

**Key PK/Safety Insight:** The quinoline-3-carboxamide class carries **long half-lives (`40–80 h`)** and **high albumin binding**, amplifying accumulation under chronic daily dosing—exactly the regimen linked to roquinimex serositis/MI (`PMID:10802775`) and laquinimod liver/CV flags. Conversely, chronic systemic `15-PGDH` inhibition conflicts with `15-PGDH`'s tumor-suppressor role in GI cancers (`PMID:15574495`) and preclinical colon-cancer EMT/metastasis promotion (`PMID:36288851`). **Only pulsed/intermittent or locally targeted dosing** (with pre-malignant GI lesion exclusion) is defensible for geroscience translation (`PMID:33303683`).

---

## 5. Consolidated FTO & Liability Matrix

| Dimension | Finding | Severity | Required Mitigation / Go–No-Go Gate |
| :--- | :--- | :--- | :--- |
| **CoM / MoU FTO** | Public-domain CoM (`PMID:12643940`); Stanford MoU (`WO2020252146A1`, `US20240100027A1`); `WO2021151014A1` Markush. | **HIGH (MoU)** | Redesign novel `sp³` core for CoM IP + counsel FTO opinion on Stanford MoU. |
| **Target Validation** | **No experimental `15-PGDH IC50/Ki`**; docking omits `Tyr151`. | **CRITICAL** | Orthogonal **LC-MS/MS** `15-PGDH` `IC50` (NOT `340/485 nm` fluorescence); **Go: `≤100 nM`** (with path to `<10 nM`). |
| **Assay Interference** | 2-quinolone fluorophore overlaps `340/485 nm` NADH assay (`US11345702B1`); `Fsp3 = 0.00`. | **HIGH** | Counter-screen ±Tween-20, DLS aggregation, spectral blank, SPR/ITC direct binding. |
| **Primary-Cell Tox** | `HUVEC IC50 = 22.26 µM` (`CHEMBL691555`), omitted in Round 1. | **HIGH** | Re-test HUVEC/HepG2/cardiomyocyte cytotoxicity; **Go: SI ≥100×** over `15-PGDH IC50`. |
| **Class Tox (MI/Serositis/DILI)** | Roquinimex Phase III halted (`PMID:10802775`); laquinimod CHMP refused (`PMID:27042003`). | **HIGH** | 28-day rat/dog telemetry + troponin/echo/pericardial histopath; avoid long `t1/2` (`>24 h`). |
| **hERG / QT** | Unmeasured; neutral/lipophilic flat quinoline (`ALogP 3.19`). | **MODERATE** | Manual patch-clamp hERG (`IC50 >10 µM`, `≥30× Cmax,u`), `NaV1.5/CaV1.2` panel. |
| **AMES / Reactive Metab.** | Possible amidase hydrolysis to **aniline**; C-4/C-6 oxidation. | **MODERATE** | Ames (±S9), micronucleus, hepatocyte metabolite ID (quantify free aniline `<0.1%`), GSH trapping. |
| **Off-Target Panel** | Class hits: **HDAC4** (`10 nM` tasquinimod), **S100A9**, **AhR**, **H-PGDS**, mitochondrial uncoupling (salicylanilide mimic). | **HIGH** | Counter-screen HDAC4, S100A9, AhR, H-PGDS, COX-1/2, SDRs (`17β-HSD`, `CBR1`), Seahorse OCR. |
| **On-Target Oncology** | `15-PGDH` loss/inhibition promotes CRC EMT & metastasis (`PMID:15574495`, `36288851`). | **HIGH (Chronic)** | Pulsed/intermittent PK paradigm; verify no dysplasia/adenoma promotion in *ApcMin* / PDAC models. |
| **ADME / PK** | No `fu`, solubility, CYP3A4/TDI, or `t1/2` data; `Fsp3 = 0.00`. | **MODERATE** | Kinetic solubility (`>50 µM` pH 7.4), human/mouse `CLint`, PPB, CYP3A4/AOX1 phenotyping. |

---

## 6. Final Verdict & Concrete Next Steps

**Verdict: `DOWNGRADE_RISK`** — Do **not** advance `CHEMBL18546` as a "clean novel" lead. Demote from Round 1 `PROMISING_NOVEL` to **de-prioritized experimental validation / hit-to-lead benchmark only**. Execute a **low-cost Tier-0 kill-switch assay** (`LC-MS/MS` human `15-PGDH` `IC50` with detergent + HUVEC counter-screen + Seahorse OCR + Ames mini-screen) before any synthetic expansion. **Kill immediately if `15-PGDH IC50 > 500 nM` or `HUVEC/15-PGDH SI < 30×`.** If active (`≤100 nM`), pivot off the flat unsubstituted anilide to break planarity (`Fsp3 > 0.25`), eliminate aniline release (e.g., aliphatic/heteroaryl replacements), escape `340/485 nm` fluorescence interference, shorten `t1/2` for pulsed dosing, and secure independent CoM/MoU FTO.