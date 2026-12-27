<!-- task_key=deep_red_team:15pgdh_AI_PERI_07:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_AI_PERI_07` (Round 3)

**Verdict:** `DOWNGRADE_RISK` (Conditional synthesis; gate on Markush FTO + counter-screen)
**Target:** 15-PGDH / *HPGD* (`CHEMBL1293255`, UniProt `P15428`, 266 aa)
**Candidate:** `AI_PERI_07` — `4-((1-(1H-benzo[d][1,2,3]triazole-5-carbonyl)piperidin-4-yl)methyl)benzamide`
**SMILES:** `NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1`
**In Silico:** Consensus `-10.641 kcal/mol` | MD `STABLE_BINDER` (`RMSD 1.984 Å`, `md_interaction_kcal = null`) | Prior max Tanimoto `0.3108` | Task QED `0.7408`

> **Bottom Line:** Exact novelty holds (`PubChem CID:0` for `1H`/`2H` tautomers; `0` ChEMBL hits `>=70%` `1H`), and N-acylation abolishes the basic piperidine NR2B/M2/hERG motif. However, priority synthesis is **downgraded to `DOWNGRADE_RISK`** owing to: (1) **Markush FTO adjacency** to 2021–2026 bicyclic heteroaryl-carbonyl-piperidine 15-PGDH patents (`US-11345702-B1`, `WO-2024233550-A1`); (2) **potent off-target sub-scaffolds** at `50–54%` Tanimoto (**ATX `7.0 nM`**, **ACC2 `45 nM`**, **MAGL `912–965 nM`**); (3) **missed benzotriazole liabilities** (acidic N–H `pKa`, CYP heme ligation, `1H↔2H` tautomerism, UV interference, human biotransformation); (4) **missing `TYR151`/`SER138`/`PHE185`/`TYR217` lid-hinge contacts**; and (5) **chronic HPGD tumor-suppressor, PHOAR1, and preterm-labor liabilities**. *(Pre-fetched `PMID:26080731` is unrelated BRAF noise and excluded.)*

---

## 1. Structure & Physicochemical Audit

Exact formula/MW computed analytically (RDKit absent locally; `cLogP=2.15`, `QED=0.7408` are task-reported).

| Property | `AI_PERI_07` | `ALIZAPRIDE` (`CHEMBL290194`) | `SW033291` (`CHEMBL4061483`) | Note |
| :--- | :--- | :--- | :--- | :--- |
| Formula / MW | `C20H21N5O2` / `363.42` | `C16H21N5O2` / `315.38` | Thienopyridine sulfoxide | `27` heavy atoms; exact `363.1695` |
| `cLogP` / `ALogP` | `2.15` (task) | `1.35` | Lipophilic (sol. `0.3 µg/mL`) | Avoids `SW033291` PPB |
| `TPSA` (Ertl) | **`104.97 Å²`** | `83.14 Å²` | Lower | Restricts BBB; peripheral bias |
| `HBD` / Lip. `HBA` | `3` / `7` (`5N+2O`) | `2` / `5` | — | Ro5 OK; `3 HBD` → efflux risk |
| `pKa` / Charge | Acidic N–H (est. `~7.6–8.1`) | Basic pyrrolidine | Weak base | Parent btz `CHEMBL84963`: **`8.6`/`1.6`** (`CHEMBL2146377`) |
| RotBonds | `4` non-amide (`5` all) | `6` | — | Restrained bis-amide |

**`prior_reason` Audit:** Removing the basic piperidine eliminates the cationic NR2B/M2 motif, **but** the `5-C(=O)N` withdraws electrons from `1H-benzotriazole`, shifting acidic N–H `pKa` below `8.6` toward partial **anion at pH 7.4** (lower permeability, albumin binding risk, altered protonation in docking). Beyond standard `0 PAINS/0 Brenk`, non-PAINS flags include: (a) **triazole `N2/N3` heme ligation** (`PMID:42943727`; cf. `VOROZOLE` `CHEMBL224060` CYP19A1 `1.38–1.41 nM`, `CHEMBL1139479`/`1157768`); (b) **`1H↔2H` tautomerism**; (c) **UV absorbance** (~250–280 nm, risking NADH `340 nm` assay interference); (d) **primary benzamide hydrolysis** (amidase/CES → carboxylic acid); (e) **colloidal aggregation** (needs `0.01% Triton X-100` shift test).

---

## 2. Patent / FTO & Prior-Art Landscape

ChEMBL (`0` hits `>=70%`/`>=60%` `1H`; `1` hit `60.4%` `2H`: `CHEMBL4558800`) and PubChem (`CID:0` exact; `0` core substructure; only `2` charged `btz-CO-4-Me-pip` hits: `CID:91358085`, `91567770`) confirm exact-structure novelty. **DB Gap:** EuropePMC `SRC:PAT` stops ~2011 (legacy `EP1358868`, `FR2924931`, `WO2010077101`, `WO2010129712`); modern filings below come from ChEMBL docs and PubChem `PatentID` xrefs. **Commercial Markush FTO (CAS/Orbit/Derwent) is mandatory before scale-up.**

| IP Cluster | Verified Patents / Docs | Chemotype (Potency) | FTO Risk |
| :--- | :--- | :--- | :--- |
| **15-PGDH Gen 1** | `US-9789116-B2`, `US-9790233-B2`, `US-10301320-B2`, `US-10869871-B2`, `EP-2838533-B1`, `EP-3057973-B1`, `EP-3267995-B1`, `EP-3295940-B1`, `EP-3423067-B1`, `EP-4419658-A1` | Thieno`[2,3-b]`pyridine sulfoxides (`SW033291` `Ki 0.1 nM`, `SW209415` `Ki 0.06 nM`; `CID:3337839`, 183 xrefs) | **LOW** — distinct scaffold |
| **15-PGDH Gen 2** | **`US-11345702-B1`** (`CHEMBL5729136`, 129 cpds), `US-2022267325-A1`, `WO-2021151014-A1`, `WO-2022082009-A1` | `1-Aryl-indole/benzimidazole/pyrrolo[3,2-c]pyridine-CO-pip` (`CHEMBL5915247` `0.5 nM`, `CHEMBL5856725` `0.6 nM`, `CHEMBL5885217` `2.5 nM`, `CHEMBL5901364` `57.4 nM`) | **MOD–HIGH (Markush)** — btz is a 5,6-fused isostere, though N1 is H and aryl sits at pip **C4** |
| **15-PGDH Gen 3** | **`WO-2024233550-A1`**, `US-20240409557-A1`, `EP-4709481-A1`, `US-20260125398-A1` (`PMID:40104792`, `CHEMBL6115043`); `PMID:36322935` (`CHEMBL5214995`) | Picomolar 5,6/6,6-bicyclics (`CHEMBL6151495`/`6170291` `0.05 nM`); quinoxaline/naphthyl `(4,4-F2-)pip-CO` (`PDB 8CWL`, `9PFL`, `12YV`) | **MODERATE** — verify broad fused-bicyclic amide claims |
| **Off-Target: ATX** | **`US-10669268-B2`**, `EP-2900669-B1`, `EP-3590940-A1`, `AU-2013322838-A1` (`CID:73505216`, `73507141`) | `btz-5-CO` bicyclic amines (`CHEMBL5968286` **`IC50 7.0 nM`**; `PMID:35126098` `6 nM`) | **HIGH** — closest bioactive `btz-5-CO-N` motif |
| **Off-Target: ACC1/2** | **`US-8993586-B2`** (`CHEMBL3639239`) | `btz-5-CO` spiro-piperidines (`CHEMBL3699912` **ACC2 `45 nM`**, ACC1 `219 nM`) | **MODERATE** — shared headgroup |

---

## 3. ChEMBL Close-Analog Selectivity & Binding-Mode Audit

At `50–60%` (`24` hits) and exact sub-scaffolds (`btz-5-CO-pip`: `33`; `pip-4-Bn-benzamide`: `114`; `btz-CO-pip-Bn`: `1`), critical off-target flags appear:

| Compound | Match / Tanimoto | Target | Potency | Source | Liability |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL5968286`** | `53.73%` (`btz-5-CO-N`) | **ATX (ENPP2)** | **`IC50 7.0 nM`** | `US-10669268-B2` | LPA/fibrosis confounder |
| **`CHEMBL3699912`** | Exact `btz-5-CO-pip` | **ACC2 / ACC1** | **`45 / 219 nM`** | `US-8993586-B2` | Hepatic lipid/platelet risk |
| **`CHEMBL1089206`** | Exact `btz-5-CO-pip` | **ACC2 / ACC1** | `505 / 2,970 nM` | `CHEMBL1156941` | Confirms ACC motif |
| **`CHEMBL6150577`** | `50.00%` (indazole) | **MAGL (MGLL)** | **`912–965 nM`** | `PMID:39360636` | Disrupts 2-AG→AA→PGE2! |
| **`CHEMBL1259073`** | Exact `btz-5-CO-pip` | **5-HT1A** | `Ki 910 nM` | `PMID:20860381` | Basic amine present |
| **`CHEMBL49975`/`50618`/`50998`** | `pip-4-Bn-benzamide` | **M2** | `Ki 7–12 nM` | ChEMBL | Second basic pip; screen M1/M2 |
| **`CHEMBL4963028`** | Exact `btz-CO-pip-Bn` | *P. falciparum* | `9%` inh. | `CHEMBL4513216` | No human target data |
| **`CHEMBL4979500`** | `52.54%` (thiophene) | *P. falciparum* | `4%` inh. | MMV library | Same `4-(pip-4-yl-Me)benzamide` |
| **`CHEMBL224060`** (Vorozole) | `1H-btz` ref. | **CYP19A1** | **`1.38–1.41 nM`** | `CHEMBL1139479`/`1157768` | Heme ligation (`11B2 12 µM`) |
| **`CHEMBL290194`** (Alizapride) | `btz-5-CONH-R` | **D2 / MATE1,2-K** | `200 nM` / `FC>2` | `CHEMBL1124174`/`6182944` | `CLr=5.3/6.6` (`80%` renal) |

