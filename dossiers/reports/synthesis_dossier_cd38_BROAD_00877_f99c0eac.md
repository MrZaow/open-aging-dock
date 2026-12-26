<!-- task_key=synthesis_dossier:cd38_BROAD_00877 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-pro) -->

# Translational Wet-Lab Validation Dossier: Cabotegravir (`BROAD_00877`) vs Human CD38

**Task:** `synthesis_dossier:cd38_BROAD_00877` | **Target:** CD38 (`UniProt: P28907`, `CHEMBL4660`) | **Verdict:** `SYNTHESIS_READY` *(Conditional Go/No-Go at Primary Biochemical Screen)*

> **Executive Translational Takeaway:** Cabotegravir (`CHEMBL2403238`, free acid, CAS `1051375-10-0`) is computationally predicted to bind CD38 strongly (`-10.636 kcal/mol`, MD `STABLE_BINDER`, mean RMSD `1.722 Å`), yet **zero direct enzymatic CD38 inhibition records exist** in ChEMBL (`0/58` bioactivity records) or PubMed. Crucially, the sole literature overlap (`PMID:42300985`) measures CD38 purely as a **T-cell immune-activation marker (`CD38+HLA-DR+`)**, not an enzymatic target. Because clinical plasma protein binding exceeds **`99.8%`** (`fu ≤ 0.002`), steady-state **unbound `Cmax,u` is capped at `≤ 39.5 nM` (oral `30 mg` QD) and `≤ 19.7–20.7 nM` (IM LA `400–600 mg`)**. Immediate `≤ 1 week` procurement (`$36` / `5 mg`) and a tightly controlled `ε-NAD+`/`NGD+` validation assay against reference inhibitor **78c** (`IC50 = 7.3 nM`, `Ki = 0.3 nM`) are justified to enforce a hard **`IC50 ≤ 40 nM`** repurposing gate.

---

## 1. Compound Identity, Physicochemistry & Commercial Sourcing (`≤ 1 Week`)

### 1.1 Verified Chemical Identifiers & Regulatory Status
*Note on Development Phase:* Pipeline metadata flags `Phase 3`; primary regulatory and ChEMBL records confirm **`max_phase = 4.0` (FDA/EMA approved)** as **Vocabria** (`30 mg` oral tablet), **Cabenuva** (co-packaged LA IM with rilpivirine), and **Apretude** (`600 mg` LA IM PrEP).

| Property / Identifier | Free Acid (Preferred for Assay) | Sodium Salt (Formulation Ref.) | Source |
| :--- | :--- | :--- | :--- |
| **INN / Codes** | Cabotegravir; `GSK1265744`, `GSK744`, `GSK1265744A` | Cabotegravir sodium; `GSK1265744B`, `S-265744B` | ChEMBL / FDA |
| **CAS Number** | **`1051375-10-0`** | `1051375-13-3` | Vendor / FDA |
| **ChEMBL / PubChem CID** | **`CHEMBL2403238`** / CID `54713659` | `CHEMBL3137330` / N/A | ChEMBL / PubChem |
| **Canonical SMILES** | `C[C@H]1CO[C@@H]2Cn3cc(C(=O)NCc4ccc(F)cc4F)c(=O)c(O)c3C(=O)N12` | `[Na+]` salt of enolate/pyridone core | ChEMBL |
| **InChIKey** | `WCWSTNLSLKSJPK-LKFCYVNXSA-N` | — | ChEMBL |
| **Formula / MW** | `C19H17F2N3O5` / **`405.36 g/mol`** | `C19H16F2N3NaO5` / `427.34 g/mol` | ChEMBL / FDA |
| **Physchem (ChEMBL / Lit.)** | `aLogP = 0.96` (`logP = 1.04`), `TPSA = 100.87 Å²`, `HBD = 2`, `HBA = 6`, `RTB = 3`, `Ro5 = 0`, `QED = 0.79` | Slightly more water-soluble crystalline solid | ChEMBL / Lit. |
| **Acid/Base & BCS** | `pKa ≈ 10.04` (secondary enolization `≈ -0.7`); **BCS Class II** (low solubility, high permeability) | Ionized enolate salt | FDA / Lit. |
| **Solubility** | Practically insoluble in water / pH `< 9`; `~0.04 mg/mL` (`~99 µM`) in `1:20` DMF:PBS (`pH 7.2`); **`~10 mg/mL` (`24.7 mM`) in DMSO**; `~14 mg/mL` in DMF | Slightly soluble in water | Cayman / FDA |
| **Spectral Flags** | UV `λmax = 257–258 nm` (`256–260 nm` HPLC-PDA); derivatized fluorescence `λex ~395 / λem ~484 nm` | Same chromophore | Lit. |

