<!-- task_key=deep_red_team:nlrp3_CHEMBL13638:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `CHEMBL13638` — NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`)

**Verdict:** `DOWNGRADE_RISK` | **Round:** 2 (`tier_c_promising_followup`) | **Prior Verdict:** `PROMISING_NOVEL`  
**Canonical SMILES:** `N#Cc1cccc(NC(=O)NC2CCCC(NC(=O)Nc3cccc(C#N)c3)C2)c1`  
**InChIKey:** `QNTKYCSCAPMCNS-UHFFFAOYSA-N` | **Formula:** `C22H22N6O2` | **Stage:** `Catalog` (no clinical trials)

---

## 1. Executive Summary

While `CHEMBL13638` (1,1′-(cyclohexane-1,3-diyl)bis(3-(3-cyanophenyl)urea)) clears basic Lipinski/PAINS filters (0 Ro5 violations, 0 ChEMBL structural alerts, QED `0.62`, consensus docking `-9.356 kcal/mol`, MD `STABLE_BINDER`, RMSD `2.654 Å`, interaction energy `-39.95 kcal/mol`), **six converging translational, medicinal-chemistry, IP, and safety liabilities** preclude `CONFIRMED` status:

1. **Zero NLRP3 validation & pharmacophore mismatch:** No NLRP3 bioactivity records exist for `CHEMBL13638` or any of **429 ChEMBL neighbors (`Tanimoto ≥ 0.40`)**. Unlike canonical NACHT-pocket sulfonylureas anchored anionically to `ARG578`/`ARG351` (PDB `7PZC`, `PMID:35114687`), this neutral bis-urea relies on four uncharged NH donors (`HBD = 4`, `TPSA = 129.84 Å²`) that incur severe desolvation penalties.
2. **Unresolved stereochemistry:** Two unassigned stereocenters on the 1,3-diaminocyclohexane ring conflate **3 chemical entities** (*meso*-`cis` `(1R,3S)` vs enantiomeric *trans* `(1R,3R)/(1S,3S)`), only one implicit conformer of which was docked/simulated.
3. **"Brick-dust" solubility & poor CNS exposure:** Symmetric bis-arylureas form high-`Tm` H-bonded crystal lattices (Yalkowsky GSE `1.2–3.7 µM` at `Tm = 250–300 °C`), and **CNS MPO = `2.52 / 6.00`** (`PMID:22778837`), failing brain-penetrant neuroinflammation criteria.
4. **Severe off-target / phenotypic confounding:** ChEMBL neighbors (`Tanimoto 0.42–0.58`) are **sub-nanomolar to nanomolar `EPHX2` (sEH) and `EPHX1` (mEH) inhibitors** (`IC50 = 0.4–190 nM`), `mGluR5` NAMs (`231 nM`), `Smoothened` inhibitors (`72 nM`), and `CyPA` ligands (`4.2–9.5 µM`). Because sEH inhibition independently suppresses NLRP3 activation (`PMID:31319469`), cell-based IL-1β readouts carry major false-positive risk.
5. **Prior-art COM destruction (expired patents):** Guilford Pharmaceuticals disclosed this series in `PMID:12646018` (`CHEMBL1136731`, 2003) and expired patents `US6,656,971 B2` / `US6,677,376 B2`. There is **no active COM patent block**, so verdict is `DOWNGRADE_RISK` (not `PATENT_BLOCK`), yet COM novelty is gone.
6. **Class-level NLRP3 DILI & impurity alerts:** First-in-class sulfonylurea MCC950 and even furan-free, solubilized `GDC-2394` caused clinical DILI (`PMID:37350225`), while synthetic precursor/cleavage product `3-aminobenzonitrile` (`CAS 2237-30-1`) is a methemoglobin former requiring ICH M7 purge control.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

