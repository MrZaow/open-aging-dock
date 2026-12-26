<!-- task_key=deep_red_team:15pgdh_CHEMBL3310767:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier — `15pgdh_CHEMBL3310767` (Round 2)

**Verdict:** `DOWNGRADE_RISK` (overturns Round 1 `PROMISING_NOVEL`)
**Target:** 15-PGDH [NAD+] (UniProt `P15428`, `CHEMBL1293255`, `PDB:2GDZ`)
**Candidate:** `CHEMBL3310767` (`15n` in `CHEMBL3351812`, `PMID:24961642`/`PMC4234308`)
**IUPAC:** 2-(phenoxymethyl)-N-(pyridin-4-ylmethyl)-4,5,6,7-tetrahydropyrazolo[1,5-a]pyridin-4-amine
**InChIKey:** `YIQPFUPYLOVAHI-UHFFFAOYSA-N` | `C20H22N4O` | MW 334.42 Da | `c1ccc(OCc2cc3n(n2)CCCC3NCc2ccncc2)cc1`
**Prior metrics:** Consensus -10.024 kcal/mol; MD `STABLE_BINDER` (RMSD 2.524 A, E_int -34.72 kcal/mol); Max Tanimoto 0.2027; QED 0.7497 (`ALogP` 3.48, `TPSA` 51.97 A^2, HBD 1, HBA 5, RTB 6, `Fsp3` 0.30 [6/20], 3 Ar rings).

## Executive Summary
Round 1 flagged `CHEMBL3310767` as "alert-free" with "~9x reduced mGlu5 off-target." Multi-source verification overturns that assessment via **six converging liabilities**:
1. **Series-terminating clearance:** `CHEMBL3310767` is **`15n`** (Turlington et al., *BMCL* 2014, `PMID:24961642`, `PMC4234308`), where *"metabolic instability proved to be an insurmountable issue"* / *"a fatal flaw"*. Closest amine **`15f`** (`CHEMBL3310759`, 0.88 Tanimoto) has `CL_HEP` = **68.1 rat / 18.8 hum mL/min/kg** (97.3% / 90.8% of `Q_H`); ketone **`12c`** (`CHEMBL3309851`) confirmed super-hepatic in vivo rat IV `CL_p` = **120 mL/min/kg** (1.71x `Q_H`).
2. **ChEMBL 100x curation bug:** ChEMBL records `CHEMBL3310759` `fu` = `0.0002` (hum) / `0.0003` (rat), a **100-fold error** vs `PMC4234308` (**0.02 hum / 0.03 rat**).
3. **CYP3A4 / DDI via regioisomer:** **`15m`** (`CHEMBL3310766`, **VU0464797**, 0.80 Tanimoto, 3-Py) inhibits **CYP3A4** in HLM and hepatocytes (`PMID:24003250`, `PMC3834130`); unhindered **4-Py** (`15n`) typically strengthens Type II heme-Fe3+ ligation.
4. **CNS-penetrant mGlu5 PAM + unvalidated target:** `15n` retains rat mGlu5 PAM **`EC50` = 2,573 nM (`GluMax` = 68 +/- 1.7%)** — only 4.1x weaker than **`15f`** (632 nM) and 9.6x vs aniline **`15e`** (269 nM) — with `CNS MPO` ~5.1/6.0. Zero 15-PGDH wet-lab data exist; docking misses catalytic `TYR151`/`LYS155`.
5. **Racemate + hERG:** C-4 is an unspecified stereocenter (`UHFFFAOYSA-N`). Basic `-NH-CH2-Py` + `ALogP` 3.48 + 3 Ar rings flags **hERG/QT** risk.
6. **FTO & tumor risk:** No CoM patent block (Vanderbilt US patents expired for unpaid fees), but **pending** Stanford/Epirium MoU claims cover aging/sarcopenia and biomarker dosing. Chronic 15-PGDH loss promotes colon cancer metastasis (`PMID:36288851`).

## 1. Patent / FTO & Prior-Art Table
`CHEMBL3310767` is public-domain prior art (2014 paper `CHEMBL3351812`; non-patent). No active CoM block was found, but broad MoU families create licensing exposure:

| Patent / Pub | Assignee | Scope / Overlap | Status / Dates | FTO |
| :--- | :--- | :--- | :--- | :--- |
| `US8901125B2` | Vanderbilt/Janssen | Bicyclic alkoxy pyrazole mGluR5 PAMs (lactam, not C-4 amine) | **Expired-Fee** (gr. 2014-12-02; lapsed 2023-01-09, eff. 2022-12-02) | Low |
| `US9029366B2` | Vanderbilt/Janssen (NIH 2016) | Tetrahydropyrazolo[1,5-a]pyrazine mGluR5 PAMs (ring-N `R7`) | **Expired-Fee** (gr. 2015-05-12; lapsed 2023-06-19, eff. 2023-05-12) | Low |
| `WO2013192347A1` | Vanderbilt/Janssen | Bicyclic pyrazole lactams (prio. 2012-06-20) | **Ceased** (PCT stage) | Low |
| `US9790233B2` / `WO2013158649A1` | Case Western/UTSW | Thieno[2,3-b]pyridine sulfoxides (**SW033291**) | **Active** (gr. 2017-10-17; fee paid 2025; exp. ~2033-04-16) | None (CoM) |
| `US11690847B2`, `US11718589B2`, `US12336982B2` | Case Western | 15-PGDH/SDR modulators & combos | **Active** (gr. 2023–2025; prio. 2016–2018) | Low-Mod |
| `WO2020252146A1` / `EP3982957A1` / US `17/616,966` | Stanford (Blau et al.) | **MoU:** *any* 15-PGDH inhibitor for aged muscle / sarcopenia / PGE2 | `EP3982957A1` **Pending** (prio. 2019-06-11; pub. 2022-04-20) | **HIGH (MoU)** |
| `WO2025042785A1` | Epirium Bio | **MoU:** *any* 15-PGDH inhibitor w/ `p75ECD`/`PGE-MUM` biomarkers | Pub. 2025-02-27 (prio. 2023-08-18; PCT/family `EP4761729A1`) | **MOD (MoU)** |
| `PMID:40104792` (`CHEMBL6115043`) | Rong & Liang, *ACS Med Chem Lett* 2025 | 5,6-/6,6-fused biaryl CF3-cyclobutanols (e.g., `CHEMBL6151495`, 0.05 nM) | Patent highlight (2025) | None (CoM) |

New CoM IP would require enantiopure resolution or scaffold redesign; verify regional counterparts (e.g., `EP2863920B1`) with counsel before IND work.

## 2. ChEMBL Close Analogs (>=0.70 Tanimoto) & Structural Alerts
**0/50** ChEMBL analogs down to **0.40 Tanimoto** carry `CHEMBL1293255` (15-PGDH) data. All **6 non-self >=0.70 analogs** derive from `CHEMBL3351812` (rat mGlu5 HEK293 PAM; no human mGlu5/mGlu1-8 on `15n`):

