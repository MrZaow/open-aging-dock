<!-- task_key=deep_red_team:15pgdh_CHEMBL19136:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

## 1. Executive Verdict & Prior-Review Challenge

**Verdict: `DOWNGRADE_RISK`** (from `PROMISING_NOVEL`; **no verified active CoM `PATENT_BLOCK`**).

Round 2 called `CHEMBL19136` (`CID 9948863`, `XFZHNLAPVOHWLM-UHFFFAOYSA-N`, `C18H15N5O`, `MW 317.35`, `XLogP 3.2`, `ALogP 2.92`, `TPSA 76.58 Å²`, `HBD 1`, `HBA 5`, `RTB 5`, `4` aromatic rings, `Fsp3 0.11`, `QED 0.6122`, `0` Ro5/ChEMBL alerts) a clean scaffold with "benign `275 nM` CysLT1 activity." Verification refutes that framing:

1. **Zero Primary-Target Data & Catalytic Gap:** `0` biochemical/cellular assays exist vs human 15-PGDH (`CHEMBL1293255`, UniProt `P15428`, 26,086 ChEMBL rows) and `0` Tox21/safety rows (`9` PubChem AIDs total, all LTD4/CysLT1). Docked contacts (`ALA140_A, GLN148_A, GLY184_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`) engage `PHE185_A`, `GLN148_A`, and `NAD302_A`, but omit catalytic `SER138`, proton acceptor `TYR151` (`P15428`), and lid hinge `TYR217` (`2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`; `PMID:36774348`, `PMID:34641449`, `PMID:40864846`).
2. **Active In Vivo Pharmacology & Analog Cliff:** Beyond 2 nM pre-fetched rows (`CHEMBL5645` `Ki=275 nM`, `CHEMBL2094254` `IC50=1000 nM`; `PMID:2157009`), ChEMBL holds **6 omitted in vivo guinea-pig records** (`CHEMBL1124940`, `PMID:2104935`): **90% IG / 88% ID** LTD4 bronchoconstriction inhibition at `25 mg/kg` (vs `4%`/`-15%` at `3 mg/kg`) and `76%` ovalbumin inhibition at `25 mg/kg` (vs `6%` at `10 mg/kg`). Six of ten `>=0.70`-Tanimoto analogs are **15–38× more potent CysLT1 antagonists (`Ki=7.3–18 nM`)**.
3. **Hard Chemotype Tox Liabilities:** Sister `(2-quinolinylmethoxy)phenyl`-tetrazoles show **peroxisomal enzyme induction** (`RG 7152`, `CHEMBL418551`, `PMID:7982537`), **PPARγ agonism + 6-mo hepatomegaly, BAT proliferation, estrous arrest, and male-mouse nephrotoxicity** (`RG 12525`, `CHEMBL18518`, `PMID:8566477`, `PMID:11269571`), and tetrazole **Tox21 PPAR/CYP/MMP/p53 flags** (`LY-171883`/`tomelukast`, `CHEMBL162358`, `CID 3969`).
4. **DMPK Hurdles:** Clinical analog `RG 12525` exhibits **UGT1A1/1A3 tetrazole N2-glucuronidation** (gut-wall extraction + 6-fold HLM variability; `PMID:11181497`), **`CYP3A4 Ki=0.5 µM`**, and **`PPB>99.9%` (`fu<0.001`)** (`PMID:11269571`), vs benchmarks `SW033291` (`CHEMBL4061483`, `IC50=2.2 nM`, `Ki=0.1 nM` preincubated, `PMID:28398755`) and `MF-300` (Phase 1 `NCT07613684` completed Oct 2025, `n=100`; Phase 2b sarcopenia `NCT07921420`, `75/200 mg QD × 24 wk`, `n=225`).

---

## 2. Patent / FTO & Prior-Art Audit

`CID 9948863` links to **18 PubChem patents** (`14` US/WO/EP). `search_web` returned HTTP 429; records below derive from PubChem PatentID xrefs and EuropePMC `SRC:PAT`. Statutory 20-yr terms exclude unverified PTA/PTE/reissue extensions; **external legal FTO is mandatory**.

