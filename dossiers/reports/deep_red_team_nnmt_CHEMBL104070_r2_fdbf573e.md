<!-- task_key=deep_red_team:nnmt_CHEMBL104070:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `nnmt_CHEMBL104070` (`CHEMBL104070`) vs. Human NNMT (`CHEMBL2346486`)

**Verdict:** `DOWNGRADE_RISK` (downgraded from Round 1 `PROMISING_NOVEL`)  
**Target:** Nicotinamide *N*-methyltransferase (`NNMT_HUMAN`, `UniProt P40261`, 264 aa, `CHEMBL2346486`, cytoplasmic `SL-0086`)  
**Candidate:** `{[3-(trifluoromethyl)phenyl]methyl}phosphonic acid` (3-CF3BPA), `CHEMBL104070`, `CAS 146780-09-8`, InChIKey `TVXYXFHWFHNWTJ-UHFFFAOYSA-N`, SMILES `O=P(O)(O)Cc1cccc(C(F)(F)F)c1`, formula `C8H8F3O3P`, MW `240.12 g/mol`  
**Prior Scoring:** Consensus docking `-9.094 kcal/mol` (`15` heavy atoms; ligand efficiency `LE = 0.606 kcal/mol/HA`; implied `Kd = 216 nM` at `298.15 K`), `QED = 0.78`, `max_tanimoto = 0.25`, `md_verdict = null`.

---

## 1. Executive Summary & Refutation of Prior Review

Round 1 (`PROMISING_NOVEL`) contains **one factual error** and **four major unaddressed translational risks** that justify downgrading `CHEMBL104070` to `DOWNGRADE_RISK`:

1. **Structural-Alert Error:** The prior claim of *"no structural alerts"* is directly refuted by ChEMBL's `compound_structural_alert` endpoint, which flags **2 alerts** on `CHEMBL104070`: **Dundee `132`** (`phosphor`, SMARTS `P`, priority 4) and **MLSMR `1082`** (`Phosphoric acid`, SMARTS `[OH]-P(=O)(-O)-*`, priority 3).
2. **Severe Docking / Electrostatic Artifact Risk (`md_verdict = null`):** Direct inspection of human NNMT ternary crystal structure **PDB `3ROD`** (`2.72 Å`, Peng et al., *Biochemistry* 2011, `50:7800-7808`, `PMID:21823666`) reveals **zero cationic residues (`LYS`, `ARG`, `HIS`) within `6.0 Å`** of the nicotinamide (`NCA`) pocket, while carboxylate `ASP197-OD1` sits at **`2.98 Å`** from `NCA-N7`. Placing a `−1/−2` phosphonate into this acidic/neutral acceptor pocket (`LE = 0.606 kcal/mol/HA`) without MD validation strongly suggests a neutral-protonation / missing-desolvation scoring artifact.
3. **Zero Chemotype Precedent in NNMT:** Across **all `593` ChEMBL activity records** for `CHEMBL2346486` (`291` with `pChEMBL`), **`0` compounds contain phosphorus**. Known potent NNMT inhibitors are neutral carboxamides, positively charged quinoliniums (`5-amino-1MQ`), or peptidic/bisubstrate scaffolds (`0.15–1.6 nM`).
4. **Severe Intracellular PK & Bioavailability Barrier:** NNMT is strictly **cytoplasmic** (`SL-0086`), predominantly hepatic (`P40261`). Unmasked `3-CF3BPA` is `>99.999%` anionic at pH `7.4` (estimated passive `logD7.4` ≤ `-3.37` to `-3.84`), imposing severe oral and cellular permeability failure absent prodrug masking (e.g., ProTide / bis-POM / aryloxy phosphoramidate), plus class-level `OAT1` (`SLC22A6`) renal uptake liability.
5. **No Composition-of-Matter (CoM) Novelty:** Although no active blocking CoM patent was found (`US5300687A` is **expired**), `CHEMBL104070` is a **1990s public-domain compound** (`CHEMBL1128966`, 1996) sold commercially as an optoelectronic surface-modification reagent (MilliporeSigma `#795763`), leaving **no defensible CoM IP**.

---

## 2. Physicochemistry, TPSA Caveat & Ionization Speciation

