<!-- task_key=deep_red_team:15pgdh_CHEMBL4435421:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Review: `CHEMBL4435421` (`15pgdh_CHEMBL4435421`) — Human 15-PGDH

**Verdict: `DOWNGRADE_RISK`** *(prior Round 2: `PROMISING_NOVEL`)*  
**Target:** 15-PGDH / `HPGD` (UniProt `P15428`, `CHEMBL1293255`, 266 aa, catalytic `Tyr151`)  
**Compound:** `CHEMBL4435421` | `CID 4440850` | `SCHEMBL11377043` | Enamine `Z55889541` | `SR-01000046405` | `ZINC5694713`  
**Formula / InChIKey:** `C14H9F3N2O` (MW `278.23`) | `ZEAZYZJHBHLZMU-UHFFFAOYSA-N` | *N*-[3-(trifluoromethyl)phenyl]-1,3-benzoxazol-2-amine  
**SMILES:** `FC(F)(F)c1cccc(Nc2nc3ccccc3o2)c1` | `ALogP 4.59` (`XLogP 4.3`) | `TPSA 38.06 Å²` | `Fsp3 0.071` | `QED 0.7446`

## 1. Executive Summary & Correction of Prior Assessment

While `CHEMBL4435421` is alert-free (`0` PAINS/ChEMBL alerts), structurally orthogonal to known actives (`max_tanimoto = 0.2353`), and MD-stable (`consensus = -9.95 kcal/mol`, `RMSD = 1.688 Å`, `-26.29 kcal/mol` interaction energy onto `NAD302_A` / `PHE185_A`), **five findings require downgrading to `DOWNGRADE_RISK`**:

1. **Prior activity misquoted:** Round 2 claimed *">120 µM inactive ChEMBL profile."* Actually, `CHEMBL4430641` (`CHEMBL4428106`, `PMID:27614916`, `AID 1630583`) records an **exact `=` value**: baker's yeast α-glucosidase **`IC50 = 120,240 nM` (`120.24 µM`)**, the weakest active in a `32.49–120.24 µM` noncompetitive series. PubChem `AID 1259310` (FBW7), `1259374` (MITF), `1259422` (TEAD-YAP), and `1508602` (GPR151) are Inactive. **Zero** `15-PGDH` assays exist for `CHEMBL4435421` or any of the `41` closest ChEMBL analogs (`50–69%` sim).
2. **Below-0.70 promiscuity & artifact cluster:** No ChEMBL analog reaches `>=0.70` similarity, masking **`21 / 41`** analogs at `50.0–68.9%` similarity with `<=10 µM` hits—including **firefly luciferase (`EC50 = 830 nM`)**, **AmpC β-lactamase (`4.47 µM`)**, bidirectional **miR-21/NPC1/Rab9 qHTS hits**, **c-Raf (`27 nM`)**, **NPY5R (`144 nM`)**, **5-LOX (`1.21 µM`)**, and **15-LOX (`1.26 µM`)**.
3. **Solubility & unbound-`Cmax` ceiling:** Even with a polar `-SO2Et` group, analog `CHEMBL1956844` (`62.7%` sim) exhibits **kinetic solubility `800 nM` (`0.8 µM`) at pH 6.8 (1% DMSO)** (`PMID:22300657`). Reaching `80%` occupancy for a `100 nM–1 µM` hit at `fu,p = 0.005` demands `80–800 µM` total `Cmax` (`100–1,000×` above analog solubility).
4. **Class hepatotoxicity / ADMET void:** `0` AMES, hERG, DILI, HepG2, or CYP (`1A2/2C9/2C19/2D6/3A4`) data exist. PubChem `fastsimilarity_2d` (≥80%, 881-bit) flags **zoxazolamine (`CID 6103`, `CHEMBL472566`)** as neighbor #1; benzoxazolone **chlorzoxazone (`CHEMBL1371`)** carries an OpenFDA **WARNING** for *"serious (including fatal) hepatocellular toxicity."* Ring-opening risks `2-aminophenol` (*o*-iminoquinone) and `3-(trifluoromethyl)aniline` metabolites.
5. **CoM prior art & clinical bar:** PubChem links `CID 4440850` to **two legacy US patents (`US-4088770-A`, `US-4275210-A`)** and `SCHEMBL11377043`. Active `15-PGDH` patents dominate orthogonal scaffolds, and Epirium Bio's **`MF-300`** completed Phase 1 (`NCT07613684`, `n=100`, Oct 2025) and enters Phase 2b sarcopenia (`NCT07921420`, `75/200 mg QD × 24 wk`, `n=225`, 5×CST).

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