| Patent / Publication | Assignee / Authors | Priority / Grant & Legal Status | Structural / Use Scope vs `CHEMBL13638` | FTO Impact |
| :--- | :--- | :--- | :--- | :--- |
| **`PMID:12646018`** (`10.1021/jm020409u`; `CHEMBL1136731`) | Wu et al., *J. Med. Chem.* 2003 (Guilford) | Published 2003 (public domain prior art) | **Exact structure `CHEMBL13638` disclosed** (22% rat CyPA inhibition at 10 µM; ChEMBL text `"10 M"` typo). | **Destroys COM novelty**; no infringement risk. |
| **`US6,656,971 B2`** (App `10/057,203`) | Guilford Pharmaceuticals Inc. | Filed `2002-01-28`, granted `2003-12-02` — **Expired (~Jan 2022)** | Trisubstituted carbocyclic / 1,3-diaminocyclohexane bis-urea cyclophilin-binding compounds (neuroprotection). | Expired; historical prior art only. |
| **`US6,677,376 B2`** (App `09/656,898`; family incl. `WO2002059080`, `US6,593,362`) | Guilford Pharmaceuticals Inc. | Filed `2000-09-07`, granted `2004-01-13` — **Expired (~Sep 2020)** | Non-peptidic carbocyclic cyclophilin ligands and uses. | Expired; historical prior art only. |
| **`US-8815951-B2`** (`CHEMBL3639101`) | Epoxide hydrolase patent (2014) | Granted 2014 — **Likely active** | Covers mono-urea `CHEMBL3661383` (`1-(4-cyanophenyl)-3-cyclohexylurea`, `Tanimoto 0.58`, `EPHX1 IC50 60–100 nM`) for inflammation. | **Low–moderate Markush review flag**; legal counsel must verify whether bis-ureas fall outside claim genus. |
| **`WO2019/121691`**, **`WO2019/166621`**, **`WO2019/025467`** | NodThera, Inflazome, et al. | Active NLRP3 patent families (2019+) | Sulfonylurea / acylsulfonylurea / MCC950-scaffold NLRP3 inhibitors; cyanophenyl/cyclohexyl appear in generic Markush lists. | **No apparent literal overlap** (neutral bis-urea lacks sulfonylurea linker), but Markush FTO check required for any analoging toward sulfonylureas. |

**Commercial IP takeaway:** Composition-of-matter (COM) protection on flat `CHEMBL13638` is **unobtainable** due to `PMID:12646018`. Future IP would depend on **weaker Method-of-Use (NLRP3/aging)**, single-stereoisomer, crystalline-form, or novel core-modified analog claims.

---

## 3. Structural Mechanism, Stereochemistry & ChEMBL Analog Selectivity

### 3.1 Binding-Site Critique (`Q96P20` NACHT Pocket)
The docked contact list (`ALA227_A`, `ALA228_A`, `GLY229_A`, `PRO352_A`, `ILE411_A`, `LEU413_A`, `PHE575_A`, `ARG578_A`, `GLU629_A`, `ASP662_A`) maps precisely to the **canonical MCC950/CRID3 allosteric NACHT cleft** bridging NBD/HD1/WHD/HD2 and Walker A (`ALA227–GLY229`), confirmed in cryo-EM `7PZC` (`PMID:35114687`), crystal structure `7ALV` (`PMID:34687713`), and `7VTP` (and mechanistically established in `PMID:31086327`).
- **Key gap vs proven chemotypes:** MCC950 (`CHEMBL3183703`, `IC50 = 8.0–8.1 nM`, `LE = 0.396`, `LLE = 5.11`; `PMID:25686105`, `PMID:29338910`, `PMID:31699536`), GDC-2394, DFV890, VTX2735, ZYIL1, and NT-0796 leverage a **deprotonated acidic sulfonylurea/acylsulfonamide** sandwiched electrostatically between `ARG578` and `ARG351`. `CHEMBL13638` is **neutral** (arylurea NH `pKa ~14–16`); while its urea NHs may H-bond to `GLU629`/`ASP662`, neutral bidentate urea binding must overcome desolvation of **both** urea motifs (`PSA = 129.84 Å²`). Force-field/MM-GBSA (`-39.95 kcal/mol`) often over-stabilizes buried neutral H-bonds.
- **Unassigned stereochemistry:** `NC2CCCC(NC...)C2` comprises *meso*-`cis` `(1R,3S)` (two arms syn-diequatorial or diaxial, enabling intramolecular bis-urea H-bonding) plus enantiomeric *trans* `(1R,3R)` and `(1S,3S)` (one axial, one equatorial). Pure diastereomers must be synthesized and tested separately; **3× difference in conformation can swing potency by >100-fold**.