ChEMBL properties report `alogp = 2.38` (neutral form), `HBA = 1`, `HBD = 2`, `rotatable bonds = 2`, `aromatic rings = 1`, `ro3_pass = Y`, `np_likeness_score = -0.84`, and `PSA = 57.53 Å²`. Note two critical medicinal-chemistry caveats:
- **TPSA Underestimation:** Standard RDKit-derived `57.53 Å²` sums only the three oxygen atoms (`17.07 + 2×20.23 Å²`) and **omits the phosphorus atom and formal anionic charges**, materially understating true polar/ionic surface area at physiological pH.
- **Ionization & Passive `logD7.4`:** Unsubstituted benzylphosphonic acid (`CHEMBL299737`, `CAS 6881-57-8`) has `pKa2 = 7.7` in ChEMBL (`CHEMBL1144877`, `PMID:12904075`) and `pKa1 ≈ 2.2` (literature). The electron-withdrawing *meta*-`CF3` substituent (`σm = +0.43`) lowers both `pKa1` and `pKa2` inductively across the methylene spacer. Sensitivity sweep via Henderson-Hasselbalch (using neutral `alogp = 2.38` as upper bound, ignoring ion-pair partitioning):

| Species Model (pH `7.4` unless noted) | `pKa1` / `pKa2` | Neutral `H2A` | Monoanion `HA−` | Dianion `A2−` | Est. Passive `logD_eff` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Unsubstituted BPA (`CHEMBL299737`, anchor) | `2.2 / 7.7` | `4.2×10⁻⁴%` | `66.6%` | `33.4%` | `-3.00` |
| `3-CF3BPA` low shift (est.) | `2.0 / 7.3` | `1.8×10⁻⁴%` | `44.3%` | `55.7%` | `-3.37` |
| `3-CF3BPA` mid shift (est.) | `1.9 / 7.1` | `1.1×10⁻⁴%` | `33.4%` | `66.6%` | `-3.60` |
| `3-CF3BPA` high shift (est.) | `1.8 / 6.9` | `6.0×10⁻⁵%` | `24.0%` | `76.0%` | `-3.84` |
| `3-CF3BPA` mid, duodenum (pH `6.5`) | `1.9 / 7.1` | `2.0×10⁻³%` | `79.9%` | `20.1%` | `-2.32` |
| `3-CF3BPA` mid, gastric (pH `1.5`) | `1.9 / 7.1` | `71.5%` | `28.5%` | `7.2×10⁻⁵%` | `+2.23` |

*(No experimental `pKa`, `LogD7.4`, solubility, or Caco-2 permeability values exist for `146780-09-8` in ChEMBL/EuropePMC; PubChem API returned HTTP `429`.)*

---

## 3. Structural Red-Team Audit (`PDB 3ROD` Active Site Electrostatics)

All 10 contacted residues lie in or adjacent to the **nicotinamide (`NCA`) substrate pocket**, *not* an oxyanion hole or phosphate-recognition site:

| Residue (Chain A) | Min Dist. to `NCA` (`Å`) | Min Dist. to `SAH` (`Å`) | Role in `PDB 3ROD` (`PMID:21823666`) | Electrostatic Compatibility w/ `PO3(2−)/PO3H−` |
| :--- | :---: | :---: | :--- | :--- |
| `ASP197_A` | **`2.98`** (`OD1–N7`) | `7.62` (`OD1–CG`) | Direct H-bond acceptor for `NCA` `-NH2` (`OD2–N7 = 4.93 Å`) | **Adverse:** Negative carboxylate repels phosphonate |
| `ASP167_A` | `4.11` (`CB–N7`) | `7.51` (`C–C5'`) | Carboxylate `OD2–N7 = 4.58 Å`, `OD1–N7 = 6.06 Å` | **Adverse:** Adds negative potential near `NCA` amide |
| `SER213_A` | `2.77` (`OG–O7`) | `8.57` (`OG–C5'`) | H-bond to `NCA` carbonyl `O7` | Conditional (neutral/anionic acceptor clash) |
| `SER201_A` | `3.43` (`OG–O7`) | `10.72` (`OG–SD`) | Polar wall around `NCA` carboxamide | Weak/neutral |
| `TYR20_A` | `2.90` (`OH–C6`) | `3.07` (`OH–OXT`) | SAM/NCA interface cap; aromatic/H-bond wall | Neutral |
| `TYR204_A` | `3.39` (`CE1–N1`) | `3.92` (`OH–C5'`) | π-stacking floor below nicotinamide ring | Prefers cationic/electron-poor heterocycles |
| `LEU164_A` | `3.46` (`O–C2`) | `3.30` (`O–C5'`) | Backbone carbonyl & hydrophobic wall | Steric/polar |
| `ALA168_A`, `ALA198_A`, `ALA247_A` | `4.79` / `3.44` / `5.50` | `4.26` / `9.71` / `11.20` | Hydrophobic pocket boundary | Neutral (could accept `-CF3`) |

