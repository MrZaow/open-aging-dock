<!-- task_key=deep_red_team:15pgdh_CHEMBL25730:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Review: `15pgdh_CHEMBL25730` (`CHEMBL25730`)

**Verdict: `DOWNGRADE_RISK`** (downgraded from Round 1 `PROMISING_NOVEL`)  
**Target:** Human 15-hydroxyprostaglandin dehydrogenase `[NAD(+)]` (15-PGDH / *HPGD*, `CHEMBL1293255`, `UniProt:P15428`)  
**Candidate:** `CHEMBL25730` | `N-(3,4-dimethyl-5-isoxazolyl)-4-(benzylamino)benzenesulfonamide` | **CAS `153042-39-8`** | InChIKey `HADQVLLXWGMTEP-UHFFFAOYSA-N` | Catalog / Preclinical (0 trials)

## Executive Summary

Round 1 promoted `CHEMBL25730` as a naphthalene-free `STABLE_BINDER` (`-9.782 kcal/mol`, MD `-35.94 kcal/mol`, `RMSD 2.821 Å`, `QED 0.70`, PAINS `0`) that attenuates ET-1 off-target potency to `9,800 nM` (`Kb = 100 µM`). **This Round 2 deep red-team audit downgrades `CHEMBL25730` to `DOWNGRADE_RISK` (no active CoM patent block, hence not `PATENT_BLOCK`).** Four converging liabilities undermine translational viability:

1. **Metabolic prodrug trap into sulfisoxazole:** `CHEMBL25730` is structurally *N*-benzyl-**sulfisoxazole** (`CHEMBL453`, CAS `127-69-5`). Oxidative CYP *N*-debenzylation can unmask **sulfisoxazole**, rebounding ET_A affinity **12–16×** (`IC50 = 600–850 nM`) and importing full **antibacterial sulfonamide class toxicity** (idiosyncratic DILI, DRESS/SJS/TEN, cross-hypersensitivity, microbiome/AMR liability).
2. **Direct analog empirical disproof on 15-PGDH:** Of 574 ChEMBL `N-(3,4-dimethylisoxazol-5-yl)benzenesulfonamide` analogs, the sole directly tested entry on `CHEMBL1293255` is the flagship congener **BMS-182874** (`CHEMBL267458`, PubChem AID 2429 / `CHEMBL1614038`), which returned **`Potency = 39,810.7 nM` (`pChEMBL 4.40`, *Inconclusive*)** — a **~796,000-fold gap** vs sub-nanomolar 15-PGDH leads (`0.05 nM`, `CHEMBL6115043` / `PMID:40104792`), alongside `CYP2C9` inhibition (`AC50 = 631 nM`, *Active*) and promiscuous SDR activity (`CHEMBL4159`, `HSD17B10`, `39.8 µM`, *Active*).
3. **Complete experimental PK/PD vacuum & docking artifact risk:** Zero measured 15-PGDH `IC50`/`Ki`/`Kd`, zero `Cmax`/`fu`/`t1/2`, and a contact profile lacking canonical SDR catalytic anchors (`TYR151`, `SER138`, `LYS155`). Because `N-(3,4-dimethylisoxazol-5-yl)` arylsulfonamides are acidic (`pKa ≈ 4.5–5.3`; **>99% anionic at pH 7.4**), `NAD302_A` contacts risk representing electrostatic stacking artifacts.
4. **No new CoM IP & high clinical bar:** `CHEMBL25730` is public-domain 1994/1995 prior art (`PMID:8308857`, `PMID:7731020`), precluding CoM patentability while competing against active 15-PGDH MoU estates (Stanford/Epirium, Rodeo/Amgen, Kyorin) and Epirium's clinical benchmark **MF-300** (Phase 1 `NCT07613684` completed; Phase 2b `NCT07921420` planned for 24-week dosing in sarcopenia age 65+).

---

## 1. Compound Identity, Physicochemistry & Structural Pose Audit

