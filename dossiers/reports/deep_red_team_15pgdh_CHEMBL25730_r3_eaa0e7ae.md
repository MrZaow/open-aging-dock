<!-- task_key=deep_red_team:15pgdh_CHEMBL25730:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `15pgdh_CHEMBL25730` (Tier 6, Round 3)

**Verdict:** `DOWNGRADE_RISK` | **Target:** 15-PGDH (`HPGD`, `CHEMBL1293255`, UniProt `P15428`)
**ID:** `CHEMBL25730` (`CID 10021240`, `SCHEMBL7856718`, `BDBM50034468`, InChIKey `HADQVLLXWGMTEP-UHFFFAOYSA-N`)
**IUPAC:** `4-(benzylamino)-N-(3,4-dimethyl-1,2-oxazol-5-yl)benzenesulfonamide` (*N4-benzyl-sulfisoxazole*)
**SMILES:** `Cc1noc(NS(=O)(=O)c2ccc(NCc3ccccc3)cc2)c1C` | `C18H19N3O3S`, MW `357.44`, ALogP `3.70` (`XLogP 3.2`), TPSA `84.23 Å²` (`92.6` PubChem), QED `0.7025`, HBD/HBA `2/5`, RotB `6`, Ro5 `0` violations.

**Challenge to Round 2 (`PROMISING_NOVEL`):** Prior review framed `CHEMBL25730` as a naphthalene-free `STABLE_BINDER` (`-9.782 kcal/mol`, MD RMSD `2.821 Å`, `-35.94 kcal/mol`) that *"attenuates ET-1 off-target ~7-11x to weak 9,800 nM."* **This overlooks a decisive metabolic reversion / pro-toxin hazard**, expired CoM prior art, ChEMBL species misannotation, and unconfirmed qHTS analogs.

## 1. Executive Findings

1. **Metabolite Reversion Blind Spot (`N`-Debenzylation → Sulfisoxazole):** One CYP-mediated benzylic `N`-debenzylation converts `CHEMBL25730` into **sulfisoxazole** (`CHEMBL453`, `CID 5344`, Max Phase 4), which is **(a) INACTIVE on human 15-PGDH** (`AID 894`, 5/5 Inactive), **(b) 11.5–16.3× MORE potent at `ET_A`** (`IC50 = 600–850 nM` vs `9,800 nM`), and **(c) carries FDA-labeled fatal SJS/TEN, fulminant hepatic necrosis, agranulocytosis, and aplastic anemia warnings** (`DailyMed 60d1aea0-f106-4b20-8ef4-7a80e37f8a50`; `PMID: 31643703`).
2. **IP / FTO Erosion:** PubChem links `CID 10021240` to the 1994-priority Chan Ming Fai et al. endothelin family (`WO9427979`, `US5571821`, `EP0699191`, `EP0870764`, `EP1069114`, `AU691813B2`, `JP3135922B2`). Statutory 20-year CoM terms expired ~2014–2016 (no confirmed live CoM block), **but CoM novelty is destroyed**; post-2015 15-PGDH MoU estates still require counsel FTO clearance.
3. **Species Misannotation & Structural Gap:** Docking contacts (`ALA140`, `GLN148`, `GLY184`, `ILE190`, `ILE194`, `LEU139`, `LEU191`, `MET143`, `MET213`, `NAD302`) coherently engage the `P15428` substrate/NAD+ pocket (`Q148` substrate-binding, catalytic `Y151`, `S138–K155`; `PDB: 2GDZ`, `8CVN`, `8CWL`, `9PFL`, `9PFM`, `12YV`). Yet **zero 15-PGDH, human `ET_A`/`ET_B`, hERG, CYP, AMES, or PK data** exist for `CHEMBL25730`. Two `CHEMBL252` (human) rows (`CHEMBL877809`, `CHEMBL676568`) actually cite **rat VSM-A10 cells** and **rabbit carotid rings** (`PMID: 8308857`, `7731020`).

## 2. FTO, SAR, PK & Safety Liability Matrix