**Key Structural Findings:**
- **Zero cationic side chains (`LYS`, `ARG`, `HIS`) exist within `6.0 Å` of `NCA`** in `PDB 3ROD` (nearest basic residue to `SAH` is `LYS8_A` at `4.88 Å` to `N6`).
- NNMT evolved to recognize neutral `NCA` (`IC50`-class mimetic `JBSNF-000088`, `1.8 µM`, `PMID:29483571`) or **cationic** pyridinium/quinolinium (`5-amino-1MQ`, `PMID:29155147`). Active ChEMBL NNMT leaders include macrocyclic peptide `CHEMBL4867273` (`IC50 = 0.15 nM`, `PMID:34267879`), alkynyl bisubstrates `CHEMBL4553052` (`Ki = 0.19 nM`, `PMID:31589440`) and `CHEMBL5408922` (`Ki = 1.2 nM`, `PMID:37523719`), propargyl bisubstrate `CHEMBL4445337` (`Ki = 1.6 nM`, `PMID:31724854`), and peptidomimetic `CHEMBL5194905` (`IC50 = 1.1 nM`, `PMID:35904556`).
- Scoring a fragment at **`-9.094 kcal/mol` (`LE = 0.606`)** with "6 polar contacts" and **`md_verdict = null`** strongly reflects docking the neutral `-P(=O)(OH)2` tautomer as a fake dual H-bond donor to `ASP197`/`ASP167`, ignoring aqueous phosphonate desolvation energy (`>>10 kcal/mol` for dianion).

---

## 4. Patent / FTO & Prior-Art Landscape

- **Direct Prior Art & Expired Patents:**
  - **`US5300687A`** (*"Trifluoromethylbenzylphosphonates useful in treating osteoporosis"*, App. `07/732,267`, filed `1991-07-18`, granted `1994-04-05`, Ortho Pharmaceutical Corp.) — **Status: Expired (lifetime)**. Related filing **`EP0524023A1`** (App. `EP92306602`, filed `1992-07-17`, published `1993-01-20`, priority `1991-07-18`). Associated derivatives in public databases include diethyl esters `CAS 146780-08-7` (`3-CF3`) and `CAS 99578-68-4` (`4-CF3`). *(Full-text PDF claims were not extracted to confirm whether the free `3-CF3` acid is an explicitly numbered working example; counsel review required.)*
  - **Literature Prior Art:** Explicitly disclosed as compound `2` (`(3-Trifluoromethyl-benzyl)-phosphonic acid`) in Schwender et al., *Bioorg Med Chem Lett* 1996, `6:311-314` (`CHEMBL1128966`, `DOI:10.1016/0960-894X(96)00018-2`). Sold commercially as MilliporeSigma **`#795763`** for metal-oxide surface modification / SAM chemistry. No dedicated perovskite/OLED patents naming `146780-09-8` were surfaced.
- **Active NNMT Inhibitor Patent Families (Distinct Scaffolds — Low Infringement Overlap, Check Method-of-Use):**
  - **`WO2022211627A1`** (Leiden University — NNMT bisubstrate/prodrug inhibitors)
  - **`WO2025129168A1`** (HHS/NIH, Univ. of Chicago, Schrödinger, Curia Global — triazolone-piperidine NNMT inhibitors)
  - **`WO2025149628A1`** (AstraZeneca AB — piperidine NNMT inhibitors for CKD/AKI/heart failure)
  - **Aging / Metabolic Method-of-Use Watch:** University of Texas / quinolinium-derivative patents covering `5-amino-1MQ` for obesity/sarcopenia/aging require claim-level clearance if any NNMT therapeutic claim is pursued (unmodified `3-CF3BPA` has no CoM patentability).