### 3.2 ChEMBL Bioactivity & Close-Analog Selectivity (`Tanimoto ≥ 0.70` and `0.42–0.58`)
- **At `≥ 0.70` Tanimoto:** **1 molecule only (`CHEMBL13638` itself)**; `0` non-self close analogs exist in ChEMBL. Against NLRP3 (`CHEMBL1741208`), pipeline `max_tanimoto = 0.3385` and **0 of 429 ChEMBL neighbors at `≥ 0.40` Tanimoto** have NLRP3 data.
- **Parent series (`CHEMBL1136731`, `PMID:12646018`, rat CyPA `CHEMBL2780`):** `CHEMBL13638` = 22% inhibition at 10 µM; four 1,3-bis-ureido-cyclohexane congeners (`CHEMBL13709` `4,200 nM`, `CHEMBL13411` `4,550 nM`, `CHEMBL13421` `5,090 nM`, `CHEMBL429034` `9,500 nM`) show single-digit µM CyPA inhibition (and thiourea `CHEMBL13778` `IC50 = 480 nM`).

| ChEMBL ID | Sim. | Key Motif Difference | Target (ChEMBL / UniProt) | Potency | Source / Assay |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **`CHEMBL13638`** | 1.00 | Self (3-CN bis-urea) | Rat `CyPA` (`CHEMBL2780`) | `22%` @ 10 µM | `PMID:12646018` (`CHEMBL1136731`) |
| **`CHEMBL13709`** | 0.53 | 3,5-diCl bis-urea | Rat `CyPA` (`CHEMBL2780`) | `IC50 = 4,200 nM` | `PMID:12646018` |
| **`CHEMBL3661383`** | 0.58 | 4-CN mono-cyclohexylurea | `EPHX1` mEH (`CHEMBL1968`/`P07099`; mouse `CHEMBL1075293`) | `IC50 = 100 nM` (h), `60 nM` (m) | `US-8815951-B2` (`CHEMBL3639101`) |
| **`CHEMBL192293`** | 0.53 | 3-Cl mono-cyclohexylurea | `EPHX2` sEH (`CHEMBL2409`/`P34913`; mouse `CHEMBL4140`) | `IC50 = 190 nM` (h), `70 nM` (m) | `PMID:15887969` (`CHEMBL1139516`) |
| **`CHEMBL1610486`** | 0.50 | 3-CF₃ mono-cyclohexylurea | `EPHX2` sEH (`CHEMBL2409`); qHTS `NRF2`/`Luc`/`HEK293` | `IC50 = 8.7 nM` (sEH); `0.73–23.9 µM` qHTS | `PMID:22522007` (`CHEMBL2029208`); `CHEMBL1201862` |
| **`CHEMBL1818393`** | 0.43 | 4-CN adamantylurea | `EPHX2` sEH (`CHEMBL2409`) | `IC50 = 1.1 nM` | `PMID:21840723` (`CHEMBL1817626`) |
| **`CHEMBL1818404`** | 0.42 | 3-Cl-4-Me cycloheptylurea | `EPHX2` sEH (`CHEMBL2409`) | `IC50 = 0.4 nM` | `PMID:21840723` (`CHEMBL1817626`) |
| **`CHEMBL2338587`** | 0.52 | 3-CN 1,3-cyclohexyl **diamide** | Human `mGluR5` (`CHEMBL3227`) | `IC50 = 231 nM`, `Ki = 1,275 nM` | `PMID:23357634` (`CHEMBL2331336`) |
| **`CHEMBL2043438`** | 0.53 | 3-CN arylurea heterocycle | `Smoothened` (`CHEMBL6080`) | `IC50 = 72 nM` | `PMID:24900436` (`CHEMBL2040751`) |
| **`CHEMBL1338535`** / `1580368` | 0.52 / 0.50 | Mono-aryl-cycloheptylureas | `AmpC` β-lactamase (`CHEMBL2026`) | `Potency = 708 nM` | `CHEMBL1201862` (detergent qHTS!) |
| **`CHEMBL4561771`** | 0.51 | 3-CN urea pyrimidine | `CDK8/Cyclin C` (`CHEMBL3038474`) | `IC50 = 3,478 nM` | `CHEMBL4425119` |