| Domain | Verified Evidence / IDs | Quantitative Metric / Status | Red-Team Verdict | Risk |
| :--- | :--- | :--- | :--- | :--- |
| **CoM Patents** | `WO9427979A1` (1994), `US5571821` (1996), `EP0699191A1` (1996), `EP0870764A1` (1998), `EP1069114A2` (2001), `AU691813B2`, `JP3135922B2` | 14 PubChem PatentID links (Chan et al., endothelin sulfonamides); 1994 priority → expired ~2014–2016 | No live CoM block found, **zero CoM novelty moat**; post-2015 15-PGDH MoU FTO open | **HIGH** |
| **Competitors** | `NCT07613684` (Ph1 done Oct 2025), `NCT07921420` (Ph2b, Jan 2027); `PMID: 26068857`, `36322935`, `36774348`, `41308124` | Epirium `MF-300` clinical; `CHEMBL1293255` top `IC50`: `CHEMBL6151495`/`6170291` at `0.05–0.30 nM` | Virtual hit with no `IC50` trails sub-nM / Ph2b benchmarks | **HIGH** |
| **Parent Assays** | `CHEMBL1127313` (`PMID: 8308857`), `CHEMBL1128709` (`PMID: 7731020`); `AID 66057`, `68661`, `66040`, `167576` | Rat `ET_A` `IC50 = 9,800 nM` (`pChEMBL 5.01`); rabbit `Kb / K Bapp = 100 µM` | **Human `ET_A`/`ET_B` & 15-PGDH untested**; 2 `CHEMBL252` rows mis-mapped | **MOD–HIGH** |
| **Close Analogs (`≥0.70`)** | `CHEMBL30078` (`CCNc1ccc(S(=O)(=O)Nc2onc(C)c2C)cc1`, sim `0.717`); `PMID: 7731020`, `7861414` | Rat `ET_A` `IC50 = 5,000 nM` (`pChEMBL 5.30`, 1.96× tighter); 0 safety/15-PGDH rows | Shrinking N4-substituent restores `ET_A` potency; no safety coverage | **HIGH** |
| **Metabolite (`CHEMBL453`)** | Sulfisoxazole (`CID 5344`, Ph4); `AID 894`, `68300`, `66057`, `66201`, `66341`, `2236778` | **15-PGDH (`AID 894`): Inactive (5/5)**. Human `ET_A` `850 nM`; rat `780–800 nM`; `ET_A` `600 nM` (`PMID: 39823808`); `ET_B` `24,000 nM` | **11.5–16.3× `ET_A` rebound** upon `N`-debenzylation; refutes Round 2 claim | **CRITICAL** |
| **Alerts / Physicochem** | ChEMBL alerts; `ALogP 3.70` vs `1.67` (`CHEMBL453`) | Parent: MLSMR `Hetero_hetero` (`alert_id 1064`). Metabolite: **Dundee `aniline`** + `Hetero_hetero` | `+2.0` ΔALogP raises aggregation/solubility & hERG risk; masked arylamine | **HIGH** |
| **AMES / hERG / DILI / QT** | `DailyMed 60d1aea0-f106-4b20-8ef4-7a80e37f8a50`; `PMID: 31643703`, `41344065`; `AID 1194`, `1259407`, `2202554`, `588834`, `1671200`, `2284432` | `CHEMBL453`: Ames/CCRIS Inactive, `hERG AC50 > 30 µM` (`CHEMBL5291721`). **Parent: ZERO data** | **FDA fatal class warnings:** SJS, TEN, hepatic necrosis, agranulocytosis, aplastic anemia; parent needs hERG/Ames ± S9 | **CRITICAL** |
| **PK / DDIs (Aging)** | `DailyMed 60d1aea0-f106-4b20-8ef4-7a80e37f8a50`; `HSDB CID 5344` | Parent: **0 trials/PK**. `CHEMBL453` 2 g PO: `Cmax 127–211 µg/mL` (`475–789 µM`), `fu≈0.15`, `t1/2 4.6–7.8 h` | Slower clearance in elderly (CrCl `37–68 mL/min`); displaces **MTX** (`−25%`), potentiates **warfarin** & **sulfonylureas** | **HIGH** |