| Patent / Family | Filing / Priority | Inventors / Origin | Scope | 20-Yr Term & Risk |
| :--- | :--- | :--- | :--- | :--- |
| `US4839369` (`EP0200101`, `AU597249`, `AU5639886`) | `1986-03-13` (Pri `US19850723781`), pub `1989` | Youssefyeh et al. (Rorer) | Aryl/heteroaryl ethers; anti-inflammatory CoM | Expired ~2006 (`Low`) |
| `US4874769` (`WO8705510`, `EP0260305`, `JP-S63503139-A`, `CA-1324142-C`, `AU-612569-B2`) | PCT `1987-03-11` (US `1988-01-05`), pub `1989` | Youssefyeh, Lee et al. (Rorer) | Quinolinyl ether/thioether tetrazoles; 5-LOX/LTD4 CoM | Expired ~2007–08 (`Low`) |
| `US6635655` | `2000-09-14` (Pri `US19990131455`), pub `2003` | Jayyosi, McGeehan, Kelley et al. | Di-aryl acid **PPAR ligand binders** | Term ended `2020-09-14` (`Low-Mod`; verify PTA) |
| `USRE40558` / `KR-100709498-B1` | Linked to `CID 9948863`; absent in EuropePMC | Unverified metadata | Reissue / KR family linked w/ `US6635655` | **Data gap** (`Mod`; verify claims/expiry) |
| `US7705041` (`US2006034786`, `US2011014250`, `EP1358868`, `FR2838641`, `FR2846230`) | `2005-08-12` (Pri `FR20030050023`), pub `2010` | Michelet, Commo, Rozot, Boulle | **15-PGDH inhibitors incl. tetrazoles** (skin/hair) | ~`2025-08-12` (`Low-Mod`; topical; prior art) |
| Modern 15-PGDH MoU (2015–2026) | Not in EuropePMC `SRC:PAT` (`hitCount=0`) | Stanford/Blau (`PMID:33303683`, `PMID:42228536`), CWRU/Markowitz (`PMID:26068857`, `PMID:36322935`), Epirium (`MF-300`) | Sarcopenia, GLP-1RA muscle loss, cartilage (`PMID:41308124`) | **Unverified active MoU** (`High`; PatSnap/WIPO check) |

**FTO Summary:** `CHEMBL19136` CoM is prior-art public domain (no CoM exclusivity for repurposing); active systemic 15-PGDH MoU filings and `USRE40558`/`KR100709498B1` require formal legal review.

---

## 3. ChEMBL Close-Analog Selectivity (`>=0.70` Tanimoto) & Class SAR

ChEMBL lists **11 analogs at `>=0.70`** (`43` at `>=0.55`; **0** named/clinical-phase hits). All reported assays target CysLT1/LTD4 or 5-LOX/COX—zero target 15-PGDH.