**Assay-interference warning:** `PAINS = 0`, yet **colloidal aggregation / precipitation** is a major risk for poorly soluble bis-arylureas (note detergent-screened `AmpC` hits `CHEMBL1338535`/`CHEMBL1580368` and `luciferase` hit `CHEMBL1610486` at `23.9 µM`). **Fluorescence quenching** by cyanophenyl rings is possible in FRET/HTRF assays. Run all biochemical NLRP3 assays with `0.01%` Triton X-100/Tween-20 plus orthogonal DLS and SPR/TSA/CETSA.

---

## 4. Physicochemical, PK, Free-Concentration Math & Clinical Benchmarking

### 4.1 Descriptors vs Clinical NLRP3 Reference (`MCC950`, `CHEMBL3183703`)

| Parameter | `CHEMBL13638` (neutral bis-urea) | `MCC950` (`CHEMBL3183703`, acidic sulfonylurea) | Translational Implication |
| :--- | :---: | :---: | :--- |
| **MW / Heavy Atoms** | `402.46 Da` / `30` | `404.49 Da` / `28` | Equivalent size; `CHEMBL13638` has lower LE at equal potency. |
| **ALogP / `Fsp3` / `AP`** | `3.68` / `0.273` (`6/22`) / `0.400` | `2.99` / — / — | Neutral `LogD7.4 ≈ 3.68` vs acidic `MCC950` (higher PPB/hERG risk). |
| **TPSA / HBD / HBA / RTB** | **`129.84 Å²`** / **`4`** / `4` / `4` | `108.64 Å²` / `3` / `5` / `4` | Passes Veber (`≤140 Å²`, `≤10` RTB; `PMID:12036371`) marginally; **high efflux risk**. |
| **Pfizer CNS MPO** (`PMID:22778837`) | **`2.52 / 6.00`** (`TPSA=0`, `HBD=0`, `logD=0.16`) | Higher (anionic, lower TPSA/HBD) | **Fails ≥4.0 BBB cutoff**; poor brain exposure for neuro-aging. |
| **Aqueous Solubility (`S`)** | ESOL `20.6 µM` (`8.3 µg/mL`, `PMID:15154768`); Yalkowsky GSE **`1.18–3.72 µM`** (`Tm = 250–300 °C`) | Solubilized as Na⁺ salt (`CHEMBL4750616`) | Classic **brick-dust** risk (`PMID:22138563`); mirrors DFV890 SDD need (`PMID:38761014`). |
| **Human NLRP3 `IC50` (cell / WB)** | **Unknown (no data)** | `8.0–8.1 nM` (MDM/THP-1); WB shift ~`627 nM` | `CHEMBL13638` lacks anchor potency proof (`LE` vs `IC50` below). |

### 4.2 Unbound Exposure (`Cmax,u`) Feasibility Matrix (No Human PK Available)
For `CHEMBL13638` (`MW = 402.46`, `N_heavy = 30`), assuming representative lipophilic-urea `fu,p = 0.01–0.10`, total plasma `Cmax` required to reach `Cmax,u = 3× IC50` (minimal efficacy) or `9× IC50` (`~IC90`, clinical benchmark matching DFV890 `IC90 = 1,340 ng/mL`, `PMID:38761014`):

