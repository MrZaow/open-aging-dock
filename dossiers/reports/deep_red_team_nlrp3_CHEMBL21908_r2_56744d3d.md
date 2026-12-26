<!-- task_key=deep_red_team:nlrp3_CHEMBL21908:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL21908` vs. NLRP3 (`CHEMBL1741208`)

**Task:** `deep_red_team:nlrp3_CHEMBL21908:r2` | **Prior Round:** `PROMISING_NOVEL` (`tier_c_promising_followup`) | **Red-Team Verdict:** **`DOWNGRADE_RISK`**

## 1. Executive Summary & Core Reversal

`CHEMBL21908` (**1-methyl-6-[3-(4-methyltetrahydro-2H-pyran-4-yl)phenoxymethyl]-1H-quinolin-2-one**, compound `23b` in `PMID:8289184`, `InChIKey: BXQNKIDKQSPDNB-UHFFFAOYSA-N`, `C23H25NO3`, MW `363.46`) is **not** a validated or benign NLRP3 probe. Re-audit of primary medicinal-chemistry, structural, DMPK, toxicology, and patent sources overturns the Round 1 `PROMISING_NOVEL` assessment on four converging grounds:

1. **Whole-blood potency error (`440 nM` 5-LOX is NOT buffer `IC50`):** The sole ChEMBL bioactivity (`CHEMBL618007`, `PMID:8289184`) was measured in **human whole blood (HWB)**, not purified enzyme. Across the Zeneca series, plasma-protein shifting lowers apparent HWB potency by `7×` (`ZD-2138`: `20 nM` HWB vs `3 nM` murine macrophages, `PMID:1334748`) to `140×` (parent `4f`: `70 nM` HWB vs `0.5 nM` macrophages, `PMID:1321908`). `CHEMBL21908`'s intrinsic unbound 5-LOX `IC50,u` is therefore likely **~3–65 nM**—a major on-target liability, not a weak side activity.
2. **Phenotypic confounding hazard (`5-LOX → NLRP3`):** 5-LOX directly promotes NLRP3-dependent pyroptosis (`PMID:41067520`, 2026). Cellular IL-1β / pyroptosis screens will produce **false-positive indirect NLRP3 suppression** unless orthogonal cell-free binding and `Alox5-/-` counter-screens are passed.
3. **Electrostatic mismatch at the canonical MCC950 pocket (`UniProt: Q96P20`):** The docked residues (`ALA227, ALA228, PRO352, ILE411, PHE575, ARG578, GLN624, LEU628, GLU629, MET661`; sequence verified in `Q96P20`, Walker A `224–232` `FQGAAGIGKT`) define the **CRID3/MCC950 allosteric NACHT pocket** (`PDB: 7PZC`, 3.9 Å cryo-EM; `PDB: 7ALV`, 2.835 Å X-ray). `CHEMBL21908` is neutral (`HBD = 0`, `PSA = 40.46 Å²`, `ALogP = 4.19`) and lacks the anionic sulfonylurea/polar H-bond anchors required for `ARG578`, `ALA227/ALA228`, and `GLU629` engagement.
4. **Solubility/PK deficit & complete GLP safety void:** Zero experimental NLRP3, PK, `Cmax`, `fu`, Ames, hERG, QTc, DILI, or carcinogenicity records exist for `CHEMBL21908`. Nearest clinical analog `ZD-2138` (`CHEMBL20403`, `CAS 140841-32-3`) has **poor aqueous solubility (`3.2–3.8 µM`)**, mild rat hepatic microsomal enzyme induction (`PMID:11509739`), and **discontinued clinical development** after failing allergen-induced asthma efficacy (`PMID:8091317`). Composition-of-matter patents (`US5208259`, `US5407945`, `EP0385662`, `EP0409413A2`) are **1990s Zeneca filings, now expired**, so FTO is not the primary block.

---

## 2. FTO & Liability Summary Matrix

| Dimension | Finding / Evidence | Risk Level | Key Verified Identifiers |
| :--- | :--- | :--- | :--- |
| **Composition-of-Matter (CoM) IP** | `CHEMBL21908` is prior art disclosed as `23b` (1994). Core Zeneca/ICI pyran & diaryl-ether 5-LOX patents filed ~1989–1991 expired ~2009–2011 (public domain). | **Low (Expired)** | `US5208259` (1993-05-04), `US5407945` (1995-04-18), `EP0385662A2` (1990), `EP0409413A2` (1991-01-23), `PMID:8289184` |
| **Method-of-Use / NLRP3 FTO** | 0 EuropePMC hits for `ZD2138`/`CHEMBL21908` + `NLRP3` and 0 ClinicalTrials.gov records. No exact NLRP3 claim identified, **but** commercial Markush search (STN/Derwent) across 2020–2026 quinolin-2-one/THP NLRP3 WO filings is still required before filing. | **Moderate (Unsearched Markush)** | `CHEMBL1741208`, `Q96P20`, ClinicalTrials.gov `n = 0` |
| **Primary-Target Engagement (NLRP3)** | Docking/MD only (`-9.509 kcal/mol`, theoretical `Kd ≈ 107 nM` at 298 K; RMSD `1.892 Å`, `−45.7 kcal/mol`). **0 ChEMBL assays** on NLRP3; lacks MCC950 anionic anchor (`HBD = 0`, `ALogP = 4.19`). | **Critical (Unvalidated)** | `PDB: 7PZC`, `PDB: 7ALV`, `CHEMBL3183703` (`IC50 5–8.1 nM`) |
| **Off-Target Selectivity (5-LOX)** | Potent HWB 5-LOX inhibition (`440 nM`, `pChEMBL = 6.36`, `LipE = 2.17`); `7/7` close analogs (`≥70%` Tanimoto) are 5-LOX inhibitors. Zero kinase/GPCR/PDE/CYP/ion-channel panel data. | **Critical (Confounding)** | `CHEMBL215` (`P09917`), `CHEMBL618007`, `PMID:41067520` |
| **Ocular / Cataract Liability** | Structurally related 5-LOX inhibitor `CJ-12,918` induced rat cataracts via `>40%` lens cholesterol biosynthesis (LCB) inhibition. `ZD-2138` was negative in vivo but **positive in ex vivo lens explants** due to high lens drug accumulation. | **Moderate-High (Unscreened)** | `PMID:31231834` (2019), `PMID:11083107` (2000) |
| **Hepatic / CYP Induction / DILI** | `ZD-2138` (200 mg/kg/d × 14 d, rat) elevated microsomal `CRed` and `p-NOD` (no liver-weight gain). **Class DILI**: zileuton causes **3.2% ALT ≥3× ULN** (up to 4.4%, FDA label); MCC950 failed Phase II RA for hepatotoxicity. | **High (Chronic Dosing)** | `PMID:11509739` (2001), `CHEMBL93`, `PMID:41983452` |
| **AMES / Genotox / hERG / QTc** | **Complete public data void** for `CHEMBL21908` and `ZD-2138`. Lipophilic neutral `ALogP = 4.19` with basic/planar aromatic quinolone warrants explicit hERG patch-clamp & ICH S2(R1) testing. | **High (Unknown)** | Zero records (ChEMBL / EuropePMC / FDA) |
| **Structural Alerts & Metabolism** | `0` ChEMBL structural alerts (control check: curcumin `CHEMBL140` = `5` alerts); `0` PAINS. Med-chem soft spots: benzyl aryl ether O-dealkylation, `N`-demethylation, 2-quinolone 3,4-alkene oxidation, THP α-oxidation. | **Moderate** | `CHEMBL21908`, `C23H25NO3` |

---

## 3. Patent / FTO & Prior-Art Audit

`CHEMBL21908` belongs strictly to the legacy **Imperial Chemical Industries (ICI) / Zeneca PLC** (now AstraZeneca) **4-substituted-tetrahydropyran / 1-methyl-2-quinolone** non-redox 5-LOX chemotype (`PMID:1321908`, 1992; `PMID:8395247`, 1993; `PMID:8289184`, 1994).

- **Foundational patent family (all expired):**
  - `EP0385662` / `EP0385662A2` (published 1990, ~1989 priority) — heterocyclic 5-LOX inhibitors.
  - `EP0409413A2` (published Jan 23, 1991) — 4-(aryloxyphenyl)-methoxytetrahydropyrans and analogs as 5-LOX inhibitors (covering `ZD-2138`, `CAS 140841-32-3`).
  - `US5208259` (issued May 4, 1993, ICI PLC) — diaryl ether heterocycles (5-LOX inhibitors).
  - `US5407945` (issued Apr 18, 1995, Zeneca Ltd.) — pyran derivatives and use as 5-LOX inhibitors.
  - Under the standard 20-year statutory term from ~1989–1991 priority/filing dates, CoM exclusivity lapsed around **2009–2011**, placing `CHEMBL21908` in the **public domain** for CoM (consistent with `0` active NLRP3 patents returned by targeted web search).
- **Commercial/repurposing implication:** Because the molecule itself is **prior art with `max_tanimoto` = 0.2027 only against NLRP3 training actives** (not novel chemical matter overall), any IP protection would rely strictly on **narrow method-of-use** or **novel analog** claims—and requires a formal WIPO/EPO/USPTO Markush FTO clearance against modern 2020–2026 quinolin-2-one / tetrahydropyran NLRP3 filings.

---

## 4. ChEMBL Close-Analog SAR (`≥70%` Tanimoto), Benchmarks & Alert Audit

Querying ChEMBL returned **`8` molecules at `≥70%` Tanimoto** (including self) and **`29` at `≥50%`**, yielding **exclusively 5-LOX pharmacology** except four records on `ZD-2138` (`CHEMBL20403`, 63.1% similarity).

| ChEMBL ID | Tanimoto | C4-THP / Phenyl Sub. | MW / `ALogP` / `PSA` | 5-LOX HWB `IC50` (nM) | `pChEMBL` / `LipE`* | Extra Verified Data / Ref |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL21908`** (`23b`) | **100%** | `4-Me`, `H` | `363.46` / **`4.19`** / `40.46` | **`440`** | `6.36` / **`2.17`** | Target; `LE = 0.32`; `Fsp3 = 0.35`; `PMID:8289184` |
| `CHEMBL316091` | `79.3%` | `4-OMe`, `H` | `379.46` / `3.77` / `49.69` | `30` | `7.52` / `3.75` | Rat PO `ED50 = 1.5 mg/kg` (blood), `3.0` (exudate); `PMID:1321908` |
| `CHEMBL21383` | `79.3%` | `4-Et`, `H` | `377.48` / `4.58` / `40.46` | `150` | `6.82` / `2.24` | `PMID:8289184` |
| `CHEMBL20448` | `78.0%` | `4-CH2OH`, `H` | `379.46` / `3.16` / `60.69` | `2,300` | `5.64` / `2.48` | `PMID:8289184` |
| `CHEMBL277212` | `78.0%` | `4-CHO`, `H` | `377.44` / `3.36` / `57.53` | `9,900` | `5.00` / `1.64` | Reactive aldehyde analog; `PMID:8289184` |
| `CHEMBL21401` | `76.7%` | `4-COMe`, `H` | `391.47` / `3.75` / `57.53` | `100` | `7.00` / `3.25` | `PMID:8289184` |
| `CHEMBL21764` | `76.7%` | `4-CH2OMe`, `H` | `393.48` / `3.81` / `49.69` | `170` | `6.77` / `2.96` | `PMID:8289184` |
| `CHEMBL20749` | `71.9%` | `4-COOEt`, `H` | `421.49` / `3.73` / `66.76` | `70` | `7.16` / `3.43` | Ester prodrug/soft-spot; `PMID:8289184` |
| `CHEMBL21841` (`31b`) | `<70%`† | `4-OH`, `3-F` | `383.42` / `3.25` / `60.69` | `1,100` | `5.96` / `2.71` | Prior-round matched pair; `PMID:8289184` |
| **`CHEMBL20403` (`ZD-2138`)** | `63.1%` | `4-OMe`, `3-F` | `397.45` / `3.91` (`LogD7.4 3.52`) / `49.69` | **`20–27`** (5-HETE `83`) | `7.70` / `3.79` (`4.18` vs `LogD`) | mMφ `3 nM`; HPMN `10 nM`; rh5-LOX `330 nM`; COX-1/2 `>100 µM`; TXB2 `>500 µM`; Sol **`3.2–3.8 µM`**; `T1/2 12 h`; `PMID:1334748`, `8709092`, `15566290` |
| `CHEMBL459236` (`ZM-230487`) | `>50%` | `N`-Et, `4-OMe`, `3-F` | `411.47` / `4.39` (`LogD7.4 3.89`) / `49.69` | `60–90` | `7.05–7.22` | Sol **`1.7 µM`** (`0.70 µg/mL`); `CHEMBL3301361` |
| `CHEMBL3183703` (**MCC950**) | Ref | Sulfonylurea | `404.49` / `2.99` / `108.64` | NLRP3 `5–8.1 nM` | `8.10` / **`5.11`** | `HBD = 3`, `LE = 0.40`; Phase II RA halted (DILI) |

