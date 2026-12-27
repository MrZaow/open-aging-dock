<!-- task_key=deep_red_team:15pgdh_CHEMBL16303:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL16303` (r3)

**Verdict: `DOWNGRADE_RISK`** | **Target:** 15-PGDH (`CHEMBL1293255`, UniProt `P15428`) | **Candidate:** `CHEMBL16303` (`CID 44270821`, `SXLQOFYKBAOYAZ-UHFFFAOYSA-N`) | **SMILES:** `O=C(O)C1CC2CC(c3ccc(-c4nn[nH]n4)cc3)CCC2CN1` (`C17H21N5O2`, MW `327.39`, `ALogP 1.81`, `XLogP 0`, `TPSA 103.8 Å²`, `QED 0.79`)

## 1. Executive Verdict & Critical Prior-Round Error

`CHEMBL16303` is **downgraded from `PROMISING_NOVEL` to `DOWNGRADE_RISK`**.

1. **False-negative PubChem audit (`8/45` Active, NOT `0/45`):** `CID 44270821` shows **8 `Active` / 37 `Unspecified` rows** across 4 assays (`AID 31581`, `144976`, `181522`, `181524`); all 8 active rows are rat brain `[3H]AMPA` displacement (`GRIA1–4`: `P19490–P19493`).
2. **Stereochemical collapse hides a `1.3 μM` AMPA antagonist:** The flat 4-chiral-center SMILES (16 stereoisomers) collapses 3 records from `CHEMBL1129921` (Bleisch TJ et al., *Bioorg Med Chem Lett* 1997;7(9):1161–1166, DOI `10.1016/S0960-894X(97)00185-6`, cited 25× in OpenAlex). Eutomer `(-)-2` inhibits `[3H]AMPA` at **`IC50 = 1.3 μM`** (`pChEMBL 5.89`), ~43× stronger than `(+)-2` (`55.4 μM`).
3. **Zero 15-PGDH validation:** `0` ChEMBL records for `CHEMBL16303` (and **0/74** analogs ≥0.40 Tanimoto) vs `CHEMBL1293255`. Docking (`-10.122 kcal/mol`) and MD (`-27.43 kcal/mol`, RMSD `2.803 Å`) are unverified.
4. **Class clinical toxicity:** `Tezampanel` and `LY545694` show dose-limiting dizziness, nausea, vomiting, tremor, gait disturbance, muscular weakness, confusion, encephalopathy, hazy vision, sedation, and an ALT/AST SAE (`NCT00790790`, `NCT00785577`, `PMID:11014414`, `24631589`).
5. **No CoM IP; moderate use-patent FTO risk:** Exact 1997 prior art (core Lilly filings >20 yr old); not a CoM `PATENT_BLOCK`, but zero CoM exclusivity and needs counsel clearance on post-2015 15-PGDH use claims.

## 2. Patent / FTO & Prior Art

*(Web search returned HTTP 429; patents verified via EuropePMC `SRC:PAT` and ChEMBL v36 `src_id=37`. Filing/PTE/SPC/continuation status requires IP counsel.)*

- **Prior art:** Disclosed verbatim as compound `2` (`(+/-)-2`, `(-)-2`, `(+)-2`) in Bleisch 1997 (`CHEMBL1129921`, DOI `10.1016/S0960-894X(97)00185-6`); zero new CoM patentability (only narrow isomer/salt/analog IP). PubChem lists `0` patent xrefs for `CID 44270821`.
- **Legacy Lilly scaffold patents (largely expired):** `EP0590789` (1993-08-25), `WO0102367`/`US6486175`/`EP1208087` (2000–2002, diester prodrugs), `EP1351689` (2003, 6-PhNH-decahydroisoquinoline-3-COOH w/ tetrazole), `WO03082856` (2003), `WO03091243`/`US7247644`/`EP1511741` (2003–2007).
- **15-PGDH landscape:** EuropePMC `SRC:PAT` shows **0 hits** linking `decahydroisoquinoline` + `15-PGDH`. ChEMBL v36 lists 5 orthogonal US 15-PGDH patents (`US-9789116-B2`, `US-9790233-B2`, `US-10301320-B2`, `US-10869871-B2`, `US-11345702-B1`; 2017–2022), plus `US2010284989`/`WO2010129712` (colon cancer) and L'Oréal hair/skin tetrazole 15-PGDH patents (`FR2838641`, `FR2846230`, `EP1358868`, `US7705041`, 2003–2010). Broad aging/sarcopenia **method-of-use** claims (cf. Epirium `MF-300`, `NCT07613684`, `NCT07921420`, `PMC12762834`) remain an FTO gate.

## 3. ChEMBL Close-Analog Selectivity & SAR

**Collapsed `CHEMBL16303` stereoisomers (`CHEMBL1129921`; rat brain):**

| Record | Isomer | `[3H]AMPA` (`CHEMBL644177`) | AMPA Slice (`CHEMBL783636`) | NMDA Bind (`CHEMBL749992`) | NMDA Slice (`CHEMBL783638`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `18859` | **`(-)-2`** | **`1.3 μM`** (`pChEMBL 5.89`) | **`13.4 μM`** (`pChEMBL 4.87`) | `>100 μM` | `>100 μM` |
| `18856` | `(+/-)-2` | `3.2 μM` (`pChEMBL 5.50`) | `14.9 μM` (`pChEMBL 4.83`) | `98.0 μM` (`pChEMBL 4.01`) | `>100 μM` |
| `18874` | `(+)-2` | `55.4 μM` (`pChEMBL 4.26`) | `58.7 μM` (`pChEMBL 4.23`) | `>100 μM` | `>100 μM` |

*(PubChem connectivity siblings `CID 9905454`, `10314368`: 0 assays/SIDs.)*

**Analogs (≥0.70 & key neighbors; 0/74 ≥0.40 hit `CHEMBL1293255`):**

| ChEMBL ID | Tan. | Change | iGluR Activity |
| :--- | :---: | :--- | :--- |
| **`CHEMBL280498`** | **0.778** | *meta*-Ph (chiral) | `[3H]AMPA` `66.9 μM` (`pChEMBL 4.17`), NMDA `>100 μM` |
| `CHEMBL417625` | 0.696 | `-CH2-` linker | AMPA & NMDA `>100 μM` |
| `CHEMBL16261` | 0.684 | 3-thienyl | AMPA `4.3 μM`, slice `27.3 μM`, NMDA slice `75.4 μM` |
| `CHEMBL16944` | 0.679 | *ortho*-Ph | AMPA `>100 μM`, **NMDA `6.4 μM`** (`pChEMBL 5.19`) |
| `CHEMBL17098` | 0.667 | 2,5-thienyl | AMPA `4.3 μM`, NMDA `20.1 μM` |
| `CHEMBL16360` | 0.660 | *para*-COOH | AMPA `6.1 μM`, slice `15.0 μM` |
| `CHEMBL16342` | 0.655 | 2,3-thienyl | AMPA `>100 μM`, NMDA `11.0 μM` |
| `CHEMBL14935` (`TEZAMPANEL`) | 0.508 | Ethylene (Ph2) | Competitive AMPA/`GluK1` (`PMID:8667365`, `16690725`) |
| `CHEMBL3088070` | 0.400 | Aryloxy-*p*-Cl-Ph-tetrazole | **`GluA2 Ki = 3.0 nM`** (`pChEMBL 8.52`) |
| `CHEMBL3088054` (`LY545694·HCl`) | <0.40 | *o*-Cl-*m*-tetrazolylphenoxy | **`hGluK1 Ki = 200 nM`**, `GluA2 30 μM` |

**Untested gap:** No **`hGluK1` (`GRIK1`)** data exist for `CHEMBL16303` despite sub-μM `GluK1` affinity in `LY545694` (`PMID:24140446`) and `LY382884` (`PMID:17418283`). Benchmark `SW033291` (`CHEMBL4061483`) is orthogonal (`Ki=0.1 nM`, `IC50=2.2 nM`, `ALogP 6.18`, `MW 412.61`, `CHEMBL4049436`, `PMID:28398755`).

## 4. Structural Alerts & Assay Interference

*(Manual audit; `rdkit` unavailable.)* **PAINS/electrophiles:** `0` classical flags (no Michael acceptor, aldehyde, quinone, nitro, aniline, catechol, rhodanine). **Chemistry flags:** 5-aryl-1H-tetrazole poses azide/energetic scale-up hazard (DSC required) and minor N-glucuronidation; α-amino C3-`COOH` reduces (not eliminates) acyl-glucuronide risk. **Assay artifacts:** At pH 7.4, `[COO−, tetrazolate−, NH2+]` can mimic PGE₂/NAD⁺ anions (**20/1,000** `CHEMBL1293255` qHTS records in `CHEMBL1201862` are weak `0.71–40 μM` tetrazoles). Biaryl UV absorbance risks NADH fluorescence interference (`340/485 nm`, `US-11345702-B1`) — confirm via **LC-MS/MS (PGE₂→15-keto-PGE₂)** or **`[15-³H]-PGE₂`**. Aggregation risk is low (`XLogP 0`, tri-ionic); confirm `0.01%` Tween-20 stability. Contact residues (`SER138`, `GLN148`, `TYR151`, `GLY184`, `PHE185`, `NAD302`) match `P15428` (`PDB:2GDZ`, `8CVN`, `9PFL`, `PMID:34641449`), but electrostatics can inflate docking/MD scores.

## 5. PK Speciation, `Cmax,u` Math & Safety

**Ionization, PK & BBB:** Class pKa estimates (α-COOH `~2.2`, 5-aryl-1H-tetrazole `~4.6`, cyclic amine `~9.3`) give at pH 7.4: `f(COO−)=1.000`, `f(tet−)=0.9984`, `f(NH2+)=0.9876`, **net charge `−1.01`** (**`98.6%` tri-ionic `−1`**, `0.16%` net-0 zwitterion). Expect strongly negative `logD7.4` (`<<0`), poor passive permeability, and **OAT1/3, MRP2/4, BCRP** transport dependence. `LY545694·HCl` free acid showed rat **`F = 42%`** (`Cp=1,020 ng/mL=2.70 μM` freebase, MW `377.8`, 1 h post `5 mg/kg` po, `CHEMBL3085631`), yet Lilly used ester prodrugs (`LY545694 etibutil`/`CHEMBL2107328`, `NGX426`, `US6486175`, `PMID:23110368`). **`Tezampanel` (`TPSA 104 Å²`, `XLogP −0.8`) crosses the BBB** (`PMID:23042954`, `15821949`) — **do NOT assume peripheral restriction.** `0` SIDs/CAS flags custom synthesis.

**Free-concentration margins (`CHEMBL16303` vs `(-)-2` AMPA `1.3 μM` / slice `13.4 μM`; illustrative `fu=0.50`):**
Ref. `SW033291`: `Ki=0.1 nM`, `PPB=99.98%` (`fu=0.0002`), mouse `Cmax=1,500 nM` → **`Cmax,u=0.30 nM` (`3.0× Ki`)** (`CHEMBL4049436`).

| `15-PGDH IC50` | `Cmax,u` (`10×`) | vs AMPA `1.3 μM` | vs Slice `13.4 μM` | Total `Cmax` (`fu=0.50`) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :--- |
| `1 nM` | `10 nM` | `130×` | `1,340×` | `20 nM` (`6.5 ng/mL`) | Viable if `GluK1` clean |
| `10 nM` | `100 nM` | `13×` | `134×` | `200 nM` (`65 ng/mL`) | Borderline |
| `100 nM` | `1,000 nM` | `1.3×` | `13.4×` | `2,000 nM` (`655 ng/mL`) | **Unacceptable** |
| `500 nM` | `5,000 nM` | `0.26×` | `2.7×` | `10 μM` (`3.27 μg/mL`) | **Severe CNS risk** |
| `1,000 nM` | `10,000 nM` | `0.13×` | `1.3×` | `20 μM` (`6.55 μg/mL`) | **Fail** |

**Clinical analog AEs:**
- **`LY545694` Ph2 (`NCT00790790` OA, `NCT00785577` DPNP, 5 wk BID; `PMID:24631589`):** No efficacy; higher AE dropouts (`P<0.001`); MTMD **`25 mg BID`** (`PMID:24486883`). AEs: **nausea** `35%` (17/48 OA, 105 mg) vs `8%` (4/49) pbo, `26–31%` DPNP vs `12%`; **vomiting** `23%` (11/48 OA) vs `4%`, `14–24%` DPNP vs `4%`; **dizziness** `10–13%` OA vs `0%`, `11–16%` DPNP vs `2%`; **tremor** `8%` OA, `15–20%` DPNP vs `0%`; **gait disturbance** `6%` (3/47); **muscular weakness** `6%` (3/49, 3/47 vs `0%`). **SAEs:** **encephalopathy** (`1/48`, OA), **confusional state** (`1/48` OA, `1/49` DPNP), **ALT & AST abnormal** (`1/47` each, 105 mg DPNP — **DILI flag**), MI (`1/47` washout), severe dizziness/vomiting (`1/43` each).
- **`Tezampanel`:** IV `1.2 mg/kg` caused **hazy vision (`20%`) & sedation (`15%`)** (`PMID:11014414`); migraine POC (`PMID:15196302`) `15%` AEs vs `31%` pbo; Ph1 opioid withdrawal (`NCT06538558`).
- **On-target `15-PGDH` & AMES/hERG/DILI:** `HPGD` loss causes **PHO, cranioosteoarthropathy, digital clubbing, PDA** (`P15428`, `PMID:40140750`); CRC tumor suppressor (`PMID:27522468`, `41465616`), though `(+)-SW209415` lacked xenograft growth (`PMID:29472361`). Prefer **pulse/local dosing** (`PMID:42748895`, `41308124`). `CHEMBL16303` AMES/hERG/QT/DILI are **all untested (`0` records)**; net `−1` charge lowers hERG risk, yet hERG, Ames (±S9), and hepatocyte DILI are mandatory.

## 6. FTO & Liability Table

| Domain | Severity | Evidence | Mitigation / Gate |
| :--- | :---: | :--- | :--- |
| **FTO / CoM** | **No CoM / Mod** | 1997 prior art (`CHEMBL1129921`); expired Lilly filings; active 15-PGDH patents (`US-9790233-B2`, `US-11345702-B1`) | Counsel FTO on aging use claims; redesign CoM |
| **15-PGDH Data** | **CRITICAL** | `0` records (`0/74` analogs ≥0.40) | LC-MS/MS / `[3H]-PGE2` `IC50`/`Ki` vs `SW033291` |
| **Round-2 Error** | **HIGH** | `8/45` Active (`AID 31581`), NOT `0/45` | Fix parser; enforce stereochemistry |
| **CNS Off-Targets** | **HIGH** | `(-)-2` AMPA `1.3 μM`; `CHEMBL16944` NMDA `6.4 μM`; `LY545694` `GluK1 200 nM`; `CHEMBL3088070` `GluA2 3.0 nM` | `hGluA1–4`/`GluK1`/`NMDA` panel; `>100×` margin |
| **Clinical/DILI** | **HIGH** | `LY545694` GI/CNS/tremor/weakness, encephalopathy, ALT/AST SAE; tezampanel hazy vision `20%` | Ames, hERG, hepatocytes, Irwin/rotarod |
| **PK/BBB/Supply** | **MOD–HIGH** | `98.6%` `−1` tri-ion; `OAT/MRP`; BBB analog (`TPSA 104`); `0` SIDs/CAS | Chiral prep, `logD7.4`, OAT/MDCK, PK/`Kp,uu` |
| **Assay/Chem** | **MODERATE** | `PAINS 0`; `340/485 nm` & dianion risk; tetrazole hazard | LC-MS/MS, `0.01%` Tween-20, DSC |
| **Target Class** | **MODERATE** | `HPGD`→PHO/PDA; CRC suppressor | Pulse dosing; GI neoplasia exclusion |

## 7. Go / No-Go Gates

**Do NOT advance `CHEMBL16303` as-is.** Optional Tier-0 kill gate (<4 wk): (1) synthesize pure **`(-)-2` & `(+)-2`** (check if AMPA-weak `(+)-2` flips selectivity); (2) orthogonal **LC-MS/MS `15-PGDH IC50`** (**kill if `>10 nM`** unless `(+)-2` is selective); (3) screen **`hGluA1/2`, `hGluK1`, `hNMDA`**, `Ames`, `hERG`, hepatocytes, `OAT1/3`. Otherwise prioritize non-glutamatergic 15-PGDH scaffolds with clean CoM IP.