*Limitation: Google Patents XHR returned HTTP `503` and PubChem SDQ `404`; claim texts/assignees for `US-4088770-A` and `US-4275210-A` could not be directly retrieved and require manual WIPO PATENTSCOPE (`inchikey=ZEAZYZJHBHLZMU-UHFFFAOYSA-N`) / USPTO counsel verification.*

| Identifier / Source | Type / Year | Verified Scope / Title | FTO Risk |
| :--- | :--- | :--- | :--- |
| `US-4088770-A` (`US4088770`) | PubChem xref (legacy US) | Title/claims **unretrievable**; legacy term | **Med:** Likely expired; bars bare CoM IP |
| `US-4275210-A` (`US4275210`) | PubChem xref (legacy US) | Title/claims **unretrievable**; manual check | **Med:** Derivative needed for CoM IP |
| `US-9789116-B2` (`CHEMBL5726493`, 2017) | Granted US | Modulating SDR activity | **Low–Mod:** Orthogonal; check use claims |
| `US-9790233-B2` (`CHEMBL5726509`, 2017) | Granted US | Modulating 15-PGDH (SW033291) | **Low–Mod:** Distinct core CoM |
| `US-10301320-B2` (`CHEMBL5727011`, 2019) | Granted US | Modulating 15-PGDH activity | **Low–Mod:** Audit aging/repair claims |
| `US-10869871-B2` (`CHEMBL5728183`, 2020) | Granted US | Modulating SDR activity | **Low–Mod:** Monitor continuations |
| `US-8637558-B2` (`CHEMBL3639291`, 2014) | Granted US | TZD derivative (`CHEMBL590265`, `31 nM`) | **Low:** Orthogonal TZD core |

**FTO Conclusion:** Not a confirmed `PATENT_BLOCK`, **but poor unmodified CoM posture** (`Z55889541`, `SCHEMBL11377043`, two legacy US xrefs). Note also PubChem classifies `CID 4440850` under `HID 120` (OECD single aryl-`CF3` PFAS registry—track EU REACH scope, though not a legacy polyfluoroalkyl chain).

## 3. Structural Fit & ChEMBL Close-Analog Selectivity / Interference

Human `15-PGDH` structures—`2GDZ` (`1.65 Å`, `NAD+`), `8CVN` (`2.4 Å`, cryo-EM `SW209415`/`SWL`+`NAI`), `8CWL` (`2.9 Å`, `SW222746`/`RLD`+`NAI`), `8FD8` (`3.3 Å`, `NADH`), `9PFL` (`1.65 Å`, `A1CH2`+`NAD+`), and `9PFM` (`1.88 Å`, `SWL`+`NAD+`)—reveal an **induced-fit dynamic lid** hinged by **`F185` (`PHE185_A`) and `Y217`** (`PMID:36774348`). Rigid docking (`ΔG = -9.95 kcal/mol`, nominal `Kd = 50.9 nM` at `298.15 K`) carries ±2–4 kcal/mol uncertainty (**`1.49 µM` to `43.5 µM`**) and omits `NAD+` vs. `NADH` kinetics and lid-closing entropy.

ChEMBL similarity returned **`0` analogs `>=0.70`** (closest: `CHEMBL5307790`, `68.9%`, `1,3-benzoxazin-4-one` isomer, inactive at `30 µM` vs. *T. cruzi* LAP). Of **`41` analogs at `50.0–68.9%`**, **`21 / 41`** had `<=10 µM` potency (`0` tested on `15-PGDH` or CYPs; only bis-`m-CF3`-benzimidazole `CHEMBL528437` had single-point hERG `-4%/8%`, `CHEMBL3301458`). Within the `359` ChEMBL `2-anilinobenzoxazoles`, kinase hinge-binders predominate.