| Property | `CHEMBL25730` (Candidate) | `CHEMBL453` (Sulfisoxazole Metabolite) |
| :--- | :--- | :--- |
| Formula / MW | `C18H19N3O3S` / `357.44 Da` | `C11H13N3O3S` / `267.31 Da` |
| CAS / InChIKey | `153042-39-8` / `HADQVLLXWGMTEP-UHFFFAOYSA-N` | `127-69-5` / `NHUHCSRWZMLRLA-UHFFFAOYSA-N` |
| `ALogP` / `TPSA` | `3.70` / `84.23 Å²` (`ΔALogP = +2.03`) | `1.67` / `98.22 Å²` |
| `HBA` / `HBD` / `RTB` / `HA` | `5` / `2` / `6` / `25` (`3` arom. rings) | `5` / `2` / `3` / `18` (`2` arom. rings) |
| `QED` / Ro5 viol. | `0.70` / `0` (`RO3: N`) | `0.82` / `0` (`RO3: N`) |
| `pKa` / ionization pH 7.4 | Est. `4.5–5.3` (99.2–99.9% anionic)* | ~`5.0–5.3` (99.2–99.6% anionic) |
| PubChem / Trials | HTTP 429 on REST / `0` trials | Approved antibacterial (`max_phase 4`) |

*\*Anchored to measured `pKa = 4.5` for BMS-182874 (`CHEMBL612558`).*

**Active-Site & Docking Audit (`PDB:2GDZ`, 1.65 Å; `UniProt:P15428`):** Human 15-PGDH utilizes the SDR catalytic tetrad (`ASN107`, `SER138`, **`TYR151`** proton acceptor, `LYS155`) adjacent to `NAD+` (`12–20`, `36–37`, `63–65`, `91`, `151–155`, `186–188`). `CHEMBL25730` engages substrate residue `GLN148_A` and hydrophobic pocket/NAD-flanking residues (`LEU139`, `ALA140`, `MET143`, `GLY184`, `ILE190`, `LEU191`, `ILE194`, `MET213`) plus `NAD302_A`, **but misses `TYR151`, `SER138`, `LYS155`, and `ASN107`**. Recent inhibitor-bound structures (`PDB:8CVN` with SW209415; `9PFL`, `9PFM`, `12YV`) demonstrate potent anchoring to the catalytic polar core rather than loose hydrophobic packing (`MD RMSD = 2.821 Å`, borderline drift for 25 heavy atoms). *Note:* `CHEMBL25730` is **weakly ligand-efficient** unless potency is sub-micromolar (for `HA = 25`, `ALogP = 3.70`: `IC50 = 10 µM → LE = 0.27 kcal/mol/HA, LLE = 1.30`; `1 µM → LE = 0.33, LLE = 2.30`; `0.1 µM → LE = 0.38, LLE = 3.30`).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Assessment

- **Composition-of-Matter (CoM) — Public Domain (No Block):** `CHEMBL25730` was explicitly synthesized and disclosed by Bristol-Myers Squibb in **Stein et al., *J Med Chem* 1994, 37:329–331 (`PMID:8308857`, `CHEMBL1127313`)** and **1995, 38:1344–1354 (`PMID:7731020`, `CHEMBL1128709`)**. Key BMS isoxazolyl-sulfonamide CoM patents — **`US5378715`** (granted Jan 1995, naphthalenesulfonamidoisoxazoles incl. BMS-182874; expired ~2013–2015) and **`US5612359`** (granted Mar 1997, biphenyl series; expired ~2016–2017) — are **expired**. Targeted Google Patents searches for `153042-39-8`, `HADQVLLXWGMTEP-UHFFFAOYSA-N`, and `"3,4-dimethylisoxazol-5-yl"` + `"benzylamino"` + `"benzenesulfonamide"` yielded **zero active CoM patent hits**.
- **New CoM Patentability — Blocked by Prior Art:** Explicit 1994/1995 disclosure destroys novelty (35 U.S.C. §102) for `CHEMBL25730`; any IP requires substantial structural innovation (e.g., non-sulfonamide, non-aniline bioisostere).
- **15-PGDH Method-of-Use (MoU) — Crowded Landscape:** Broad 15-PGDH inhibitor and regenerative/aging MoU portfolios are actively prosecuted by:
  - **Case Western / UT Southwestern / Rodeo Therapeutics / Amgen** (acquired Rodeo in 2021): **`WO2013158649`**, **`WO2021236779`**, **`US11345702B1`** (`CHEMBL5729136`, sub-nM heteroaryl carboxamides).
  - **Stanford University / Epirium Bio**: **`WO2021151014`**, **`WO2022082009`**, **`WO2023009618`**, **`WO2023009642`**, **`WO2024158931`** (sarcopenia/gerozyme MoU + pyrrolopyridine/bicyclic CoM).
  - **Kyorin Pharmaceutical**: **`WO2020160151A1` / `CA3125900A1`** (includes heteroaromatic/isoxazole motifs); plus combination filings **`US11957657B2`**, **`WO2018187698A2`**.
  - *Legal caveat:* Public-web patent screening does not substitute for formal SciFinder/Derwent/PatBase Markush FTO review prior to funding.