*\*`LipE = pIC50 − ALogP`. †`CHEMBL21841` carries both `3-F` and `4-OH` substitutions.*

- **Red-team audit of ChEMBL `CysLT1` flag (`CHEMBL5346900`):** ChEMBL lists `ZD-2138` vs guinea-pig `CysLT1` (`CHEMBL5645`) `IC50 = 300 nM` (`pChEMBL = 6.52`) from a 2023 review (`PMID:36731273`), labeled `single protein format`. Cross-checking primary pharmacology (`PMID:7522174`, 1994) reveals `0.3 ± 0.06 µM` was **functional inhibition of antigen-induced LTD4 release** in guinea-pig lung (upstream 5-LOX blockade), **not** direct `CysLT1` receptor antagonism—a classic secondary-review curation artifact.
- **Stimulus-dependent non-redox 5-LOX pharmacodynamics:** Non-redox quinolone-THP inhibitors (`ZM-230487`) lose **`10–100×` potency** in PMNL under kinase-phosphorylation/cell-stress activation (`ERK1/2`/`MAPKAPK-2` at `S271/S663`) relative to Ca²⁺ ionophore (`PMID:12670876`, 2003). This matches the translational dissociation where `ZD-2138` (350 mg PO) suppressed ex vivo LTB4 by `82%` yet **failed** allergen-induced asthma protection (`PMID:8091317`, 1994), despite blocking aspirin-induced bronchospasm (`72%` LTB4 / `74%` uLTE4 inhibition; `FEV1` fall `4.9%` vs `20.3%`, `PMID:8091318`, 1994).
- **Docking & assay-interference caution:** Neutral `CHEMBL21908` (`ALogP = 4.19`, `PSA = 40.46 Å²`, `HBD = 0`) contrasts starkly with MCC950 (`ALogP = 2.99`, `PSA = 108.64 Å²`, `HBD = 3`). Consensus docking (`-9.509 kcal/mol`) systematically favors buried lipophilic surface area over directional salt-bridge/H-bond complementarity to `ARG578`/`ALA227–228`/`GLU629`. Furthermore, aqueous solubility predicted `≤1–2 µM` introduces **colloidal aggregation / precipitation risk** in biochemical assays above `1–3 µM` unless `0.01%` Tween-20/Triton X-100 + DLS controls are run.