| Analog (Sim %) | Diff. | Verified ChEMBL Data (`PMID`/Doc) | Red-Team Flag |
| :--- | :--- | :--- | :--- |
| `CHEMBL4435421` (100%) | Parent | α-glucosidase **`IC50 = 120.24 µM`** (`=`, `PMID:27614916`); 4 AIDs Inactive | Weak hit; `0` 15-PGDH data |
| `CHEMBL1956844` (62.7%) | `+5-EtSO2-` | **mNPY5R `144 nM`**; **kinetic sol. `800 nM`** pH 6.8 (`PMID:22300657`) | GPCR + **sub-µM solubility** |
| `CHEMBL1778391` (51.6%) | Hinge ext. | **c-Raf `27 nM`**, **B-Raf V599E `110 nM`** (`PMID:21543226`) | Kinase off-target |
| `CHEMBL1269619` (50.0%) | `4-Et` Ph | **5-LOX (`ALOX5`) `1,210 nM`** (`PMID:20870413`) | **Eicosanoid off-target** |
| `CHEMBL1373821` (61.4%) | Pyr.-amide | **15-LOX (`ALOX15`) `1,259 nM`**, RORγ `1,995 nM`, Tau ThT `2,818 nM` | **Eicosanoid / ThT hit** |
| `CHEMBL1521092` (50.0%) | `2-F` Ph | **Firefly luciferase `EC50 = 830 nM`**, Rab9 `398 nM`, **miR-21 ±`521 nM`** | **Luciferase / qHTS artifact** |
| `CHEMBL1269508` (63.2%) | Unsub. Ph | **miR-21 ±`464.5 nM`** (act & inhib), NPC1 `1,995 nM`, Rab9 `2,512 nM` | **Promiscuous qHTS** |
| `CHEMBL1363390` (56.5%) | `4-OCF3` | **miR-21 ±`2,075 nM`**, NPC1 `2,512 nM`, Rab9 `3,981 nM`, Tau FP `10 µM` | **FP / reporter artifact** |
| `CHEMBL1378419` (50.0%) | `2,6-diMe` | **AmpC β-lactamase `4,467 nM`** (+detergent), lipid `517 nM` | **Promiscuity / aggregation** |
| `CHEMBL4549591` (50.0%) | `4-OPh` | α-glucosidase noncomp. `Ki 31.33 µM`, `IC50 32.49 µM` (`PMID:27614916`) | Noncomp. binding |
| `CHEMBL4524942` (50.0%) | Bis-`m-CF3` | Rat L6 **mitochondrial uncoupling `EC50 = 700 nM`** (`CHEMBL4354849`) | Acidic uncoupler alert |

*(Also `CHEMBL92824`, `53.2%`: EGFR `577 nM`, BCRP `940 nM`; `CHEMBL5401153`, `50.0%`: IDH2-R140Q `37 nM`, lead-opt `PMID:37706660` explicitly mitigated **hERG** on `m-CF3-aniline` heteroaryls.)*

## 4. Quantitative PK (`Cmax,u`), Safety & Chronic-Use Audit

**Benchmark `SW033291` (`CHEMBL4061483`, `CHEMBL4049436`, `PMID:28398755`, `10 mg/kg IP` CD1 mouse):** `MW 412.61`, `ALogP 6.18`, `Ki = 0.1 nM` (`pChEMBL 10.00`, `LLE 3.82`), `IC50 = 2.2 nM` (`8.66`), amorphous sol. `0.3 µg/mL` (`0.73 µM`), mouse S9 `t1/2 = 1.38 hr`, `PPB = 99.98%` (**`fu,p = 0.0002`**), `Cmax = 1,500 nM` → **`Cmax,u = 0.30 nM` (`3.0× Ki`, `0.14× IC50`)**, `Cp(3 h) = 260 nM` (`Cu = 0.052 nM`), `AUC = 1,383.33 ng·h/mL` (`3,352.6 nM·h`; `AUCu = 0.671 nM·h`). Tight binding drives A549 PGE2 boost (`1.9×` at `20 nM`) and murine efficacy (`PMID:26068857`, `33303683`, `37820010`, `41308124`), while `(+)-SW209415` (`10,000×` solubility, `PMID:29472361`) and oral quinoxalines (`PMID:36322935`) supersede SW033291 PK.

**`CHEMBL4435421` (`fu,p = 0.005` assumed for neutral `ALogP 4.59` diarylamine; sol.-cap `0.8 µM` from `CHEMBL1956844`):**