### 1.2 Commercial Vendor Catalog Sourcing (Test Article & Positive Control)

| Compound (CAS) | Vendor | Catalog No. | Purity Spec | Pack Sizes & Listed Pricing | Storage / Delivery |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Cabotegravir** (`1051375-10-0`) | **Cayman Chemical** *(Primary pick)* | **`27215`** | `≥ 98%` | `5 mg` (`$36`), `10 mg` (`$68`), `25 mg` (`$145`), `50 mg` (`$268`) | `-20 °C` powder (3 yr); global stock, `≤ 1 wk` |
| **Cabotegravir** (`1051375-10-0`) | **Selleckchem** | `S7766` | `≥ 98–99%` | `5 mg` (`$147`), `25 mg` (`$347`), `100 mg` (`$590`) | `-20 °C` powder / `-80 °C` DMSO; fast/overnight |
| **Cabotegravir** (`1051375-10-0`) | **MedChemExpress (MCE)** | `HY-15592` | `99.92%` | Solid packs + `10 mM` in `1 mL` DMSO (`~$38`) | `-20 °C` / blue ice; global warehouses |
| **Cabotegravir** (`1051375-10-0`) | **Sigma-Aldrich** *(partner)* / **TRC** | `AMBH2D6FBF49` / `TRC-C050100` | `98–99.92%` | Institutional / analytical quotes | Standard global distribution |
| **78c** (`1700637-55-3`, *Ref. Ctrl*) | **Selleckchem** *(Primary ctrl)* | **`S8960`** | `~99.98%` | `5 mg` (`$187`), `25 mg` (`$567`), `100 mg` (`$1,417`) | `-20 °C`; fast stock shipment |
| **78c** (`1700637-55-3`, *Ref. Ctrl*) | **MedChemExpress (MCE)** | `HY-123999` | `~99.64%` | Solid tiers + `10 mM` in `1 mL` DMSO (`~$99`) | `-20 °C`; global stock |
| **78c** (`1700637-55-3`, *Ref. Ctrl*) | **Cayman** / **Tocris** | `35532` / `6391` (`6391/5`) | `≥ 98%` | Tocris `5 mg` (`~$280` / `€299–332`) | Standard global stock |

**Procurement Recommendation:** Order **Cayman `27215` (`10 mg`, `$68`, free acid)** for test compound (highest cost-efficiency; confirm CoA HPLC purity `≥ 98%` and enantiomeric integrity) plus **MCE `HY-123999`** (or **Selleckchem `S8960`, `5 mg`, `$187`**) for **78c** (`CHEMBL3426034`, `C22H27N3O3S`, MW `413.54 g/mol`, CID `118736856`). Request **ambient/blue-ice courier** to ensure `≤ 5` business-day delivery. *Optional secondary reagent:* Apigenin (`CHEMBL28`, weak CD38 control, `IC50 ≈ 10 µM`, `PMID:23172919`) for assay dynamic-range verification.

---

## 2. Clinical PK, Unbound Exposure Math & Regimen Feasibility