- **Clinical Trials:** `0` registered trials for `CHEMBL104070`; ClinicalTrials.gov returned only `2` unrelated text hits (`NCT04052464`, `NCT01144169`). No published human Phase 1 clinical trial exists for *any* small-molecule NNMT inhibitor as of 2026.

---

## 5. ChEMBL Close-Analog Selectivity, Alerts & Assay-Interference Risks

Querying ChEMBL returned **`2` molecules at `≥0.70` Tanimoto** (`CHEMBL104070` + `1` analog) and **`30` molecules at `≥0.50` Tanimoto**. Selectivity-relevant hits:

| ChEMBL ID | Tanimoto | Scaffold Difference | Human/Pathogen Target (`ChEMBL ID`) | Potency | Citation / Assay Note |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **`CHEMBL104070`** | `100%` | Parent (`3-CF3BPA`) | Prostatic acid phosphatase (`CHEMBL2633`, *Hs*) | `IC50 = 88 µM` (`pCh 4.06`) | `CHEMBL1128966` (1996); follow-up `PMID:8931939` |
| **`CHEMBL422133`** | **`78.1%`** | Adds `CF2PO3H2` at *meta* | **Phosphoglycerate kinase (`CHEMBL2096677`, *Hs*)** | **`IC50 = 1.8 µM`** (`pCh 5.75`) | `CHEMBL1131405`, `PMID:9871609` (`pKa3 5.04, pKa4 5.84`) |
| `CHEMBL196631` | `63.9%` | Hydroxy-bisphosphonate | V-PPase 1 (`CHEMBL4386`, *T. brucei*); *P. vivax* FPPS | `17.3 µM`; `631–680 nM` | `CHEMBL1141094`, `PMID:16162013` (`KB ED50 = 109 µM`) |
| `CHEMBL107540` | `56.1%` | α-Benzyl analog | Prostatic acid phosphatase (`CHEMBL2633`, *Hs*) | `IC50 = 100 µM` | `CHEMBL1128966` |
| **`CHEMBL13024`** | `54.5%` | `3-CF3-benzylamine` (no P) | **PNMT (`CHEMBL4617`, *Hs* SAM N-MeTase)** | **`pI50 = 5.64` (~`2.3 µM`)** | `CHEMBL1122262`, `PMID:6876077` |
| `CHEMBL150369` | `51.5%` | Bis-`CF2PO3H2` | PGK (`CHEMBL2096677`, *Hs*) | `IC50 = 960 nM` (`pCh 6.02`) | `CHEMBL1131405` |
| **`CHEMBL2440435`** | `51.3%` | `3-CF3-anilino` bis-P | **CA12 (`CHEMBL3242`, *Hs*)**; CA1; MMP-2; Hydroxyapatite | **`92 nM`**; `5.83 µM`; `20.8 µM`; **`50.3%`** ads. (`100 µM`) | `PMID:24650641`; `PMID:24071448` (`HepG2 83%` viab.) |
| `CHEMBL107374` | `51.3%` | α-Phenyl analog | Prostatic acid phosphatase (`CHEMBL2633`, *Hs*) | `IC50 = 67 µM` | `CHEMBL1128966` (`o-CF3` `CHEMBL106132 = 9 µM`) |
| `CHEMBL347337` | `50.0%` | *para* `CF2PO3H2` | PGK (`CHEMBL2096677`, *Hs*) | `IC50 = 1.98 µM` (`pCh 5.70`) | `CHEMBL1131405` |

*Medicinal-chemistry nuance:* Bisphosphonate / `CF2PO3H2` neighbors (`CHEMBL422133`, `CHEMBL2440435`) gain strong potency via di-anionic/metal-chelating motifs (`PGK` glycolysis, `CA12` zinc, hydroxyapatite `Ca2+`). Monophosphonate `CHEMBL104070` will bind those less avidly, but **PGK**, **PAP**, and **PNMT** (structurally homologous small-molecule SAM-dependent N-methyltransferase recognizing `3-CF3-benzyl`) require direct counter-screening.