**Structural Gap:** Sub-nM 15-PGDH inhibitors (`PDB 8CVN`, `8CWL`, `9PFL`, `9PFM`, `12YV`; `PMID:36774348`, `PMID:43097690`) engage catalytic **`SER138`/`TYR151`** (`P15428`) and trap the dynamic lid via **`PHE185`/`TYR217` hinges**. `AI_PERI_07` contacts `LEU139, ALA140, MET143, GLN148, GLY184, ILE190, LEU191, ILE194, MET213, NAD301` — **none of `TYR151`, `SER138`, `PHE185`, or `TYR217`**. Per `PMID:42894262` (2026), even Boltz-2 misses up to `500×` potency shifts on novel 15-PGDH subpocket vectors; docking/MD cannot replace wet `IC50`/`Ki`.

---

## 4. PK Benchmarks, Free `Cmax,u` Math & Safety / Tox Liability

| Compound | `Ki`/`IC50` | `PPB` (`fu,p`) | `t1/2` | `Cmax` (Dose) | `Cmax,u` & Ratio | Margin / Note |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`SW033291`** (`CHEMBL4061483`) | `0.1`/`2.2 nM` | `99.98%` (`0.0002`, m) | `1.38 h` (m S9) | `1,500 nM` (`10 mg/kg IP`, m) | **`0.30 nM`** (`3.0× Ki`, `0.14× IC50`) | `Cp(3h)=260 nM` (`0.052 nM` free) |
| **`SW209415`** (`CHEMBL4070789`) | `0.06`/`1.3 nM` | `78.0%` (`0.22`, m) | `0.58 h` (m S9), **`>4 h` (h S9)** | `3,100 nM` (`10 mg/kg IP`, m) | **`682 nM`** (`11,367× Ki`, `525× IC50`) | `Cp(3h)<10 nM` (pulse); CYP `>10 µM`; **α2A `900 nM` (`1.3×`)** |
| **`ALIZAPRIDE`** (`CHEMBL290194`) | N/A | Polar ref. | `2.8 h` (h IV) | Ph.3 (`F=0.75`) | `Vdss 1.6 L/kg`, `CL 6.6 mL/min/kg` | `CLr 5.3` (`80%` renal); MATE |
| **`AI_PERI_07` Scen. A** | *est.* `10 nM` | *est.* `0.15` | TBD | `0.67 µM` (`0.24 µg/mL`) | **`100 nM`** (`10× IC50`) | Req. `hERG ≥3 µM`, off-t. `≥10 µM` |
| **`AI_PERI_07` Scen. B** | *est.* `100 nM` | *est.* `0.15` | TBD | `6.67 µM` (`2.42 µg/mL`) | **`1,000 nM`** (`10× IC50`) | Req. `hERG ≥30 µM`, **ATX/ACC2 `≥100 µM`** |
| **`AI_PERI_07` Scen. C** | *est.* `1 µM` | *est.* `0.15` | TBD | `66.7 µM` (`24.2 µg/mL`) | **`10 µM`** (`10× IC50`) | Req. `hERG ≥300 µM` — **untenable** |