## 3. Patent & FTO Search Scope

PubChem (`CID 10021240`, 13 sources incl. SureChEMBL/PATENTSCOPE) resolves to the single **1994-priority Chan et al.** endothelin-sulfonamide family (`WO9427979`, `US5571821`, `EP0699191`, `EP0870764`, `EP1069114`, `AU6964694A`/`AU691813B2`, `JP3135922B2`); related filings include `US6030991`, `US5514691`, `US5594021`. Statutory 20-year CoM protection expired ~2014–2016 (barring rare PTA), leaving zero CoM IP moat for `CHEMBL25730`. **Coverage caveat:** Google Patents HTML, EPO OPS, and FreePatentsOnline returned HTTP 503/403 here; EuropePMC `SRC:PAT` returned 18 legacy 15-PGDH filings (mainly L'Oréal hair patents, e.g. `EP1358868`, `US2008206320`, `US2008249117`), while post-2015 **sarcopenia/regeneration/OA** estates (Case Western / Stanford / Epirium `MF-300`) require paid/counsel claim-by-claim FTO review.

## 4. Close-Analog (`≥0.70`) & Extended (`0.50–0.58`) SAR / Artifacts

- **`≥0.70` Tanimoto (`n=2`):** Only `CHEMBL30078` (`N4-ethyl-sulfisoxazole`, sim `0.717`, MW `295.36`, ALogP `2.52`), rat `ET_A` `IC50 = 5,000 nM` (`pChEMBL 5.30`), 0 15-PGDH/safety data.
- **`0.50–0.58` Tanimoto on `CHEMBL1293255`:** Six sulfisoxazole-core analogs appear in primary fluorescent qHTS **`CHEMBL1614038` (`AID 894`)** — **0 confirmed in `CHEMBL1614125` (`AID 2429`, 82 cpds)**:

| ChEMBL ID | Sim | N4 Substituent | `AID 894` (nM) | Call | Total Rec | Note |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| `CHEMBL1604241` | `0.508` | 2,5-dimethylfuran-3-carboxamide (**amide**) | `3,162.3` | Inconcl. | 15 | Unconfirmed |
| `CHEMBL1492582` | `0.522` | N-acyl-thio-phenyltriazole (**amide**) | `4,466.8` | Active | 7 | Best primary; MW `484.6` |
| `CHEMBL3195697` | `0.516` | *p*-ethylbenzoyl-enaminone | `19,952.6` | Active | 26 | **Michael / NADH quencher** |
| `CHEMBL1585196` | `0.579` | benzoyl-enaminone | `22,387.2` | Inconcl. | 25 | **Michael / NADH quencher** |
| `CHEMBL1451429` | `0.500` | benzothiazole-2-thioacetamide (**amide**) | `28,183.8` | Active | 22 | Unconfirmed; ALogP `4.43` |
| `CHEMBL1609389` | `0.500` | 3-methoxybenzamide (**amide**) | `35,481.3` | Active | 7 | Weak primary hit |
| `CHEMBL453` | — | `-NH2` (sulfisoxazole) | Inactive | **Inact. (5/5)** | 931 | No 15-PGDH activity |

**Artifact & Curation Audit:** All 4 `"Active"` analogs are **N4-amides** (blocking debenzylation), two enaminones risk NADH fluorescence quenching/covalent artifacts (λex ~340 nm, λem ~460 nm), and none have A549 PGE2 cell confirmation (`CHEMBL1803826`). Note two database traps on `CHEMBL453`: `CYP2C19 = 6.3 nM` in ChEMBL reflects a single **Inconclusive** `AID 899` fit (`0.0063 µM`, `SID 11113344`; `AID 1671197` is `6/6` Inactive), and `AID 2284432` (Tox21 hERG) lists degenerate curve-fit `AC50` values on **Inactive** calls. `CYP2C9` qHTS (`AID 1645842`, `2284391`) is Inactive; `AID 1671198` is 4× Inactive / 2× Inconclusive (`63.16 µM`).

## 5. Free-Concentration Math (`Cmax,u` vs. `IC50` / Off-Target Margins)

- **Verified `SULFISOXAZOLE` (`CHEMBL453`, `MW 267.31`, `fu ≈ 0.15`, `DailyMed`):** Single 2 g PO → `Cmax = 127–211 µg/mL` (mean `169 µg/mL` = `632.2 µM` total; **`Cmax,u = 94.8 µM`**, range `71.3–118.4 µM`). At 500 mg QID → `Css,avg = 49.9–88.8 µg/mL` (mean `63.4 µg/mL` = `237.2 µM` total; **`Css,avg,u = 35.6 µM`**). Toxicity threshold `>200 µg/mL` (`748.2 µM` total / `112.2 µM` unbound). Thus clinical `Cmax,u / ET_A IC50` = **`111.5×`** (human `0.85 µM`, `AID 68300`), **`121.5×`** (`0.78 µM`), **`158.0×`** (`0.60 µM`, `AID 2236778`); `Css,avg,u` ratios = **`41.9–59.3×`**.
- **Sensitivity for `CHEMBL25730` (zero measured PK; illustrative `fu = 0.03`, `20%` molar `N`-debenzylation, target `Cmax,u = 4× IC50` for ~80% TE):**

| Assumed 15-PGDH `IC50` | Req. `Cmax,u` (nM) | `Cmax,tot` (`fu=0.03`, µM) | Parent `ET_A` Margin (`9,800 nM`) | Met. `Cmax,u` (20%, `fu=0.15`, nM) | Met. `ET_A` Margin (`850 nM`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`10 nM`** | `40` | `1.33` | `245.0×` | `40` | `21.2×` (pass) |
| **`100 nM`** | `400` | `13.33` | `24.5×` | `400` | **`2.1×` (FAIL)** |
| **`1,000 nM`** | `4,000` | `133.33` | `2.5×` | `4,000` | **`0.2×` (FAIL)** |
| **`3,162 nM`** *(AID 894 best)* | `12,648` | `421.60` | **`0.8×` (FAIL)** | `12,648` | **`0.1×` (FAIL)** |

Because `0.20 × 0.15 = 0.03`, **a ≥10× metabolite `ET_A` margin requires `15-PGDH IC50 ≤ 21 nM`** under these assumptions — unrealistic vs. unconfirmed `3.16–35.5 µM` analogs.

## 6. Dosing Feasibility & Mandatory Go/No-Go Counter-Screens

**Chronic daily dosing in older adults (`≥65 yr`, polypharmacy, declining eGFR) is currently NOT feasible:** idiosyncratic arylamine-sulfonamide SJS/TEN/DILI/agranulocytosis (`PMID: 31643703`, `41344065`), reduced renal clearance, warfarin/MTX/sulfonylurea DDIs, and **on-target `15-PGDH` tumor-suppressor caution** (`PMID: 41210682`; `NCT01465113`, `NCT01403103`) favor **pulsed or local/topical regimens** over lifetime systemic exposure.

**Required Gates:** (1) Recombinant `P15428` `IC50`/`Ki` **+0.01% Triton X-100 & LC-MS PGE2 readout** (non-fluorescent) + A549 cellular PGE2 (`IC50 ≤ 50 nM`); (2) HLM/RLM & hepatocyte stability ± GSH/KCN trapping quantifying **`N`-debenzylation → `CHEMBL453`** (`<5%` required) and hydroxylamine/nitroso adducts; (3) direct human `ET_A` (`P25101`), `ET_B` (`P24530`), `CYP2C9`/`2C19`/`3A4`/`2D6`, and carbonic anhydrase panel (`≥30–100×` margin); (4) **GLP Ames ± S9**, **manual patch-clamp `hERG`** (`IC50/Cmax,u ≥ 30×`), `BSEP`/hepatocyte DILI, kinetic solubility, and measured `fu`; (5) **Preferred pivot:** replace the `N4`-benzylaniline sulfisoxazole core with a metabolically stable, non-aniline scaffold offering clean CoM IP.