**Assay-Interference / Reactivity Assessment:**
- **PAINS / Fluorescence:** Low intrinsic chromophore/Michael-acceptor/PAINS risk (simple benzene + `-CF3` + `-CH2PO3H2`; no RDKit local install available for automated PAINS/Brenk scan, verified manually + via ChEMBL alert API).
- **Buffer / Metal / Counterion Interference (High):** Phosphonates coordinate `Mg2+`, `Ca2+`, and divalent cations, potentially generating false positives in metal-dependent enzyme/coupled assays; high acidic load can shift unbuffered screening pH (`pKa1 ≈ 1.9`). **Mandatory orthogonal direct LC-MS/MS detection of `1-MNA` (`m/z 137`) + SAH.**

---

## 6. Clinical PK Benchmarks, Unbound `Cmax,u` Math & Safety Liabilities

No PK, `LD50`, `AMES`, `hERG`, `DILI`, or `QT` data exist for `CHEMBL104070` (`0` PubMed hits). Class-level FDA benchmarks define translational exposure limits:

| Clinical Benchmark (FDA Label) | Dose / Route | Fasted `F%` | Total `Cmax` | Molar `Cmax` | Key Class Liability |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `FOSAMAX` (alendronate, unmasked bis-P) | `5–70 mg` PO | **`0.64%`** (F), `0.59%` (M) | sub-nM–low nM* | — | Ultra-low `F%`; bone sequestration (`t1/2` years) |
| `HEPSERA` (adefovir dipivoxil, bis-POM) | `10 mg` PO | **`59%`** | `18.4 ± 6.26 ng/mL` | `0.067 µM` | **`OAT1` (`SLC22A6`) proximal tubulopathy** |
| `VIREAD` (tenofovir DF, bis-POC) | `300 mg` PO | **`25%`** | `0.30 ± 0.09 µg/mL` | `1.04 µM` | **`OAT1` Fanconi / nephrotoxicity** |
| `MONUROL` (fosfomycin tromethamine) | `3 g` PO | **`37%`** | `26.1 ± 9.1 µg/mL` | `189 µM` | Gram-scale dose required; renal excretion |
| `JBSNF-000088` (NNMT benchmark, mouse) | `50 mg/kg` PO | **`40%`** | `t1/2 = 0.4 h` PO | `IC50 = 1.8 µM` | Short `t1/2`; slow-turnover substrate (`PMID:29483571`) |

*\*Alendronate absorbed amount from `70 mg` weekly PO ≈ `0.45 mg` (`1.8 µmol`).*

**Illustrative `Cmax,u` vs. Target/Off-Target Margin Math (`MW = 240.12 g/mol`, assuming Hill `n = 1`, `IC90 = 9×IC50`):**
- **Docking-implied potency (`IC50 ≈ 0.21 µM`):** Needs `Cmax,u = 50 ng/mL` (`50%`) to `454 ng/mL` (`1.89 µM`, `90%`); `PAP` margin (`88 µM / IC90`) = **`46.6×`**. *(Optimistic; unlikely to hold for 15-HA anion in `ASP197` pocket.)*
- **`JBSNF-000088`-like potency (`IC50 = 1.8 µM`):** Needs `Cmax,u = 432 ng/mL` (`50%`) to `3.89 µg/mL` (`16.2 µM`, `90%`); `PAP` margin = **`5.4×`**.
- **Realistic fragment potency (`IC50 = 10–50 µM`):** Needs `Cmax,u = 2.4–12.0 µg/mL` (`50%`) to `21.6–108 µg/mL` (`90–450 µM`, `90%`); **`PAP` margin collapses to `0.98×` to `0.20×`!**
- **Unmasked PO reality:** If unmasked `3-CF3BPA` yields `Cmax,u ≈ 0.1–1.0 µM` (`24–240 ng/mL`), `Cmax,u / IC50` at `10 µM` is **`0.01–0.10`** — **10–100× below target engagement**.

**Safety / Toxicity Class Profile:**
- **hERG / QT:** Low intrinsic risk (anionic at pH `7.4` disfavors hydrophobic pore/basic-amine pharmacophore); **must re-test if converted to a neutral/lipophilic prodrug**.
- **AMES / Genotoxicity:** No classic DNA-alkylating/nitro/aniline alert (`-CF3` aryl ring is metabolically robust); standard Ames (`±S9`) + micronucleus still required.
- **CYP / DILI:** Free phosphonic acid is largely CYP-resistant and cleared renally (low DDI/bioactivation risk), *but* bis-POM promoieties release **formaldehyde + pivalic acid** (carnitine depletion). Monitor `NNMT` on-target safety: chronic inhibition perturbs the SAM/SAH methylation sink (`PMID:42286598`, `PMID:38919254`; hepatic/oncogenic context-dependence), favoring **intermittent/pulse exposure evaluation** over lifelong blockade.
- **Renal / Bone:** Screen **`OAT1`/`OAT3` uptake + proximal tubule cytotoxicity** (class risk from adefovir/tenofovir) and **hydroxyapatite adsorption** (lower than bisphosphonates, non-zero).