| ChEMBL ID | Tan. | MW/ALogP | Key Activity | Doc (PMID) | Liability |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `CHEMBL19136` | `1.000` | `317.3/2.92` | `CysLT1 Ki=275 nM`; GP `90% IG/88% ID @25 mg/kg` vs `4%/-15% @3` | `CHEMBL1124743` (`2157009`), `1124940` (`2104935`) | Oral cliff; **0** 15-PGDH/ADMET |
| `CHEMBL18816` | `0.955` | `423.5/4.50` | `Ki=8.5 nM`; `IC50=12 nM`; anaph. `ED50=30 mg/kg PO` | `CHEMBL1124744` (`2157010`) | **32×** CysLT1 |
| `CHEMBL18405` | `0.816` | `423.5/4.50` | `Ki=7.3 nM`; `IC50=20 nM`; wheal `ED50=6.8 mg/kg` | `CHEMBL1124744` (`2157010`) | **38×** CysLT1 |
| `CHEMBL18597` | `0.816` | `423.5/4.50` | `Ki=8.0 nM`; `IC50=34 nM`; wheal `ED50=3.0 mg/kg` | `CHEMBL1124744` (`2157010`) | **34×** CysLT1 |
| `CHEMBL18177` | `0.809` | `331.4/3.11` | `Ki=160 nM`; `IC50=280 nM` | `CHEMBL1124743` (`2157009`) | 1.7× CysLT1 |
| `CHEMBL97541` | `0.776` | `359.4/3.89` | `Ki=18 nM`; `IC50=36–45 nM`; `100%` anaph. PO | `CHEMBL1124743`/`1125146` (`2170649`) | **15×** CysLT1 |
| `CHEMBL81199` (Wy-49,451) | `0.776` | `317.3/2.92` | `ED50=0.4–3 mg/kg`; **5-LOX `3.9–6.2 µM`; COX `13.4 µM`** | `CHEMBL1124940`/`1125472` (`1635053`) | **COX opposes PGE2!** |
| `CHEMBL131266` | `0.750` | `450.5/4.10` | `Ki=108 nM` | `CHEMBL1133579` (`10669566`) | 2.5× CysLT1 |
| `CHEMBL328815` | `0.736` | `399.5/4.53` | `Ki=15 nM`; `IC50=20 nM`; `ED50=10–12 mg/kg` | `CHEMBL1125146` (`2170649`) | **18×** CysLT1 |
| `CHEMBL97287` | `0.735` | `361.4/3.34` | `Ki=69 nM`; `IC50=250 nM`; **`T1/2 ~ 4 hr`** | `CHEMBL1124743`/`1125146` | Short `t1/2` prior |
| `CHEMBL18671` | `0.731` | `423.5/4.50` | `Ki=10 nM`; `IC50=12 nM`; wheal `ED50=1.8 mg/kg` | `CHEMBL1124744` (`2157010`) | **28×** CysLT1 |

**Key `<0.70` Comparators & FDA Labels:**
- `RG 7152` (`CHEMBL418551`, `CID 129968`, `MW 361.4`, `XLogP 3.6`, `Ki=38–42 nM`, `T1/2=4 hr`): hepatic peroxisomal β-oxidation/PBE induction in rat, mouse, GP, monkey (`PMID:7982537`).
- `RG 12525` (`CHEMBL18518`, `CID 129044`, `MW 423.5`, `XLogP 4.7`, `Ki=3.0 nM`, asthma `200–800 mg PO`, `PMID:1958449`, `PMID:8154635`): PPARγ agonist (`PMID:11269571`); 6-mo tox showed hepatomegaly/hypertrophy, BAT proliferation, estrous arrest, and male-mouse nephrotoxicity (`PMID:8566477`).
- `LY-171883` (`CHEMBL162358`, `CID 3969`, Phase 2): **Tox21 active** on `PPARγ` (`0.52–2.20 µM`, `AID 2283400`), `PPRE_CIS` (`2.26 µM`, `AID 2282958`), `PPARα` (`27.7 µM`, `AID 2283001`), `CYP2C9` (`0.15–0.17 µM`, `AID 2284391`), `CYP2C19` (`0.15 µM`, `AID 2284395`), `CYP3A4` (`11.3–13.0 µM`, `AID 2284096`), `MMP` (`33.5–46.1 µM`, `AID 2283428`), `p53` (`16.7–58.0 µM`, `AID 2283590`); **hERG inactive** (`11.7 µM`, `AID 2284432`).
- **FDA Class Labels:** `Montelukast` (`CHEMBL787`, `black_box_warning=1`): **Boxed Warning** for serious neuropsychiatric events. `Zafirlukast`: **Hepatotoxicity Warning** (fatal hepatic failure at `40 mg/day`).

---

## 4. Quantitative Free-Concentration (`Cmax,u`) & Liability Matrix

No measured PK or `15-PGDH IC50` exists for `CHEMBL19136`. Scenario math uses measured analog PPB (`RG 12525 fu<0.001`, `SW033291` mouse `fu=0.0002` / solubility `0.3 µg/mL`, `CHEMBL4049436`) across an illustrative oral total exposure range **`Cmax,tot = 1–10 µM`** (typical acid-tetrazole `100–600 mg QD` dosing; `RG 12525` exceeded `CYP3A4 Ki=0.5 µM` in total plasma, `PMID:11269571`):