---

## 3. ChEMBL Close-Analog Selectivity (`≥ 0.60` Tanimoto) & Data-Curation Audit

| Compound | Sim. | Key Change vs `CHEMBL25730` | ET-1 / `ET_A` `IC50` (nM) | `ET_B` / `Kb` / Other Key Data | Source |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **`CHEMBL25730`** | `100%` | *p*-NHBn (candidate) | `9,800` (`pChEMBL 5.01`)* | `Kb = 100 µM` (rabbit carotid); **0 PGHD data** | `PMID:8308857`, `7731020` |
| **`CHEMBL30078`** | **`71.7%`** | *p*-NHEt | **`5,000`** (`pChEMBL 5.30`) | **2× more potent** on ET-1 | `PMID:7861414`, `7731020` |
| `CHEMBL312670` | `69.8%` | Unsubst. phenyl | **`500`** (`pChEMBL 6.30`) | `ET_B IC50 = 88,000 nM` (176× ET_A-sel.) | `10.1016/0960-894X(96)00441-6` |
| `CHEMBL282557` | `69.4%` | *p*-NHCH2COOH | `12,000` (`pChEMBL 4.92`) | Weak ET-1 | `PMID:7731020` |
| `CHEMBL286682` | `68.8%` | *p*-NHnPr | `27,000` (`pChEMBL 4.57`) | `Kb = 40 µM` (2.5× tighter func. vs `25730`) | `PMID:8308857`, `7731020` |
| `CHEMBL311258` | `67.4%` | *p*-Ph (biphenyl) | `9,900` (`pChEMBL 5.00`) | **`ET_B IC50 = 610 nM`** (16× **ET_B flip!**) | `10.1016/0960-894X(96)00441-6` |
| `CHEMBL26842` | `66.0%` | *p*-NHCONHPh | `38,000` (`pChEMBL 4.42`) | P2Y1 `<10%` inh. | `PMID:7731020`, `CHEMBL2069288` |
| `CHEMBL440653` | `61.8%` | Naphthyl + *p*-NHBn | **`590`** (`pChEMBL 6.23`) | `Kb = 900 nM` (16.6× tighter than `25730`) | `PMID:7731020` |
| **`CHEMBL453`** (SFX) | Met. | *p*-NH2 (**metabolite**) | **`600–850`** (`pChEMBL 6.07–6.22`)† | `ET_B = 24 µM`; `K_Bapp > 100 µM`; DrugMatrix `IC50 21.9 µM / Ki 13.5 µM` | `PMID:39823808`, `8308857`, `30918259` |
| **`CHEMBL267458`** | Sub. | BMS-182874 (naphthyl-NMe2) | **`15`** (`rat`); `150–570` | **15-PGDH: `39,810.7 nM` *Inconclusive***; **`CYP2C9: 631 nM` *Active***; **`HSD17B10: 39.8 µM` *Active*** | `CHEMBL1614038` (AID 2429), `1201862` |

*\*Curation alert:* ChEMBL `CHEMBL1127313` maps `CHEMBL877809` (rat VSM-A10 cells, erroneously labeled *Oryctolagus cuniculus*) to human `CHEMBL252`, duplicating the rat `9,800 nM` value from `CHEMBL4566`. **No true human recombinant ET_A/ET_B binding `IC50`/`Ki` exists for `CHEMBL25730`.** Moreover, **biphenyl `CHEMBL311258` flips selectivity to `ET_B` (`610 nM`)**, proving small *para*-substituent tweaks remodel ET receptor subtype engagement. †Also reported at `9,000 nM` (`PMID:10969989`).

---

## 4. Metabolism, Pharmacokinetics & Unbound `Cmax,u` Safety-Margin Math

`CHEMBL25730` lacks experimental ADME/PK. Using **sulfisoxazole (`CHEMBL453`)** FDA Gantrisin label PK (**2 g single PO dose**, healthy adults) as the class/metabolite benchmark:
- **`Cmax,total`:** `127–211 µg/mL` (mean **`169 µg/mL` = `632.2 µM`**; range `475.1–789.3 µM`), `Tmax = 1–4 h` (mean `2.5 h`), **`t1/2 = 4.6–7.8 h`**.
- **Protein binding:** **`~85%` albumin** (Sudlow Site I → **`fu ≈ 0.15`**) → **`Cmax,u = 71.3–118.4 µM` (mean `94.8 µM`)**.
- **Free-exposure ratio at sulfisoxazole clinical `Cmax,u`:** `Cmax,u / ET_A IC50 (0.60–0.78 µM)` = **`121.6–158.1×`** (mean; `91.4–197.3×` range); `Cmax,u / ET_B IC50 (24 µM)` = **`3.95×`**. Note that Sudlow Site I binding drives **bilirubin displacement (kernicterus contraindication)** and **warfarin/methotrexate DDIs** — critical hazards in polymedicated `65+` adults.