| Hypothetical `IC50` | `LE` (`kcal/mol/HA`) / `LLE` | Total `Cmax` for `3× IC50` (`fu=0.10` / `0.05` / `0.01`) | Total `Cmax` for `9× IC50` / `IC90` (`fu=0.05` / `0.01`) | Feasibility vs GSE `S = 1.2–20.6 µM` |
| :---: | :---: | :---: | :---: | :--- |
| `10 nM` | `0.365` / `4.32` | `300` / `600` / `3,000 nM` (`121–1,207 ng/mL`) | `1,800` / `9,000 nM` (`724–3,622 ng/mL`) | **Feasible** if `F%` adequate (requires potent hit). |
| `100 nM` | `0.320` / `3.32` | `3,000` / `6,000` / `30,000 nM` (`1.2–12.1 µg/mL`) | `18,000` / `90,000 nM` (`7.2–36.2 µg/mL`) | **Borderline / needs ASD-SDD formulation**. |
| `1,000 nM` | `0.274` / `2.32` | `30,000` / `60,000` / `300,000 nM` (`12.1–120.7 µg/mL`) | `180,000` / `900,000 nM` (`72.4–362 µg/mL`) | **Unfeasible**; exceeds `S` by `3–50×` (renal ppt risk!). |

*(Clinical context: `MCC950` mouse `t1/2 = 3.0–3.27 h`, `Cmax = 29.0 µM` [`CHEMBL3779837`, `CHEMBL4665838`, `PMID:32980515`]; `GDC-2394` Phase 1 `t1/2 = 4.1–8.6 h`, halted at 300–900 mg BID due to 2 Grade 4 DILI events [`PMID:37350225`]; active NLRP3 clinical competitors include `VTX2735` [`NCT05812781`, `NCT06836232`], `ZYIL1` [`NCT05186051`, `NCT04731324`, `NCT04972188`], `NT-0796` [`NCT06129409`, `NCT07055516`, `NCT07220629`], `selnoflast` [`NCT07448038`], and `dapansutrile`/OLT1177 [`PMID:29378952`, `NCT07157735`, `NCT05658575`].)*

**Chronic vs pulse dosing (aging indication):** Chronic systemic NLRP3 blockade increases susceptibility to opportunistic bacterial/fungal infections and amplifies cumulative DILI exposure. Any longevity program favors **intermittent/pulsed or organ-targeted dosing** only after establishing `≥30–100×` unbound safety margins over hERG/DILI/off-targets.

---

## 5. Structured FTO, Safety & Translational Liability Matrix

