<!-- task_key=deep_red_team:15pgdh_CHEMBL4435184:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL4435184` (`CHEMBL4435184`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`; `CHEMBL1293255`; UniProt `P15428`)  
**Candidate:** `CHEMBL4435184` — `(4-(2-(4-ethylphenoxy)ethyl)piperazin-1-yl)(1H-indol-2-yl)methanone`  
**SMILES:** `CCc1ccc(OCCN2CCN(C(=O)c3cc4ccccc4[nH]3)CC2)cc1`  
**InChIKey:** `YFXKXPJODMVGSV-UHFFFAOYSA-N` | **Formula:** `C23H27N3O2` | **MW:** `377.49 Da`  
**Tier 6 Verdict:** **`DOWNGRADE_RISK`** *(with **partial `PATENT_BLOCK`** for CNS/neuro-aging indications under `US12145922B2`)*

---

## 1. Executive Summary & Identity Correction

Round 1 (`PROMISING_NOVEL`) correctly noted good *in silico* docking (`-10.745 kcal/mol`, MD RMSD `1.88 Å`, interaction energy `-43.08 kcal/mol`), drug-like bulk descriptors (QED `0.71`, 0 Ro5 violations, 0 ChEMBL structural alerts), and a weak D3 dopamine receptor (`D3R`) readout (`EC50 = 1,600 nM`). However, Tier 6 verification exposes **four critical translational and IP blind spots** that invalidate `PROMISING_NOVEL`:

1. **Identity & Prior-Art Correction:** `CHEMBL4435184` is **not** a novel catalog scaffold—it is the **4-ethylphenoxy congener** of the NIH/NCATS/NINDS selective `D3R` agonist probe **ML417** (`CHEMBL4476784`, CAS `1386162-69-1`, 4-methoxyphenoxy, Tanimoto `81.48%`). Note that several public web summaries erroneously conflate `4-ethylphenoxy` with ML417; ChEMBL verifies ML417 is `4-methoxyphenoxy` (`HAZPAMUWUHDPDA-UHFFFAOYSA-N`, `C22H25N3O3`, MW `379.46`). `CHEMBL4435184` itself is explicitly published in **Moritz et al., *J. Med. Chem.* 2020** (`PMID:32342685`, `DOI:10.1021/acs.jmedchem.0c00424`; `CHEMBL4402608`) and tabulated in **`US11634404B2`** (`CHEMBL5729677`).
2. **Patent Block & Zero Composition-of-Matter (CoM) Exclusivity:** While granted CoM patents **`US11634404B2`** (exp. `2039-11-23`) and **`EP3442955B1`** (active in DE/FR/GB/CH/IE/BE) restrict `R1` to `pyridyl` or a `fused 5-membered heterocycle` (literally *excluding* `4-ethylphenyl`), the active US continuation **`US12145922B2`** (granted `2024-11-19`) claims **method-of-use for `R1 = optionally substituted phenyl` (encompassing `4-ethylphenyl`), `W = O`, `R2 = 1H-indol-2-yl`, `R3 = R4 = H`** in **Alzheimer's disease, dementia, Parkinson's disease, and cognitive dysfunction**—directly blocking US CNS/neuro-aging `15-PGDH` indications (`PMID:40397680`, `PMID:42398271`). Because `CHEMBL4435184` is public prior art, **no CoM patent is obtainable** even for peripheral sarcopenia.
3. **Unrecognized Cardiotropic / GPCR Off-Target Liability:** `CHEMBL4435184` is a **full `D3R` agonist** (`EC50 = 1,600 nM`, `Emax = 98%`, `D2R IC50 > 50,000 nM`). Across its closest ChEMBL analog **ML417** (`81.48%` Tanimoto), broad PDSP/Cerep profiling revealed **potent `β1`-adrenergic binding (`Ki = 77.0 nM`)**, **`σ1` (`Ki = 383.0 nM`)**, **`5-HT2B` (`Ki = 674.0 nM`; 80% antagonism at `10 μM`)**, `GPR183` (`88%` inhibition), `S1PR5` (`77%`), and `CCKAR` (`63%`). None of these were assayed on `CHEMBL4435184`.
4. **Zero Primary Target, hERG, PPB, or Human PK Data:** No experimental `15-PGDH` `IC50`/`Ki` exists (target benchmarks: `SW033291` `Ki,app = 0.1 nM` / `IC50 = 1.5 nM`, `PMID:26068857`; `MF-300` `IC50 ≈ 1.6 nM`, `NCT07921420`). Zero experimental `hERG` (`CHEMBL240`), `CYP`, plasma protein binding (`f_u`), or oral PK data exist across all 22 `≥0.70`-Tanimoto ChEMBL analogs, despite a classic **`1-(2-aryloxyethyl)piperazine` hERG/QT pharmacophore** and higher lipophilicity than ML417 (`ALogP 3.57` vs `3.01`).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