*(If acidic benzotriazolate drops `fu,p` to `0.05`, required total `Cmax` triples to `2.0`/`20`/`200 µM`. `SW209415` 21-day `25 mg/kg IP BID` tox entries in `CHEMBL4049436` have null quantitative values in ChEMBL.)*

**Clinical & Class Safety (`AMES/hERG/DILI/QT`):**
- **Clinical Benchmark:** Epirium Bio's `MF-300` finished Ph.1 SAD/MAD/FE (`NCT07613684`, Dec 2024–Oct 2025; `PMC12762834`, `PMC11693172`) and plans Ph.2b sarcopenia **`NCT07921420`** (QD × 24 wk, `≥65 yr`), explicitly **excluding active/5-yr cancer, active/chronic colitis, severe liver disease, `eGFR<45`, cardiac arrhythmia/valve disease, and chronic COX-1/2 NSAIDs**.
- **Oncology / Genetics / Pregnancy:** *HPGD* is a **tumor suppressor** in **CRC** (`PMID:27522468`, `34465013`, `41465616`, `40958118`, `WO2010129712`), **ESCC** (`PMID:41039452`), and **gastric ICI resistance** (`PMID:43027797`). Biallelic LOF (**PHOAR1**: `PMID:35813463`, `39659384`, `37591693`) causes **digital clubbing, periostosis, pachydermia, hyperhidrosis**, and rare soft-tissue tumors (`PMID:31063976`). Placental `15-PGDH` tunes labor onset (`PMID:42275500`, *Science* 2026) → **preterm-labor contraindication**.
- **Chemotype Tox:** Parent `1H-benzotriazole` promotes **estrogen-mimetic / CTBP1-EMT invasion** in endometrial carcinoma cells (`PMID:29262396`) and yields `10` CYP/UGT/SULT human metabolites (`PMID:31204474`; cancer SAR `PMID:41599677`). `AI_PERI_07` lacks AMES, hERG, DILI, QT, and CYP data. **Pulse/short-`t1/2` dosing** (like `SW209415` transient 2× PGE2 boost) or **local delivery** (`PMID:42716128`, `42748895`) is mandatory over chronic 24/7 exposure for aging indications (`PMID:33303683`, `37820010`, `41308124`, `42228536`, `40397680`, `40608981`).