| Liability Domain | Risk Level | Evidence / Structural Driver | Mandatory Gate / De-Risking Assay |
| :--- | :---: | :--- | :--- |
| **COM Patent / Prior Art** | **HIGH (IP)** / LOW (FTO) | Exact prior art `PMID:12646018`; Guilford `US6,656,971`/`US6,677,376` expired; `US-8815951-B2` active on mono-urea `CHEMBL3661383`. | External counsel Markush review (`US-8815951-B2`, `WO2019/121691`, `WO2019/166621`); redesign core for COM IP. |
| **Target Validation / Selectivity** | **CRITICAL** | 0 NLRP3 data (`≥0.40` Tanimoto); missing acidic sulfonylurea anchor (`7PZC`); sEH (`0.4–190 nM`) & mEH (`60–100 nM`) confound IL-1β (`PMID:31319469`). | Separate `cis`/`trans` isomers; direct NLRP3 ATPase / SPR / CETSA + counter-screen `EPHX2`, `EPHX1`, `CyPA`, `mGluR5`, `Smo`, `AIM2`/`NLRC4`. |
| **Solubility / PK / BBB** | **HIGH** | Brick-dust symmetric bis-urea (`S_GSE = 1.2–3.7 µM`); `CNS MPO = 2.52`; `TPSA = 129.8 Å²`, `HBD = 4`; renal ppt precedent (`PMID:36279149`). | Kinetic/thermodynamic solubility (FaSSIF/FeSSIF), `Tm` (DSC), Caco-2/MDCK-MDR1 efflux ratio, rat PK (`F%`, `CL`, `fu,p`, `Kp,uu`). |
| **DILI / Reactive Metabolites** | **HIGH (class)** | `MCC950` Phase 2 ALT/AST (`CA2` off-target `PMID:34003636` + furan); furan-free **`GDC-2394` Grade 4 DILI** (`PMID:37350225`). No furan/sulfonylurea in `CHEMBL13638`, benzonitrile generally stable (`PMID:20804202`). | Human/rat hepatocyte MetID (GSH trapping), BSEP inhibition, HepG2/PHH cytotoxicity & mitochondrial stress (`IC50 / Cmax,u ≥ 50×`), CA2 screen. |
| **AMES / Genotoxic Impurities** | **MODERATE** | Intact compound: 0 ChEMBL alerts. Cleavage/input **`3-aminobenzonitrile` (`CAS 2237-30-1`)**: methemoglobin former (oral `LD50 ~562 mg/kg`), aromatic-amine QSAR alert. | Mini-Ames ±S9 + micronucleus; ICH M7 residual aniline purge spec (`<1.5 µg/day` TTC if mutagenic) & hydrolytic cleavage stability. |
| **hERG / QT Prolongation** | **MODERATE** | Neutral (no basic amine reduces classic hERG risk), but lipophilic (`ALogP 3.68`) bis-aryl framework warrants testing. | Manual patch-clamp hERG `IC50` (target `≥30–100× Cmax,u`); CYP1A2/2C9/2C19/2D6/3A4 IC50 & TDI. |
| **Assay Interference** | **MODERATE–HIGH** | `PAINS = 0`, yet low-solubility arylureas hit `AmpC`/luciferase qHTS (`CHEMBL1201862`) via aggregation; CN-aryl quenching risk. | Detergent-sensitivity shift (`±0.01%` Triton X-100), DLS, orthogonal label-free binding (SPR/MST/DSC). |

---

## 6. Recommended Next Experimental Step (Go/No-Go Gate)

Before any hit-to-lead investment: **(1)** procure/synthesize stereodefined *meso*-`cis`, `(1R,3R)-trans`, and `(1S,3S)-trans` isomers analytically free of `3-aminobenzonitrile` (`<10 ppm`); **(2)** measure **direct NLRP3 NACHT binding (SPR/MST) and ATPase `IC50`** ± detergent alongside **LPS/nigericin THP-1/PBMC IL-1β `IC50`** and **human whole-blood shift**; **(3)** run parallel **`EPHX2`/`EPHX1` counter-screens** (must show `>30×` selectivity over sEH to rule out `PMID:31319469` confounding) and **`FaSSIF` solubility + `MDCK-MDR1`**. **Kill threshold:** direct NLRP3 `IC50 > 500 nM`, `EPHX2 IC50 ≤ NLRP3 IC50`, or thermodynamic solubility `< 5 µM` without a clear polar, COM-patentable analoging path.

**Key Primary References:** `PMID:12646018` (`CHEMBL1136731`), `PMID:25686105`, `PMID:31086327`, `PMID:35114687` (`7PZC`), `PMID:34687713` (`7ALV`), `PMID:34003636` (CA2), `PMID:36279149` & `PMID:37350225` (GDC-2394 DILI), `PMID:38761014` (DFV890 SDD), `PMID:29378952` (OLT1177), `PMID:31319469` (sEH–NLRP3), `PMID:15887969`, `PMID:22522007`, `PMID:21840723`, `PMID:23357634`, `PMID:24900436`, `PMID:22778837` (CNS MPO), `PMID:15154768` (ESOL), `PMID:12036371` (Veber), `PMID:22138563` (brick-dust), `PMID:20804202` (nitriles), `PMID:30026524`, `PMID:36669831`, `PMID:40374417`.