All records from **Patent Family ID `59215881`** (Assignees: U.S. HHS/NIH, University of Kansas, UNC Chapel Hill; earliest priority `2016-04-14`, PCT `WO2017181004A1`, filing `2017-04-14`) were audited directly against claim text:

| Patent / Pub | Type & Jurisdiction | Legal Status & Key Dates | Relevant Claim Scope (`Formula I`) | Literal Read on `CHEMBL4435184` (`W=O, R1=4-Et-Ph, R2=1H-indol-2-yl`) |
| :--- | :--- | :--- | :--- | :--- |
| **`US11634404B2`** (`US16/093,365`, `CHEMBL5729677`) | CoM & MoU (US) | **Active**; granted `2023-04-25`; 4th-yr fee paid `2026-10-26`; **exp. `2039-11-23`** | Claim 1: `R1 = pyridyl` or `phenyl fused to 5-membered heterocycle` | **NO literal CoM hit** (monocyclic `4-ethylphenyl` excluded from Claim 1). Spec explicitly discloses `R1 = aryl` & assay data (`CHEMBL5739213`). |
| **`EP3442955B1`** | CoM (EP) | **Active** (DE/FR/GB/CH/IE/BE Yr 10 paid Apr–May 2026; lapsed HU/TR/MT/CY/MK/SM; UPC opt-out `2023-06-01`) | Claim 1: `R1 = phenyl fused to 5-membered heterocycle` or `pyridyl` | **NO literal CoM hit** in EP validated states. Same `R1` prosecution narrowing as `US11634404B2`. |
| **`US12145922B2`** (`US18/111,241`) | **MoU Continuation (US)** | **Active**; filed `2023-02-17`; granted `2024-11-19`; base term `2037-04-14` *(verify PTA/TD on USPTO Patent Center)* | Claim 1: `W = O/S`, **`R1 = phenyl` (opt. subst. `C1–C6` hydrocarbyl)**, **`R2 = 6,5-bicyclic heteroaryl` (5-ring attachment)**, `R3/R4 = H/Me` | **LITERAL BLOCK for CNS/neuro-aging**: PD, dyskinesia, **Alzheimer's disease & dementia**, Huntington's, RLS, depression/bipolar, schizophrenia, **cognitive dysfunction**, SUDs. **Not blocked** for peripheral sarcopenia/fibrosis. |
| **`WO2013158649A1` / `US9790233B2`** | 15-PGDH Target IP | Foundational SW033291-series family | Thienopyridine / bicyclic sulfoxide 15-PGDH inhibitors | Distinct chemotype; **monitor broad MoU claims** for tissue regeneration / aged muscle rejuvenation (`PMID:33303683`). |
| **`WO2021151014A1`, `WO2024158931A1`, `WO2024254599A1`, `WO2026024888A1`** | 15-PGDH Target IP | Active/pending next-gen filings (incl. indole/piperazine building blocks) | Substituted heteroaryls/cyclic amines inhibiting `15-PGDH`/`HPGD` | **Full claim-chart clearance required** before peripheral MoU filing; indole-piperazine motifs recur in recent filings. |

**Commercial FTO Bottom Line:** Prior-art publication (`PMID:32342685`, `US20210323941A1`) permanently bars new CoM claims on `CHEMBL4435184`. Because `US12145922B2` demonstrates active continuation mining of the broad `R1 = aryl` specification, **additional continuations targeting CoM or broadened MoU cannot be excluded**. Without a scaffold hop, investability is poor for peripheral sarcopenia (MoU-only) and **blocked in the US** for AD/PD/dementia.

---

## 3. ChEMBL Close-Analog Selectivity (`≥ 0.70` Tanimoto) & Structural Alerts

Querying ChEMBL similarity (`≥ 70%`) retrieved **22 analogs** (413 total activity rows). Selected SAR & off-target highlights:

| ChEMBL ID | Tanimoto | `R1` / Linker Variation vs `CHEMBL4435184` | `D3R` (`CHEMBL234`) `EC50` / `Emax` | `D2R` (`CHEMBL217`) `IC50` / `EC50` | Notable Off-Targets / Notes |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **`CHEMBL4435184`** | `100.0%` | **`4-Et-Ph`, `-OCH2CH2-`** (query) | **`1,600 nM` (`98%`)** | `IC50 > 50,000 nM` | Source: `CHEMBL4402608` & `US11634404B2` (`Table 4 #98` value match). Zero non-D2/D3 data. |
| `CHEMBL4442016` | `84.91%` | `4-OEt-Ph` | `> 100,000 nM` | `> 100,000 nM` | Steep para-steric cliff at `D3R`. |
| **`CHEMBL4476784`** (**ML417**) | **`81.48%`** | **`4-OMe-Ph`** (`ALogP 3.01`, `PSA 57.80`) | `38.0 nM` (`103%`, β-arr); `1.2 / 0.18 nM` (G/pERK); `520 nM`; `Ki 350–3,700 nM` | `EC50 > 10,000 nM`; `IC50 > 50,000 nM` | **`β1` `Ki = 77.0 nM`**; **`σ1` `Ki = 383 nM`**; **`5-HT2B` `Ki = 674 nM`** (80% antag @ `10 μM`); `5-HT1A` `Ki = 2,108 nM`; `σ2` `2,750 nM`; `α2C` `2,841 nM`; `5-HT2C` `5,997 nM`; `GPR183` `88%`, `S1PR5` `77%`, `CCKAR` `63%` inhib @ `10 μM`. |
| `CHEMBL4461237` | `81.48%` | `4-Me-Ph` | `151 nM` (`91%`) | `IC50 > 100,000 nM` | 10× more potent at `D3R` than `4-Et`. |
| `CHEMBL4574338` | `80.77%` | Unsubstituted `Ph` | **`9.2 nM`** (`83%`) | `IC50 = 535 nM` (`EC50 1,800 nM`) | Unsubstituted phenyl loses `D3/D2` selectivity. |
| `CHEMBL4581907` / `4574586` / `4456795` | `78.18%` | `4-Br` / `4-Cl` / `4-F` `Ph` | `105` / `114` / `126 nM` (`90–118%`) | `>100k` / `>50k` / `9,700 nM` | Halogens restore potent `D3R` agonism (`~13×` stronger than `4-Et`). |
| `CHEMBL4472566` | `72.41%` | `3-OMe-Ph` | **`33.8 nM`** (`105%`) | `EC50 = 2,300 nM` | Meta-methoxy retains high `D3R` potency. |
| `CHEMBL4550539` | `72.41%` | `5-indolyl` | `60.9 nM` (`84%`) | `IC50 = 440 nM` | Dual `D3/D2` ligand. |
| `CHEMBL4442293` | `73.68%` | `4-OMe-Ph`, `-(CH2)3O-` | ND | `IC50 = 691 nM` (`97%`) | Linker extension shifts activity to `D2R` antagonism. |