---

## 5. Translational PK, Free-Concentration (`Cmax,u`) Math & Safety Margin

**Data gap:** `CHEMBL21908` has **no** published human or animal `Cmax`, `AUC`, `F%`, `Vss`, `CL`, `T1/2`, or `fu`. To bound exposure realistically, we anchor to **`ZD-2138` (`CHEMBL20403`)**:
- Phase I human oral dosing at `200 mg` PO gave **`T1/2 = 12.0 h`** with **`>95%` ex vivo HWB LTB4 inhibition at 18 h** (`PMID:8709092`); Phase II studies dosed `350 mg` PO (`PMID:8091317`, `8091318`).
- Under a standard Hill = 1 assumption, `>95%` HWB inhibition at `18 h` (`1.5 × T1/2`) requires **`Ctrough,tot ≥ 19 × 20 nM = 380 nM`**, implying **`Cmax,tot ≥ 2^1.5 × 380 nM = 1.07 µM`** (`~427 ng/mL`)—and realistically **`1.0–5.0 µM` total plasma** across `200–350 mg` PO.
- **Solubility warning:** `CHEMBL21908` (`ALogP = 4.19`) is `+0.28` more lipophilic than `ZD-2138` (`ALogP = 3.91`, pH 7.4 solubility `3.2–3.8 µM` = `1.27–1.51 µg/mL`) and close to `ZM-230487` (`ALogP = 4.39`, `1.7 µM` = `0.70 µg/mL`). Expected `CHEMBL21908` solubility is **`~1–2 µM` (`0.36–0.73 µg/mL`)**, risking **dissolution-limited absorption** at ≥200 mg doses without formulation engineering.