**Scenario Modeling for `CHEMBL25730` (`MW = 357.44 Da`, `ΔALogP = +2.03` vs SFX; likely `fu ≈ 0.01–0.05` unmeasured):**

| Assumed 15-PGDH `IC50` | Required `Cmax,u` (`1× IC50`) | Required `Cmax,total` (`fu = 0.05`) | Required `Cmax,total` (`fu = 0.01`) | Parent ET-1 Margin (`9.8 / IC50`) |
| :---: | :---: | :---: | :---: | :---: |
| `0.1 µM` (unproven) | `0.1 µM` | `2.0 µM` (`0.7 µg/mL`) | `10.0 µM` (`3.6 µg/mL`) | `98.0×` |
| `1.0 µM` (optimistic) | `1.0 µM` | `20.0 µM` (`7.1 µg/mL`) | `100.0 µM` (`35.7 µg/mL`) | `9.8×` |
| `10.0 µM` (realistic) | `10.0 µM` | `200.0 µM` (`71.5 µg/mL`) | `1,000.0 µM` (`357.4 µg/mL`) | **`0.98×` (collapsed)** |
| `39.8 µM` (BMS-182874 ref.) | `39.8 µM` | `796.0 µM` (`284.5 µg/mL`) | `3,980.0 µM` (`1,422.6 µg/mL`) | **`0.25×` (inverted)** |

**CYP *N*-Debenzylation Rebound Check:** Assuming `fu,parent = 0.02` (`Cmax,u = 1.0 µM → Cmax,total = 50 µM`), net `10%` or `25%` metabolic conversion to sulfisoxazole (`fu = 0.15`) produces **`SFX_u = 0.8–1.9 µM` (`1.0–2.4×` ET_A `IC50 = 0.78 µM`)**; at `Cmax,u = 10 µM` (`Cmax,total = 500 µM`), **`SFX_u = 7.5–18.8 µM` (`9.6–24.0×` ET_A `IC50`)**. Thus metabolic debenzylation abolishes the Round 1 claimed ET-1 attenuation.

---

## 5. Toxicology, Assay-Interference & Chronic Aging-Indication Safety

- **Reactive Metabolites / DILI / SCARs (`HIGH RISK`):** While sulfisoxazole itself is an older drug, *N*-benzyl cleavage yields **benzaldehyde** plus *p*-aniline sulfisoxazole, which undergoes CYP *N*-hydroxylation → reactive hydroxylamine/nitroso intermediates → covalent protein haptenization. Per NCBI LiverTox (`PMID:31643703`), systemic sulfonamides cause idiosyncratic **immune-mediated DILI (~0.5–1.0% of hypersensitivity cases; positive rechallenge documented)**, **DRESS, SJS/TEN**, agranulocytosis, and hemolytic anemia — **unacceptable for prophylactic geroscience dosing**.
- **AMES / Genotoxicity:** Parent sulfisoxazole is **generally negative** in standard Ames assays, though `CHEMBL25730` requires **de novo Ames ±S9** and micronucleus testing due to the *N*-benzyl-*p*-aniline moiety and benzaldehyde/iminium pathway.
- **hERG / QT:** Sulfisoxazole is **clean** (`hERG <50% @ 10 µM`, DrugMatrix `CHEMBL1909046`; `AC50 > 30 µM`, `CHEMBL5291721`), but adding a lipophilic benzyl group (`ALogP 3.70`) elevates hERG risk; manual patch-clamp is mandatory.
- **CYP / Carbonic Anhydrase:** `BMS-182874` hits **`CYP2C9` (`631 nM`, *Active*)**; sulfisoxazole hit `CYP2C19` at `6.3 nM` (*Inconclusive* qHTS, `CHEMBL1201862`) but was `<50% @ 10 µM` in DrugMatrix (`CHEMBL1909046`). Sulfisoxazole `CA-II` (`CHEMBL205`) was `<50% @ 10 µM` in DrugMatrix.
- **Assay Interference:** Despite PAINS `0`, acidic lipophilic arylsulfonamides risk **colloidal aggregation** and **UV/NADH interference** in coupled 15-PGDH qHTS assays.
- **On-Target Aging Liability (Colorectal Tumorigenesis):** 15-PGDH is an established **in vivo colon tumor suppressor** antagonizing COX-2 (`Yan et al. 2004`, `PMID:15574495`; `Myung et al. 2006`, `PMID:16880406`). Whereas short-term/pulsed inhibition aids regeneration (`SW033291`, `PMID:26068857`; `Palla et al. 2021`, `PMID:33303683`), chronic daily systemic `PGE2` elevation in older adults creates adenoma/CRC promotion risk, requiring **pulsed dosing**, GI-risk exclusion, and benchmarking against **MF-300** (Phase 1 `NCT07613684`: `n = 100`, SAD `75–800 mg`/MAD `75–200 mg` QD × 5d, `t1/2 ~ 12.2–15.9 h`, completed Oct 2025, no SAEs; Phase 2b `NCT07921420`: `n = 225`, `75/200 mg` QD × 24 wk, 5xCST, est. start Jan 2027).