| ID (Cmpd) | Sim* | C-4 Group | ALogP | mGlu5 EC50 (nM) | pEC50/GluMax | DMPK / Safety (`PMC4234308` unless noted) |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL3310767` (`15n`)** | **1.00** | **`-NHCH2(4-Py)`** | **3.48** | **2,573** | **5.59 / 68%** | **Racemate; no 15-PGDH/ADME data** |
| `CHEMBL3310759` (`15f`) | 0.88 | `-NHCH2Ph` | 4.09 | 632 | 6.20 / 74% | `CL_HEP` **68.1 rat/18.8 hum**; `fu` **0.03/0.02** (ChEMBL err: 0.0003/0.0002) |
| `CHEMBL3310766` (`15m`, VU0464797) | 0.80 | `-NHCH2(3-Py)` | 3.48 | 2,840 | 5.55 / 59% | **CYP3A4 inhibitor** HLM/hepatocytes (`PMID:24003250`) |
| `CHEMBL3310764` (`15k`) | 0.80 | `-NHCH2(4-ClPh)` | 4.74 | 637 | 6.20 / 65% | High logP/PPB/hERG risk |
| `CHEMBL3310763` (`15j`) | 0.80 | `-NHCH2(4-FPh)` | 4.23 | 316 | 6.50 / 69% | 8.1x stronger mGlu5 PAM |
| `CHEMBL3310765` (`15l`) | 0.79 | `-NHCH2(4-OMePh)` | 4.10 | 290 | 6.54 / 60% | 8.9x stronger; O-demethylation |
| `CHEMBL3310762` (`15i`) | 0.74 | `-NHCH2(3-FPh)` | 4.23 | 275 | 6.56 / 75% | 9.4x stronger; high `GluMax` |
| `CHEMBL3310758` (`15e`) | 0.67 | `-NHPh` | 4.41 | 269 | 6.57 / 62% | Basis of "~9x" claim (`2573/269=9.57x`) |
| `CHEMBL3309848` (`11`, VU0462054) | <0.55 | `=O` | 2.44 | 129 | 6.89 / 66% | `CL_HEP` 46.1/15.2; `fu` 0.21/0.23; **CYP1A2 6.2 uM**; mGlu1-3,6-8 >10 uM |
| `CHEMBL3310738` (`12e`) | <0.55 | `=O`, a-diMe | 3.07 | 86 | 7.06 / 70% | `CL_HEP` 64.4/17.6; `fu` 0.07/0.10; **CYP1A2 7.3 uM** |
| `CHEMBL3309851` (`12c`) | <0.55 | `=O`, a-(4-FPh) | 3.97 | 35 | 7.45 / 66% | `CL_HEP` 61.6/16.0; **rat IV `CL_p`=120**; `fu` 0.032/0.008 |

*ChEMBL REST `/similarity/` (RDKit absent locally). Note `15h` (`CHEMBL3310761`, N-Me, 686 nM, sim 0.56) and `15g` (`CHEMBL3310760`, 3,618 nM, sim 0.59).

**Alerts & Assay Interference:** Zero classic PAINS (no nitro, Michael acceptor, epoxide, aniline, quinone, rhodanine, thiol), but **4 hidden med-chem liabilities**: (1) **4-pyridyl** Type II heme-Fe3+ ligation -> CYP3A4/DDI (mirrors **VU0464797**, `PMID:24003250`); (2) **heterobenzylic amine** *N*-dealkylation -> reactive **pyridine-4-carbaldehyde** (DILI/adduct risk); (3) **phenoxymethyl** *O*-dearylation/hydroxylation (key metabolic soft spot in `PMC4234308`); (4) **unspecified C-4 racemate**. Because 15-PGDH screening uses `NADH` fluorescence (~340/460 nm), confirm orthogonally by **LC-MS PGE2/15-keto-PGE2 turnover + 0.01% Triton X-100**.
**Binding site (`PDB:2GDZ`, `PMID:34641449`):** Contacts `SER138_A`, `GLN148_A`, `NAD302_A`, `PHE185_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET213_A` — omits canonical SDR catalytic residues **`TYR151`** and **`LYS155`**.

## 3. PK, Unbound `Cmax,u` Math & Safety Margin
**Verified benchmark — `SW033291` (`CHEMBL4061483`, `PMID:26068857`, `PMID:28398755`):** `Ki` = **0.1 nM**, `h15-PGDH IC50` = **2.2 nM** (A549 `EC50` ~75 nM; sol. 0.3 ug/mL; mouse S9 `t1/2` 1.38 h). Mouse CD1 (`10 mg/kg IP`): `Cmax` = **1,500 nM**, `Cp@3h` = **260 nM**, `AUC` = 1,383 ng*h/mL, `PPB` = **99.98% (`fu` = 0.0002)**.
- `Cmax,u = 1,500 x 0.0002 = 0.30 nM` (**3.0x `Ki`**, 0.14x `IC50`). `Cp,u@3h = 0.052 nM` (**0.52x `Ki`**), explaining `5 mg/kg IP BID` dosing.

**`CHEMBL3310767` series extraction (`Q_H` rat 70 / hum 20.7 mL/min/kg; `F_abs*F_g=1`):** **`15f`** `E_H,rat=0.97` (`F_max=3%`), `E_H,hum=0.91` (`F_max=9%`); **`11`** `E_H,rat=0.66` / `E_H,hum=0.73` (`F_max=34%/27%`); **`12c`** rat IV `CL_p=120` (1.71x `Q_H`, extrahepatic CL likely).

**Hypothetical peak coverage (`Cmax,u = 3 x IC50`) vs mGlu5 (`EC50` 2,573 nM, 68% GluMax):**

| Hyp. 15-PGDH `IC50` | Req. `Cmax,u` | Total `Cmax` (`fu=0.02`) | Total `Cmax` (err `0.0002`) | mGlu5 SI | Feasibility |
| :---: | :---: | :---: | :---: | :---: | :--- |
| 10 nM | 30 nM | 1.50 uM | 150 uM | 85.8x | Marginal only if low CL |
| 50 nM | 150 nM | 7.50 uM | 750 uM | 17.2x | **Unsafe:** CYP3A4/hERG |
| 100 nM | 300 nM | 15.0 uM | 1,500 uM | 8.6x | **Unachievable PO** (`F_max` ~9%) |
| 500 nM | 1,500 nM | 75.0 uM | 7,500 uM | 1.7x | **mGlu5 seizure/AE risk** |

**`CNS MPO` (Wager, sec. amine pKa ~8.0–8.5, `cLogD7.4` ~2.38–2.78):** **~5.07–5.12/6.0** -> high BBB exposure, making mGlu5 PAM activity a genuine CNS seizure/epileptiform hazard (`PMC4234308`).

## 4. Clinical Context, Safety Table & Counter-Screens
Clinical benchmark **MF-300** (Epirium Bio) completed Phase 1 SAD/MAD (**`NCT07613684`**; mild/mod AEs, no SAEs, QD PK, urinary PGE2 up / PGE-MUM down) and registered Phase 2b sarcopenia (**`NCT07921420`**, `NOT_YET_RECRUITING`, >=65 yr). Quinoxaline oral leads (`PMID:36322935`) validate oral 15-PGDH druggability across aging models: sarcopenia (`PMID:33303683`), HF (`PMID:39952309`), AD/TBI (`PMID:40397680`), PD (`PMID:42398271`), OA (`PMID:43176735`).

| Domain | Risk | Evidence | Required Gate |
| :--- | :---: | :--- | :--- |
| **Metabolic CL / PK** | **CRITICAL** | `15f` `CL_HEP` 68.1/18.8; `12c` `CL_p` 120 | HLM/RLM + hepatocytes + MetID |
| **CYP3A4 / DDI** | **HIGH** | 4-Py heme ligand; VU0464797 inhibits CYP3A4 (`PMID:24003250`); `11`/`12e` CYP1A2 6.2–7.3 uM | 5-CYP IC50 + TDI (MDZ) |
| **hERG / QT** | **HIGH** | Basic `-NHCH2Py` + `ALogP` 3.48 + 3 Ar rings | Manual patch-clamp (`SI>=30x`), Nav/Cav |
| **mGlu5 CNS** | **HIGH** | Rat `EC50` 2,573 nM (`68% GluMax`), `CNS MPO` ~5.1 | h/r mGlu5 + mGlu1-8 (`>10 uM`) |
| **DILI / Reactive** | **MOD-HIGH** | Aldehyde (`Py-4-CHO`) + phenoxy oxidation | GSH/KCN trap, PHH tox, BSEP |
| **AMES / Genotox** | **LOW-MOD** | No nitro/epoxide/aniline alerts | Mini-Ames (+/-S9) + micronucleus |
| **Chronic Tumor Risk** | **HIGH** | SW033291 drove EMT & **colon liver metastasis** (`PMID:36288851`) | **Pulse dosing**; screen CRC |
| **Target Validation** | **NONE** | 0 wet-lab hits (sim >=0.40); misses `TYR151`/`LYS155` | LC-MS `h15-PGDH`, SDR panel, A549 PGE2, (R)/(S) split |

## Final Recommendation
**`DOWNGRADE_RISK` — Do not advance as-is.** Restrict to a low-cost orthogonal LC-MS `h15-PGDH` IC50 on separated `(R)`/`(S)` enantiomers (+detergent). Only redesign if `IC50 <= 100 nM`: replace 4-Py (CYP3A4/hERG), block phenoxymethyl oxidation, abolish mGlu5 PAM, and enforce intermittent dosing against PGE2-driven carcinogenesis (`PMID:36288851`).