### 2.1 FDA/EMA Human Pharmacokinetics & ADME Profile
- **Oral Absorption & Disposition (`Vocabria` 30 mg QD):** Rapid absorption, median `Tmax = 3 h`; high-fat meal increases `AUC` and `Cmax` by `~14%` (clinically insignificant). Mean `Vd/F = 12.3 L`, oral `CL/F ≈ 0.21 L/h`, terminal **`t1/2 ≈ 41 h`**. (`PMID:24144896`, `PMID:35695476`; FDA Vocabria Label; EMA EPAR).
- **IM Depot Disposition (`Cabenuva` / `Apretude`):** Absorption-rate-limited ("flip-flop") kinetics; median `Tmax ≈ 7 days`, `CL/F = 0.151 L/h`, apparent **`t1/2 = 5.6–11.5 weeks`**.
- **Protein Binding & Metabolism:** Human plasma protein binding **`> 99.8%`** (`fu ≤ 0.002`, predominantly albumin; ChEMBL preclinical/human record cites `Fu = 0.004`, cyno `0.003`, dog `0.007`, rat `< 0.001`). Cleared mainly via **`UGT1A1`** (minor **`UGT1A9`**); no clinically relevant `UGT1A1` polymorphism interaction.
- **Primary On-Target Benchmark:** HIV-1 integrase strand transfer `IC50 = 0.22–3.0 nM` (`CHEMBL2403238`); antiviral `PA-IC90 = 0.166 µg/mL` (`0.41 µM` total; `~0.82 nM` unbound at `fu = 0.002`); clinical target `4× PA-IC90 = 0.664 µg/mL` (`1.64 µM` total). ClinicalTrials.gov lists `142` cabotegravir interventional studies (sample: `NCT05660980`, `NCT00920296`, `NCT05112939`, `NCT06411223`, `NCT01593046`, `NCT05514509`).
- **Clinical Safety / DDI Watchlist:** Hepatotoxicity and severe hypersensitivity reactions (mandate liver chemistry monitoring and immediate permanent discontinuation if suspected), depressive disorders, and **GI chelation by polyvalent cations (`Al³⁺`, `Mg²⁺`, `Ca²⁺`, `Fe²⁺/³⁺`)** requiring dosing separation (`≥ 2 h` before or `4 h` after oral tablets).

### 2.2 Free-Concentration Math (`Cmax,u` & `Ctau,u` vs Hypothetical CD38 `IC50`)
Conversion: `C (µM) = [C (µg/mL) × 1000] / 405.36`. Unbound concentrations calculated conservatively at the FDA label upper bound **`fu = 0.002`** (`> 99.8%` PPB), with sensitivity bounds at `fu = 0.001` (`99.9%` PPB) and `fu = 0.004` (`CHEMBL2403238` assay).