### Modeled Unbound Exposure Matrix (`Cmax,u = Cmax,tot × fu`; `MW = 363.46`)

| Modeled `Cmax,tot` | `ng/mL` | `fu` | **`Cmax,u` (nM)** | `Cmax,tot / HWB 5-LOX (440 nM)` | `Cmax,u / est. 5-LOX,u (20 nM)` | `Cmax,u / hyp. NLRP3 (100 nM)` | `Cmax,u / hyp. NLRP3 (1 µM)` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.5 µM` | `182` | `0.010` | **`5.0`** | `1.14×` | `0.25×` | `0.05×` | `0.005×` |
| `1.0 µM` | `363` | `0.010` | **`10.0`** | `2.27×` | `0.50×` | `0.10×` | `0.010×` |
| `1.0 µM` | `363` | `0.020` | **`20.0`** | `2.27×` | **`1.00×`** | `0.20×` | `0.020×` |
| `2.5 µM` | `909` | `0.010` | **`25.0`** | `5.68×` | **`1.25×`** | `0.25×` | `0.025×` |
| `2.5 µM` | `909` | `0.020` | **`50.0`** | `5.68×` | **`2.50×`** | `0.50×` | `0.050×` |
| `5.0 µM` | `1,817` | `0.010` | **`50.0`** | `11.36×` | **`2.50×`** | `0.50×` | `0.050×` |
| `5.0 µM` | `1,817` | `0.020` | **`100.0`** | `11.36×` | **`5.00×`** | **`1.00×`** | `0.100×` |
| `5.0 µM` | `1,817` | `0.050` | **`250.0`** | `11.36×` | `12.50×` | `2.50×` | `0.250×` |

**Interpretation:** Assuming realistic plasma binding for a neutral `ALogP = 4.19` scaffold (`fu = 0.01–0.02`), reaching even `1×` free coverage for a hypothetical `100 nM` NLRP3 inhibitor demands **`Cmax,tot = 5–10 µM`**—likely **above aqueous solubility** and simultaneously delivering **`11–23×` HWB 5-LOX `IC50`** (`>90%` leukotriene blockade!). For a more realistic `1 µM` docking hit, free coverage collapses to **`≤0.10×`**.

**Chronic vs. pulse feasibility for aging/inflammaging:** **Unfavorable for chronic dosing** prior to de-risking because (a) dual 5-LOX/NLRP3 suppression increases host-defense/infection risk in frail adults, (b) `ZD-2138` showed rodent hepatic microsomal induction (`CRed`, `p-NOD`; `PMID:11509739`), creating CYP/DDI liability under polypharmacy, and (c) both target classes carry clinical hepatotoxicity precedents (zileuton `3.2% ALT ≥3× ULN`, MCC950 Phase II DILI). No **pulse-dosing** rationale exists given lipophilic tissue distribution (cf. lens accumulation in `PMID:31231834`) and `12 h` analog `T1/2`.

---

## 6. Mandatory Counter-Screens & Go/No-Go Remediation Gates

Do **not** advance `CHEMBL21908` to in vivo aging studies as-is. Any follow-up requires sequentially passing:

1. **Direct, cell-free NLRP3 engagement (Go: `IC50/Kd ≤ 500 nM`, Hill `0.8–1.3`, detergent-insensitive):** Recombinant NLRP3 NACHT ATPase activity or SPR/DSF/BLI ± `0.01%` Tween-20 + DLS aggregation check, benchmarked against `MCC950` (`CHEMBL3183703`).
2. **5-LOX deconvolution (Go: NLRP3 cellular `IC50` preserved in `Alox5-/-` BMDM or `>10×` selectivity over 5-LOX):** Compare WT vs `Alox5-/-` macrophages (IL-1β/pyroptosis) plus cell-free recombinant human 5-LOX (low- and high-peroxide/phosphorylated conditions per `PMID:12670876`).
3. **ADME / solubility / PPB triage (Go: sol `≥ 20 µM`, `fu` measured, `CLint` low):** Kinetic solubility pH 7.4, shake-flask `LogD7.4`, human/mouse PPB & whole-blood partitioning, and hepatocyte metabolite ID targeting O-dealkylation, `N`-demethylation, and 2-quinolone C3–C4 epoxidation.
4. **GLP-enabling safety panel:** Manual patch-clamp **hERG** (`IC50 / Cmax,u ≥ 30×`), ICH S2(R1) **Ames** ± S9 + micronucleus, PXR/AhR/CAR + **CYP1A2/2C9/2C19/2D6/3A4** inhibition/induction, 7-day primary human hepatocyte **DILI/BSEP** check, and **2-day in vivo rat LCB assay** (must show `<40%` LCB inhibition; avoid overpredictive rat lens explants per `PMID:31231834`).
5. **Medicinal-chemistry redesign (preferred over raw `CHEMBL21908`):** Lower `ALogP` by `≥1.0` unit (`LipE ≥ 4.0`) and install a polar/acidic `ARG578`-engaging warhead if true NLRP3 binding is confirmed.