---

## 7. Consolidated FTO & Liability Matrix

| Dimension | Rating | Key Verified Evidence / Risk |
| :--- | :---: | :--- |
| **FTO (Practice Freedom)** | Low–Mod | `US5300687A` / `EP0524023A1` expired; active NNMT patents (`WO2022211627A1`, `WO2025129168A1`, `WO2025149628A1`) cover distinct scaffolds; aging/metabolic MoU claims need counsel clearance |
| **Patentability (CoM IP)** | **Critical** | Public-domain compound (`CAS 146780-09-8`, `CHEMBL1128966` 1996, Sigma `#795763`); no CoM novelty |
| **Docking / Biophysics** | **High Risk** | `ASP197`/`ASP167` negative pocket, `0` cations `<6 Å` (`PDB 3ROD`), `0/593` P-NNMT actives, `MD = null` |
| **Structural Alerts** | **Mod–High** | Refutes Round 1: Dundee `132` (`phosphor`), MLSMR `1082` (`Phosphoric acid`) |
| **Selectivity (`≥0.70` Tani.)** | **Moderate** | `CHEMBL422133` (`78.1%`) hits human `PGK` (`1.8 µM`); `CHEMBL104070` hits `PAP` (`88 µM`); `PNMT` neighbor (`2.3 µM`) |
| **Oral PK / Cell Delivery** | **Critical** | `logD7.4 ≤ -3.37` (est.); cytoplasmic NNMT requires prodrug masking; class `F% = 0.64%` (unmasked bis-P) |
| **Renal / Bone Liability** | **Moderate** | `OAT1` proximal tubule accumulation class risk; `CA12`/`HA` bis-P neighbor (`50.3%` HA ads.) |
| **AMES / hERG / DILI / QT** | **Low (free acid)** | No data published; low hERG/CYP risk for anion, **re-emerges in lipophilic prodrug forms** |
| **On-Target Aging Safety** | **Moderate** | Chronic methylation-sink/SAM perturbation (`PMID:42286598`); `0` Phase 1 NNMT trials |

---

## 8. Decision Gates & Required Next Experiments

1. **Computational Gate (Pre-Purchase):** Re-dock `CHEMBL104070` explicitly as **dianion (`-2`) and monoanion (`-1`)** at pH `7.4` with Poisson-Boltzmann/FEP desolvation and run `≥100 ns` explicit-solvent **MD** in `PDB 3ROD` (checking `ASP197` salt-bridge repulsion and pocket egress).
2. **Primary Biochemical Gate:** Measure hNNMT `IC50`/`Ki` via **orthogonal LC-MS/MS (`1-MNA`/SAH)** in well-buffered (`pH 7.4`) assay; terminate if `IC50 > 10 µM` (`LE` fails to validate) or if potency disappears vs. `JBSNF-000088` control.
3. **Mandatory Counter-Screen Panel:** Human **PAP (`CHEMBL2633`)**, **PGK (`CHEMBL2096677`)**, **PNMT (`CHEMBL4617`)**, **CA12 (`CHEMBL3242`)**, and **MMP-2 (`CHEMBL333`)**, plus `OAT1`/`OAT3` substrate/inhibition assays and hydroxyapatite binding.
4. **Medicinal-Chemistry Pivot:** Do **not** progress free `3-CF3BPA` *in vivo*. Only if confirmed active (`<5 µM`), replace `-PO3H2` with neutral/cationic carboxamide or heterocyclic bioisosteres complementary to `ASP197` (regaining passive permeability and CoM IP) — or explore targeted liver/muscle prodrugs (e.g., aryloxy phosphoramidate) only with full AMES/hERG/DILI/nephrotoxicity re-profiling and pulse-dosing PK.