---

## 6. FTO & Liability Summary Matrix

| Domain | Status | Verified Quantitative Evidence / Citation |
| :--- | :---: | :--- |
| **CoM Patent / FTO** | PASS (Public Domain) | Disclosed 1994/1995 (`PMID:8308857`, `7731020`); `US5378715`/`US5612359` expired; no new CoM IP possible |
| **15-PGDH MoU IP** | **RISK (Crowded)** | `WO2013158649`, `WO2021236779`, `US11345702B1`, `WO2022082009`, `WO2024158931`, `WO2020160151A1` |
| **On-Target 15-PGDH Potency** | **CRITICAL GAP** | `0` data for `CHEMBL25730`; analog BMS-182874 = `39,810.7 nM` *Inconclusive* (`CHEMBL1614038`) |
| **ET-1 / `ET_B` Selectivity** | **HIGH RISK** | Parent `9.8 µM` (rat misannotated); metabolite SFX `0.60–0.85 µM`; `CHEMBL311258` `ET_B = 610 nM` |
| **Metabolism / Reactive Met.** | **HIGH RISK** | CYP *N*-debenzylation → sulfisoxazole + benzaldehyde; hydroxylamine/nitroso haptenization |
| **DILI / SCARs / AMR** | **HIGH RISK** | LiverTox (`PMID:31643703`): 0.5–1.0% DILI w/ hypersensitivity, DRESS/SJS/TEN, microbiome selection |
| **PK / `Cmax,u` Margin** | **CRITICAL GAP** | Zero PK; SFX 2 g PO `Cmax,u = 94.8 µM` (`fu 0.15`); `10 µM` target collapses ET-1 margin (`0.98×`) |
| **hERG / QT / Ames / CYP** | **MODERATE–HIGH** | SFX hERG `<50% @ 10 µM` (clean) & Ames neg; `CHEMBL25730` untested; BMS-182874 `CYP2C9 = 631 nM` |
| **15-PGDH Class Safety** | **MODERATE–HIGH** | Colon tumor suppressor (`PMID:15574495`, `16880406`); chronic daily systemic `PGE2` risk vs pulsed |

---

## 7. Required Counter-Screens & Go/No-Go Gates

1. **Orthogonal 15-PGDH confirmation (kill gate):** Enzymatic **LC-MS/MS 15-keto-PGE2** assay (`±0.01%` Triton X-100) + **DSF/SPR** with `SW033291` positive control; **abort if `IC50 > 1 µM`**.
2. **Metabolic & ET selectivity gate:** Human hepatocyte/HLM **MetID + GSH trapping** (±NADPH) quantifying *N*-debenzylation to `CHEMBL453`; recombinant **human `ET_A`/`ET_B` radioligand binding** (`≥100×` margin required over both `CHEMBL25730` and `CHEMBL453`), plus **`HSD17B10`/SDR panel**.
3. **Safety pharmacology:** **Ames ±S9**, manual **hERG patch-clamp** (`IC50 > 30× Cmax,u`), **CYP2C9/2C19/3A4 IC50 + TDI**, **HSA `fu`** (equilibrium dialysis), and Sudlow Site I warfarin/bilirubin displacement.
4. **Recommendation:** **Do not advance `CHEMBL25730` directly** into aging/sarcopenia translation. Retain only as a computational probe if orthogonal assays prove sub-micromolar potency; otherwise **scaffold-hop away from the sulfisoxazole/aniline-sulfonamide core** toward non-antibacterial, patentable, catalytic-tetrad-engaging chemotypes benchmarked against `MF-300` and `SW033291`.