| Assumed `IC50` | `LE` / `LLE` | `Cmax` (50% TE) | `Cmax` (80% TE, `4×`) | TE @ `0.8 µM` (`Cu=4 nM`) | Redfern `hERG/Cmax,u` (`hERG=3 µM`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `10 nM` | `0.548` / `3.41` | `2.0 µM` | `8.0 µM` | `28.6%` | `75×` (pass) |
| `100 nM` | `0.479` / `2.41` | `20.0 µM` | `80.0 µM` | **`3.8%`** | **`7.5×` (FAIL `<30×`)** |
| `1 µM` | `0.411` / `1.41` | `200.0 µM` | `800.0 µM` | **`0.4%`** | **`0.8×` (FAIL)** |
| `10 µM` | `0.343` / `0.41` | `2,000 µM` | `8,000 µM` | **`0.0%`** | **`0.08×` (FAIL)** |

*(Even at `hERG = 10 µM`, a `100 nM` hit gives `25×` — still below Redfern's `30×` safety margin.)*

### FTO & Liability Summary Matrix

| Domain | Verified Evidence | Severity | Required Counter-Screen / Action |
| :--- | :--- | :--- | :--- |
| **FTO / CoM IP** | `US-4088770-A`, `US-4275210-A`, `SCHEMBL11377043`, active `15-PGDH` method patents | **MED** | Manual WIPO/USPTO claim check; redesign for CoM IP |
| **On-Target Potency** | `0` assays vs. `CHEMBL1293255`; docking ±`2–4 kcal/mol` error | **CRIT** | `15-PGDH` LC-MS/MS `IC50`/`Ki` ±`0.01%` Triton X-100 |
| **Artifacts / Off-Targets** | Luciferase `830 nM`, AmpC `4.47 µM`, `5/15-LOX`, `NPY5R`, `c-Raf` | **HIGH** | DLS aggregation, SPR/DSF, `ALOX5/15`, COX-1/2, SafetyScreen44 |
| **DILI / Reactive Metab.** | `CID 6103` zoxazolamine; chlorzoxazone OpenFDA **fatal DILI warning** | **HIGH** | Hepatocyte/HepG2 tox, BSEP, CYP **GSH/KCN trapping** |
| **AMES / Genotox** | Potential `3-(trifluoromethyl)aniline` hydrolysis; `0` AMES data | **HIGH** | GLP AMES (±S9, 5 strains), micronucleus, pH 2/7.4 stability |
| **hERG / QT** | `ALogP 4.59`; `0` benzoxazole hERG data; `PMID:37706660` flag | **HIGH** | Patch-clamp `hERG`, `Nav1.5/Cav1.2`; require `>=30× Cmax,u` |
| **Chronic On-Target Risk** | `15-PGDH` KO: **`7.6×` colon tumors** (*Apc^Min*, `PMID:16880406`); tumor suppressor (`PMID:15574495`, `19470469`, `18593902`); human LOF **PHO** (`PMID:18500342`) | **HIGH** | **Pulse/localized dosing** over lifetime systemic exposure; differentiate vs. `MF-300` (`NCT07921420`) |
| **PFAS Tag** | PubChem `HID 120` OECD aryl-`CF3` PFAS registry | **LOW** | Evaluate `-CF3` replacements (`-CN`, `-Cl`) in lead-opt |

## 5. Gate-Keeping Next Steps

Do **not** advance `CHEMBL4435421` in vivo as-is. Execute a **Tier 1 kill-gate** on `Z55889541`: (1) kinetic solubility (pH 7.4/6.8), DLS aggregation, and detergent-controlled `15-PGDH` LC-MS/MS `IC50`/`Ki` (pos. ctrl: `SW033291`) — **kill if `IC50 > 1 µM`, detergent shift `>3×`, or solubility `<5 µM`**; (2) only if `IC50 <= 300 nM`, run `NAD+/NADH` SPR/cocrystal (`F185`/`Y217`), `ALOX5/15`/SafetyScreen44, CYPs + GSH trapping, `AMES ±S9`, and patch-clamp `hERG`; (3) redesign to **`ALogP <= 3.0`, `Fsp3 >= 0.3`, `LLE >= 4.0`, sol. `>10 µM`** exiting the `2-anilinobenzoxazole` / `m-CF3-aniline` liabilities and legacy US patent prior art, targeting **pulsed or localized** efficacy to outpace `MF-300`.