*(ChEMBL also mis-assigns ML417's `5-HT2C` `[3H]-mesulergine` assay, `Ki = 5,997 nM`, under target ID `CHEMBL1833` alongside `5-HT2B` `Ki = 674 nM`.)*

**Structural Alerts, Reactive Metabolites & Assay Interference:**
- **Formal Alerts:** `0` ChEMBL structural alerts; `0` Lipinski Ro5 violations (`ALogP 3.57`, `TPSA 48.57 Å²`, `HBD 1`, `HBA 3`, `RTB 6`, `QED 0.71`).
- **Medicinal-Chemistry Soft Spots:** (1) **`4-ethylphenyl` benzylic C–H hydroxylation** (`→` 1-(4-hydroxyphenyl)ethanol / ketone) and **ether `O`-dealkylation** (`→ 4-ethylphenol` + N-hydroxyethylpiperazine); (2) **`1H-indole` C2–C3 oxidation/epoxidation** potential (CYP-bioactivation check via GSH/KCN trapping required); (3) **Basic tertiary aryloxyethylpiperazine** (`pKa` est. `~7.2–8.2`, >50% protonated at pH 7.4) coupled to hydrophobic aryl caps (`ALogP 3.57`) matches the canonical **hERG/QT and phospholipidosis pharmacophore**; (4) **No experimental `hERG` (`CHEMBL240`) data exist for any of the 22 analogs**.
- **Assay Interference:** Indole chromophore/fluorescence and low aqueous solubility (analog ML417 = `1.1 μg/mL` / `2.90 μM`; `CHEMBL4435184` `+0.56` logP units higher, est. `<1 μg/mL`) create **colloidal aggregation, precipitation, and optical/fluorescence quenching risks** in `15-PGDH` `NAD+`/`NADH` (340 nm) or coupled-fluorescence HTS assays. Counter-screen with `0.01%` Triton X-100 and orthogonal LC-MS `PGE2 → 15-keto-PGE2` readout.

---

## 4. Quantitative PK, Free-Concentration (`Cmax,u`) Math & Safety Audit

Because **`CHEMBL4435184` has zero PK/PPB data**, exposure is benchmarked *strictly by analogy* to **ML417** (`CHEMBL4476784`, `20 mg/kg IP`, C57BL/6 mouse, `CHEMBL4402608`; MW `379.46`):
- **Plasma `Cmax,total`:** `6,500 ng/mL` = **`17,129.6 nM` (`17.13 μM`)** | `Tmax = 0.5 h` | **`t1/2 = 3.44 h`**
- **Brain `Cmax,total`:** `28,000 ng/mL` = **`73,789.1 nM` (`73.79 μM`)** | `Tmax = 0.25 h` | **`t1/2 = 4.23 h`** | **`Kp,total = 4.31`** *(strong CNS accumulation!)*
- **ADME:** PAMPA `541 × 10⁻⁶ cm/s` (high); **liver microsomal `t1/2 = 21.2 min` (`0.3533 h`)** (moderate–high clearance; species unspecified in ChEMBL); **aqueous solubility = `1.1 μg/mL` (`2.90 μM`)** (very low — oral absorption/formulation risk).

**Unbound `Cmax,u` Sensitivity Math (`Cmax,u = Cmax,total × f_u`; `f_u` assumed, unmeasured):**

| Assumed `f_u` | Mouse Plasma `Cmax,u` | `Cmax,u / β1 Ki` (`77 nM`) | `Cmax,u / σ1 Ki` (`383 nM`) | `Cmax,u / 5-HT2B Ki` (`674 nM`) | `Cmax,u / D3R EC50` (`1,600 nM`, `4435184`) | `Cmax,u / 5-HT1A Ki` (`2,108 nM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`0.01`** (99% bound) | **`171.3 nM`** | **`2.22×`** ⚠️ | `0.45×` | `0.25×` | `0.11×` | `0.08×` |
| **`0.05`** (95% bound) | **`856.5 nM`** | **`11.12×`** 🛑 | **`2.24×`** ⚠️ | **`1.27×`** ⚠️ | `0.54×` | `0.41×` |
| **`0.10`** (90% bound) | **`1,713.0 nM`** | **`22.25×`** 🛑 | **`4.47×`** 🛑 | **`2.54×`** ⚠️ | **`1.07×`** ⚠️ | `0.81×` |

**Target-Engagement Feasibility Check (`15-PGDH`):** At `f_u = 0.05`, achieving `Cmax,u = 1× IC50` for a hypothetical **`1 μM` (or `10 μM`) `15-PGDH` inhibitor** would require **`Cmax,total = 20 μM` (or `200 μM`)** — exceeding ML417's `20 mg/kg IP` plasma peak (`17.1 μM`) and **far surpassing** its aqueous solubility (`2.9 μM`), while saturating **`β1` (`>260×` if `Cmax,total = 200 μM`)**, **`σ1`**, **`5-HT2B`**, and **`D3R`** (note: brain `Cmax,u` at `f_u = 0.05` would hit `3,690 nM`, i.e., `2.3×` `CHEMBL4435184`'s `D3R` `EC50`!).

**Toxicity & On-Target `15-PGDH` Chronic vs. Pulse Feasibility:**
- **AMES:** ML417 (`Compound 1`, `US11634404B2` Table 10) was negative in **TA98/TA100 ± S9 up to `2,000 μg/mL`**, but **lacks TA1535, TA1537, and *E. coli* WP2** (incomplete OECD TG 471 panel). Untested for `CHEMBL4435184`.
- **Cytotoxicity / DILI:** ML417 HepG2 HCS `AC50 > 50,000 nM` across 6 readouts (nuclear size, DNA structure, permeability, mitochondrial mass/Δψm, cytochrome C). **No primary hepatocyte, BSEP, or DILI data.**
- **Cardiovascular (`hERG`/QT, `β1`, `5-HT2B`):** **Zero `hERG` patch-clamp data**; high risk given `ALogP 3.57` + basic piperazine. `5-HT2B` requires direct functional testing on `CHEMBL4435184` (ML417 was an antagonist, not agonist, avoiding classic valvulopathy *if* preserved in the `4-Et` analog). `β1` antagonism/binding (`77 nM` analog) risks bradycardia/hypotension/impaired exercise capacity in frail elderly sarcopenia patients!
- **On-Target `15-PGDH` Liability:** `15-PGDH` (`P15428`; PDB `2GDZ`, `1.65 Å` w/ `NAD+`; catalytic `Tyr151`, pocket `Ser138/Gln148/Ala140/Leu139/Met143/Gly184/Ile190`) is a **GI/colorectal tumor suppressor** (`PMID:15574495`). Germline loss-of-function (including `Ala140Pro`) causes **primary hypertrophic osteoarthropathy (`PHO`)**—digital clubbing, pachydermia, and periostosis (`PMID:18500342`). Chronic systemic elevation of `PGE2` poses **oncogenic promotion and musculoskeletal overgrowth risks**, arguing for **pulsed/intermittent or locally targeted dosing** (and strict GI/neoplasia exclusion monitoring as in `MF-300` `NCT07921420`).

---

## 5. Master FTO & Liability Matrix

| Dimension | Finding / Quantitative Evidence | Risk Rating | De-Risking / Kill Criterion |
| :--- | :--- | :---: | :--- |
| **US CNS-Aging FTO** | **`US12145922B2` Claim 1** literally covers `CHEMBL4435184` for AD, dementia, PD, cognitive dysfunction | **HIGH (BLOCK)** | Exclude CNS/neuro-aging in US or design outside `W-CH2CH2-piperazine-C(=O)R2` |
| **CoM Patentability** | Disclosed prior art (`PMID:32342685`, `US11634404B2`); excluded from `US11634404B2`/`EP3442955B1` Claim 1 (`R1`) | **HIGH** | No CoM possible; scaffold-hop required (e.g., replace piperazine/indole-2-carbonyl) |
| **15-PGDH MoU Patents** | `WO2013158649A1`, `WO2021151014A1`, `WO2024158931A1`, `WO2024254599A1`, `WO2026024888A1` | **MEDIUM–HIGH** | Full freedom-to-operate claim chart by patent counsel before any peripheral IND work |
| **Primary Target Potency** | Zero `CHEMBL1293255` `IC50`/`Ki`; docked at `NAD302_A` vs `0.1–1.6 nM` benchmarks (`SW033291`/`MF-300`) | **HIGH (DATA GAP)** | Biochemical `h15-PGDH` LC-MS `IC50` (+ `NAD+` competition test & `0.01%` Triton); **kill if `> 1 μM`** |
| **GPCR Off-Targets** | Self: `D3R EC50 = 1,600 nM` (`Emax 98%`). Analog ML417: `β1 Ki 77 nM`, `σ1 383 nM`, `5-HT2B 674 nM` | **HIGH** | Direct `β1`, `5-HT2B` (agonist!), `σ1`, `GPR183`, `S1PR5`, `D3R` panel; **kill if `5-HT2B` agonist or `SI < 30×`** |
| **hERG / QT Liability** | `0` experimental records across 22 analogs; basic aryloxyethylpiperazine, `ALogP 3.57` | **HIGH (DATA GAP)** | Automated patch-clamp `hERG` `IC50`; **kill if `hERG IC50 / Cmax,u < 30×`** |
| **PK / Solubility / CYP** | Analog: sol. `1.1 μg/mL` (`2.9 μM`), microsome `t1/2 = 21.2 min`, `Kp = 4.31`; `4-Et` benzylic soft spot | **MEDIUM–HIGH** | Human/mouse PPB (`f_u`), kinetic sol., HLM/MLM `t1/2`, CYP1A2/2C9/2C19/2D6/3A4, GSH trapping, PO PK |
| **AMES / DILI** | Analog: TA98/TA100 neg (`2,000 μg/mL`); HepG2 `> 50 μM`; missing TA1535/1537/WP2 & BSEP | **MEDIUM** | Full 5-strain OECD TG 471 Ames + primary hepatocyte/BSEP panel |
| **On-Target `15-PGDH`** | Tumor suppressor (`PMID:15574495`); `PHO` (`PMID:18500342`); `MF-300` Ph2 bench (`NCT07921420`) | **MEDIUM** | Validate pulsed-dose PK/PD (`PGE-MUM`), exclude neoplasia, benchmark vs `SW033291`/`MF-300` |

**Recommendation:** **DOWNGRADE to `DOWNGRADE_RISK` (Conditional Low-Priority Tool Only).** Do **not** advance `CHEMBL4435184` into *in vivo* aging studies unless it first passes a low-cost orthogonal `h15-PGDH` LC-MS assay (`IC50 ≤ 100–500 nM`, `NAD+`-competitive mechanism confirmed), manual `hERG` (`>10 μM`), and `β1`/`5-HT2B`-agonist counter-screens (`SI ≥ 30×`). Even if active, treat solely as a **scaffold-hopping starting point** to escape `US12145922B2` and eliminate the aryloxyethylpiperazine `β1`/`hERG`/CNS pharmacophore.