| Clinical Regimen (FDA Label) | `AUC_tau` (`µg·h/mL`) | `Cmax,tot` (`µg/mL` / `µM`) | `Ctau,tot` (`µg/mL` / `µM`) | `Cmax,u` @ `fu=0.002` *(0.001–0.004)* | `Ctau,u` @ `fu=0.002` | `Cmax,u / IC50` (`10 nM`) | `Cmax,u / IC50` (`100 nM`) | `Cmax,u / IC50` (`1 µM`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Oral `30 mg` QD SS** *(Vocabria)* | `145` *(93.5–224)* | `8.0` / **`19.74 µM`** *(13.1–29.4)* | `4.6` / **`11.35 µM`** | **`39.5 nM`** *(19.7–78.9 nM)* | **`22.7 nM`** | **`3.95×`** | `0.39×` | `0.039×` |
| **IM `400 mg` Q1M SS** *(Cabenuva)* | `2,415` *(1,494–3,645)* | `4.2` / **`10.36 µM`** *(6.2–16.0)* | `2.8` / **`6.91 µM`** | **`20.7 nM`** *(10.4–41.4 nM)* | **`13.8 nM`** | **`2.07×`** | `0.21×` | `0.021×` |
| **IM `600 mg` Q2M SS** *(Apretude)* | `3,764` *(2,431–5,857)* | `4.0` / **`9.87 µM`** *(5.7–16.8)* | `1.6` / **`3.95 µM`** | **`19.7 nM`** *(9.9–39.5 nM)* | **`7.9 nM`** | **`1.97×`** | `0.20×` | `0.020×` |
| **IM `600 mg` Init.** *(no oral, Wk1)* | — | `1.89` / `4.66 µM` | `1.43` / `3.53 µM` | `9.3 nM` *(4.7–18.7 nM)* | `7.1 nM` | `0.93×` | `0.09×` | `0.009×` |

### 2.3 Chronic vs Pulse Regimen Feasibility & Mechanistic Critique
1. **Unbound Exposure Bottleneck:** Reaching `Cmax,u / IC50 ≥ 1.0` at approved oral `30 mg` QD requires **`IC50 ≤ 39.5 nM`** (or **`≤ 4 nM`** for `≥ 10×` sustained `~90%` ecto-enzyme occupancy; `≤ 22.7 nM` at `Ctau,u`). If wet-lab testing yields `IC50 > 1 µM`, systemic repurposing via **either** chronic or pulse dosing fails by **`> 25–1,000×`**.
2. **Chronic vs Pulse Verdict:** **Long-acting IM depot (`t1/2 = 5.6–11.5 wk`) is incompatible with pulse/hit-and-run CD38 cycling**, leaving **oral `30 mg` QD (`t1/2 ≈ 41 h`)** as the only tunable regimen — though still slow to wash out (`~8.5 days` for 5 half-lives). Conversely, if cabotegravir miraculously demonstrates **`IC50 ≤ 20–40 nM`**, oral QD would provide stable low-peak-to-trough coverage (`Cmax/Ctau = 1.74`), whereas CD38-targeting *in vivo* safety (chronic immune-cell `CD38` modulation, hepatotoxicity monitoring) would require careful evaluation. **Critical Caveat:** **Ectodomain localization (`UniProt 43–300`)** means free interstitial/plasma concentration directly reflects target exposure (`Kp,uu` is not intracellularly gated), but extreme albumin binding (`>99.8%`) means **media/BSA concentration shifts** must be controlled during cell-based validation.
3. **Medicinal Chemistry & Novelty Reality Check:**
   - **Pharmaco-mechanistic mismatch risk:** Cabotegravir's carbamoylpyridone-hydroxy core is optimized to **chelate two catalytic `Mg²⁺` ions** in the HIV-1 intasome. Human CD38 (`PDB: 3DZK`, `PMID:18940667`; `PDB: 8D0M`, `PMID:36087583`) is **not a metalloenzyme**; catalysis runs via **`Glu226`** covalent/oxocarbenium stabilization sandwiched between **`Trp125` and `Trp189`** (`PMID:33096610`). Docking affinity (`-10.636 kcal/mol`) may reflect `π–π`/H-bond complementarity *or* over-rewarded metal-binding polar motifs.
   - **Literature novelty:** `PMID:42300985` (`DOI:10.1111/imm.70154`, *Immunology* 2026) evaluated switching PWH to `CAB/RPV-LA` and observed reduced `CD38+HLA-DR+` T-cell activation and `CD28-CD57+` senescence — an **immunological biomarker readout of virologic control/CMV dynamics, NOT direct CD38 inhibition**. Direct target proof therefore rests 100% on the wet-lab experiment below.

---

## 3. Biochemical `IC50`/`Ki` Wet-Lab Validation Protocol & Test Pitch

### 3.1 Reference Controls & Structural Context
- **Primary Positive Control:** **78c** (`CHEMBL3426034`, `CAS 1700637-55-3`, `PMID:25828863`, `PMID:29719225`) — thiazoloquin(az)olin(on)e, **uncompetitive adduct-forming inhibitor** (`PDB: 8D0M`, `2.04 Å`, `PMID:36087583`). Verified potencies: **`IC50 = 7.3 nM`** (*P. pastoris* hCD38 NADase), **`Ki = 0.3 nM`** (WT glycosylated hCD38), mCD38 **`IC50 = 1.9 nM`**; mouse `30 mg/kg` PO `F = 87%`, liver `NAD+ +536%`.
- **Secondary Weak Control (Optional):** **Apigenin** (`CHEMBL28`, **`IC50 ≈ 10 µM`**, `PMID:23172919`); flavonoid class reference (`PMID:21641214`, kuromanin/luteolinidin `< 10 µM`).

### 3.2 Primary Fluorescent Hydrolase Assay (`ε-NAD+` → `ε-ADPR`) & Cyclase Counter-Assay (`NGD+` → `cGDPR`)
Adapted from `PMID:30112426` (*Bio-protocol* 2018) and R&D Systems `2404-AC` specifications:

| Parameter | Primary NADase (Hydrolase) Assay | Cyclase / Mode-of-Action Assay |
| :--- | :--- | :--- |
| **Recombinant Enzyme** | Human CD38 ectodomain (`Val43–Ile300`, C-His, `UniProt: P28907`); **BPS Bioscience `71277`** (HEK293, preferred native glycosylation) or **R&D Systems `2404-AC`** (NS0, `>2,500 pmol/min/µg`) | Same enzyme lot (`Val43–Ile300`) |
| **Enzyme Conc. `[E]`** | **`0.5–1 nM`** *(keeps `[E] ≪ IC50` for tight-binding check on 78c; pilot-titrate for linear initial velocity `< 10%` substrate depletion)* | **`0.5–2 nM`** *(R&D ref. uses `0.1 µg/100 µL` = `~22–32 nM` for QC)* |
| **Substrate & `[S] ≈ Km`** | **`ε-NAD+`** (`1,N⁶-etheno-NAD+`), lit. `Km ≈ 4–12 µM`; **verify lot `Km` via 8-pt Michaelis-Menten, run at `[S] = Km` (`~10 µM` nominal)** | **`NGD+`**, lit. `Km ≈ 3–8.5 µM`; run at **`[S] = Km` (`~10 µM` nominal)** *(confirm `100 µM` R&D high-`[S]` sensitivity for uncompetitive binders like 78c)* |
| **Assay Buffer / pH** | **`25 mM` MES or Tris-HCl, `pH 7.4`**, `150 mM NaCl` *(physiological extracellular pH)* + **run secondary arm at `50 mM MES, pH 6.5`** *(matches R&D `2404-AC` & acidic lysosome/TME)* | **`50 mM MES, pH 6.5`** (`+ 150 mM NaCl`) |
| **Anti-Aggregation & Carrier** | **`0.01%–0.05% (v/v) Triton X-100`** *(mandatory colloidal-aggregation screen; run parallel **detergent-free** arm if checking weak binders)*; **omit BSA in primary `IC50`** *(cabotegravir `>99.8%` albumin binding masks intrinsic `Ki`)*, then run **`+ 0.05% BSA` shift check** | **`0.01% Triton X-100`**, no BSA |
| **Final Volume / Format** | `100 µL/well`, black low-binding 96-well plate (or `20 µL` 384-well), **`1% (v/v)` final DMSO** constant | Same |
| **Readout (Kinetic Mode)** | **`λex = 300 nm / λem = 410 nm`**, continuous slope (`ΔRFU/min`) over `15–30 min` at `25 °C` (`30–60 s` intervals); **initial linear rate only** | **`λex = 300 nm / λem = 410 nm`**, kinetic `5–15 min` at `25 °C` |

### 3.3 Stock Prep, 10-Point Dose-Response & Controls
1. **Stocks (`10 mM` in anhydrous DMSO):**
   - Cabotegravir (`MW 405.36`): Dissolve **`5.0 mg` in `1,233.5 µL` DMSO** → `10 mM` (note: check clarity; low solubility above `~100 µM` aqueous!).
   - **78c** (`MW 413.54`): Dissolve **`5.0 mg` in `1,209.1 µL` DMSO** → `10 mM`.
2. **10-Point, 3-Fold Serial Dilution (`n = 3` technical triplicates, `N = 2` independent days):**
   - **Cabotegravir (`100 µM → 5.1 nM`):** `100, 33.33, 11.11, 3.70, 1.23, 0.412, 0.137, 0.0457, 0.0152, 0.0051 µM` *(100× intermediate plate in DMSO; add `1 µL` into `99 µL` reaction for exact `1%` DMSO)*. Check precipitation by nephelometry/OD620 at `100 µM` & `33 µM` (near `~99 µM` aqueous ceiling!).
   - **78c (`1,000 nM → 0.051 nM`):** `1000, 333.3, 111.1, 37.04, 12.35, 4.115, 1.372, 0.457, 0.152, 0.051 nM`.
3. **Pre-incubation:** `15 min` at `25 °C` with enzyme before substrate initiation (detects slow-binding/time-dependent effects; repeat `0 min` vs `30 min` if IC50 shifts `> 3×`).
4. **Curve Fit & `Ki` Calculation:** 4-parameter logistic fit (`Bottom`, `Top`, `IC50`, `HillSlope`). At `[S] = Km`, Cheng-Prusoff gives **`Ki = IC50 / 2`** for both competitive (`1 + [S]/Km`) and uncompetitive (`1 + Km/[S]`, as in 78c) modes; perform a `4×5` `[S]`-vs-`[I]` matrix (`0.5×` to `8× Km`) if active (`IC50 < 10 µM`) to assign inhibition mechanism and detect covalent/adduct trapping. Apply **Morrison tight-binding equation** if `IC50 < 10× [E]`.

### 3.4 Plate QC (`Z'-Factor`) & Orthogonal / Artifact Counter-Screens
- **Plate QC (`PMID:10838414`):** Include `8` positive-control wells (`1 µM` 78c = 100% inhibition) and `8` vehicle-control wells (`1%` DMSO = 0% inhibition). Compute `Z' = 1 - 3(σ_pos + σ_neg) / |μ_pos - μ_neg|`. **Acceptance:** **`Z' ≥ 0.60`** (pass `≥ 0.50`), `S/B ≥ 5`, `CV ≤ 10%`, **78c `IC50` within `3×` of `7.3 nM` (`2.4–22 nM`)**, Hill slope `0.8–1.3`.
- **Optical Interference / Inner-Filter Check (Mandatory):** Because cabotegravir absorbs strongly in UV (`λmax 257–258 nm`, tail potentially overlapping `λex = 300 nm`), add cabotegravir (`0–100 µM`) to **pre-formed `ε-ADPR` or `cGDPR` fluorophore** (no enzyme) and verify `< 10%` fluorescence quenching or autofluorescence at `300/410 nm`.
- **Orthogonal Direct LC-MS/MS NADase Assay (Gold Standard if Hit):** Incubate `0.5–1 nM` hCD38 + **native `NAD+` (`50 µM`)** ± inhibitor (`0–10 µM`), quench in `0.5%` formic acid/ACN, quantify **nicotinamide (`NAM`)** and **`ADPR`** formation by LC-MS/MS (immune to UV/fluorescence quenching & substrate-analog bias).
- **Metal-Chelation / Promiscuity Counter-Screens:** Run `± 1 mM MgCl2` and `± 0.1 mM EDTA` to rule out trace divalent-metal artifact (`GSK1265744` is a `Mg²⁺` chelator); counter-screen against a panel enzyme (e.g., `SARM1` or unrelated NADase / `CD157`) if `IC50 < 10 µM` to verify selectivity.

---

## 4. Wet-Lab Pitch & Quantitative Go / No-Go Decision Matrix

| Primary Result (`ε-NAD+` + LC-MS Confirmed) | Ratio vs Oral `30 mg` QD `Cmax,u` (`39.5 nM`) | Translational Decision | Next Action |
| :--- | :--- | :--- | :--- |
| **`IC50 ≤ 40 nM`** *(Hill `0.8–1.3`, `Z' ≥ 0.6`, no quench)* | **`≥ 1.0×`** *(≥ 10× if `≤ 4 nM`)* | **GO (High-Priority Repurpose)** | Determine `Ki` + mechanism (`[S]` matrix), co-crystallize w/ hCD38, test `NAD+` rescue in aged primary human macrophages/PBMCs **in physiological serum/albumin (`fu` check)**. |
| **`IC50 = 40 nM – 1 µM`** | `0.04× – 1.0×` | **CONDITIONAL (SAR Scaffold)** | Unsuitable as direct oral repurpose due to `>99.8%` PPB; initiate medicinal chemistry to **strip `Mg²⁺`-chelating polarity / reduce albumin binding** and boost CD38 potency (`< 10 nM`). |
| **`IC50 > 1 µM` or inactive @ `33–100 µM`** *(or quenched)* | `< 0.04×` | **NO-GO (Deprioritize)** | Archive as docking/MD false positive (`Glu226` catalytic site vs `Mg²⁺` pharmacophore mismatch); reallocate budget to **78c** analogs or validated non-chelating hits. |

**Estimated Pilot Budget & Timeline:** `~$104` compounds (`Cayman 27215` `10 mg` `$68` + amortized **78c**) + standard recombinant CD38 assay reagents (`BPS 71277` / `R&D 2404-AC`, `ε-NAD+`, `NGD+`); **turnaround: `1 week` procurement + `2 assay days` (titration + `IC50` confirmation)**.