- **High PPB (`fu=0.001`, `RG 12525`-like):** `Cmax,u = 1–10 nM`. `Cmax,u/CysLT1 Ki(275 nM) = 0.004–0.036`; `Cmax,u/CYP3A4 Ki(500 nM) = 0.002–0.020` (matching zero midazolam AUC shift at `100–600 mg QD × 4d`: `110.6% [98.7–124.1]`, `98.4% [84.4–114.7]`; `PMID:11269571`). Achieving `Cmax,u >= 1× IC50` requires **15-PGDH `IC50 <= 1–10 nM`** (unproven).
- **Moderate PPB (`fu=0.01`, lower `XLogP 3.2` vs `4.7`):** `Cmax,u = 10–100 nM`. `Cmax,u/CysLT1 Ki = 0.036–0.36` (`3.5–27%` occupancy; `>50%` if `Cmax,tot>=27.5 µM` or on `8–18 nM` analogs). `Cmax,u/CYP3A4 Ki = 0.02–0.20` (reaches DDI trigger `>=0.1` at top end); requires **15-PGDH `IC50 <= 10–100 nM`**.

| Domain | `CHEMBL19136` Status | Evidence / Comparator | Mandatory Gate Assay |
| :--- | :--- | :--- | :--- |
| **FTO / IP** | CoM public domain | `US4839369`/`4874769`/`6635655` past term; `US7705041` ~2025 | Legal check: `USRE40558`, `KR100709498B1`, 2020–26 15-PGDH MoU |
| **15-PGDH / Lid Fit** | Untested (`0` rows) | Misses `SER138`/`TYR151`/`TYR217`; `SW033291 2.2 nM` | h15-PGDH LC-MS (`PGE2→15-keto-PGE2`, `±0.01%` Tween-20) + A549 PGE2 |
| **CysLT1 / 5-LOX / COX** | `Ki=275 nM`, in vivo | Analogs `7.3–18 nM`; `Wy-49,451` 5-LOX/COX | hCysLT1/2, 5-LOX, COX-1/2 (`IC50>10 µM`) |
| **PPAR / DILI** | Untested (`HIGH` risk) | `RG 7152` PBE (`7982537`); `RG 12525` hepatomeg./nephrotox (`8566477`) | PPARα/γ/δ TR-FRET, HepG2/PHH BSEP/mitotox, 14-d rodent liver wt |
| **UGT / CYP / PPB** | Untested (`HIGH` risk) | `RG 12525 UGT1A1/1A3` (`Km=16.6–21.1 µM`, `11181497`), `CYP3A4 0.5 µM` | HLM/HH (`±UDPGA`), `UGT1A1/1A3`, 5-CYP panel, dialysis `fu` |
| **AMES / hERG / QT** | Untested (`0` rows) | `LY-171883` hERG inact. (`11.7 µM`), `p53` `>=16.7 µM` | Mini-AMES (`±S9`), micronucleus, patch-clamp hERG (`>=30× Cmax,u`), Nav1.5/Cav1.2 |
| **Target Chronicity** | On-target aging risk | `HPGD` LoF → PHOAR1/COA/clubbing (`P15428`, `PMID:37591693`); CRC axis (`PMID:19946329`, `PMID:35288737`) | **Pulse/intermittent** only (cf. `MF-300` `NCT07921420`); GI adenoma check |
| **Interference / Chem.** | `Fsp3=0.11`, 4 rings | Quinoline fluorophore; benzylic ether; tetrazole azide hazard | DLS/detergent shift, NADH optical ctrl, GSH trapping, DSC/safety |

**Pulse vs Chronic & Go/No-Go:** Chronic daily dosing is **inappropriate** given `HPGD` PHOAR/CRC risk (though CysLT1 blockade dampens LTD4-driven Caco-2/CRC growth, `PMID:26216432`/`PMID:28410235`, this does not waive oncology vetting) plus class PPAR/hepatic/NP risks. **Hold optimization** unless LC-MS h15-PGDH gives `IC50<=100 nM` (path to `<=10 nM`), `PPARα/γ`, `CYP2C9/2C19/3A4`, and `UGT1A1` are `>10 µM`, AMES negative, hERG `>=30× Cmax,u`, and FTO clears active MoU patents.