---

## 5. Gatekeeping De-Risking Plan

1. **Markush FTO:** Full claims chart for `US-11345702-B1`, `WO-2021151014-A1`, `WO-2022082009-A1`, `WO-2024233550-A1`/`EP-4709481-A1` + commercial CAS/Derwent search (2015–2026).
2. **Primary Assay (`Go ≤50 nM`):** Human `15-PGDH` `IC50`/`Ki` (`±0.01% Triton X-100`) by **LC-MS/MS PGE2→15-keto-PGE2** (avoid `340 nm` UV interference) + A549 IL-1β cellular PGE2 EC50.
3. **Counter-Screens:** **ATX**, **ACC1/2**, **MAGL**, SDR panel (`17β/11β-HSD`, `PTGR1/2`, `CBR1`), **CYP19A1** + `CYP1A2/2C9/2C19/2D6/3A4` (±TDI/type-II shift), **M1/M2**, **5-HT1A**, **D2**, **α2A**, **ERα/β**.
4. **ADME/Tox:** Measured **`pKa`**, `logD7.4`, `fu,p` (h/m), **h/m hepatocyte & S9 `t1/2`** (amide hydrolysis, N-glucuronidation, AO), **manual hERG** (`≥30× Cmax,u`), **Mini-AMES ±S9**, **MATE1/2-K/OAT/P-gp**, **3T3 NRU phototox**, and GI/periosteal/LFT tox prior to chronic dosing.