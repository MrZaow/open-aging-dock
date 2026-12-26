<!-- task_key=deep_red_team:15pgdh_BROAD_03431:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier (r3): Picotamide vs. Human 15-PGDH

**Candidate:** `BROAD_03431` / Picotamide (`CHEMBL1257015`; hydrate `CHEMBL1317747`; `DB13327`; ATC `B01AC03`; UNII `654G2VCI4Q`; `G 137`)  
**SMILES:** `COc1ccc(C(=O)NCc2cccnc2)cc1C(=O)NCc1cccnc1` (`C21H20N4O3`, `KYWCWBXGRWWINE-UHFFFAOYSA-N`)  
**Target:** 15-PGDH / *HPGD* (`CHEMBL1293255`; `UniProt: P15428`, 266 aa; PDBs `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`)  
**Docking:** `-9.861 kcal/mol` | **Verdict:** **`DOWNGRADE_RISK`** | **Regimen:** **`INTERMITTENT_PULSE_ONLY` (conditional)**

## 1. Executive Summary & Novelty Audit

Picotamide is a launched (Italy-only, Rx *Plactidil* 300 mg) dual `TXA2` synthase (`TBXAS1`, `CHEMBL1835`) inhibitor and `TXA2` receptor (`TBXA2R`/TP, `CHEMBL2069`) antagonist. It exhibits **high novelty** against `15-PGDH` but **zero experimental target evidence**, an **active `CYP3A4` DDI flag**, **on-target antiplatelet/bleeding pharmacology at clinical `fCmax`**, and a **critical `PGE2`-shunting assay confounder**. CoM patent `US3973026` (1976) expired decades ago, but broad `15-PGDH` MoU aging patents require FTO review.

- **PubMed/ChEMBL Novelty:** `0` PubMed hits linking picotamide to `15-PGDH`/`HPGD`; `0` ChEMBL records for `CHEMBL1257015` (or any analog ≥0.70 Tanimoto) on `CHEMBL1293255` (`26,086` records). Two EuropePMC reviews (`PMID:35068281`, `PMID:22500225`) mention both concepts separately.
- **Benchmarks:** Validated `15-PGDH` leads are sub-nM: `SW033291` (`CHEMBL4061483`; `Ki = 0.1 nM`, `IC50 = 1.23–2.53 nM`; `PMID:26068857`, `PMID:28398755`, `PMID:36322935`), aging/sarcopenia validation (`PMID:33303683`), and 2025 bicyclics (`CHEMBL6151495`/`6170291`; cell `IC50 = 0.05 nM`, enz. `0.22–0.30 nM`; `PMID:40104792`).
- **Assay Confounder (`PMID:2552606`):** Blocking `TXA2` synthase (`IC50 = 150 µM`, platelets) shunts `PGH2` toward **`PGE2` and `PGI2`**. Elevated `PGE2` in A549 cellular `15-PGDH` assays **cannot** prove direct `15-PGDH` engagement; cell-free enzymatic + biophysical assays are mandatory.

## 2. Physicochemical Properties, PK & Free-Concentration Math

| Parameter | Value / Estimate | Source | Translational Note |
| :--- | :--- | :--- | :--- |
| MW / Formula | `376.42` (`C21H20N4O3`); hydrate `394.43` | `CHEMBL1257015`/`1317747` | Ro5 violations `0`; `QED = 0.66` |
| `ALogP` / Exp. `LogD7.4` | `2.35` / **`1.23`** | ChEMBL / `CHEMBL3301363` (AZ) | Balanced hydrophilicity |
| `TPSA`/`HBD`/`HBA`/`RTB` | `93.21 Å²` / `2` / `5` / `7` (3 arom. rings) | `CHEMBL1257015` | `TPSA > 90`: marginal/low BBB (periphery > CNS) |
| Clinical Oral Dose | Load `900–1,200 mg/d`; maint. `300–600 mg/d` | AIFA SmPC; `PMID:8491012`/`15474700` | High pill burden (`300 mg` BID–TID) |
| Oral `%F` / `Tmax` / `t1/2` | `Tmax ~1 h`, urinary excretion >3 h, no accumulation; *in silico* BA ~50% | AIFA SmPC; DrugCentral (*unverified*) | **Gap:** No open PubMed human `%F`, `t1/2`, or AUC/PPB table |
| **Human `fCmax` (`Cmax,u`)** | **`1.288 µM` (`1,288 nM`)** | `CHEMBL3540575` (`PMID:21965623`) | Curated experimental margin anchor |
| Delivery / Bioanalysis | IR tablet; HPLC LOD `0.005 µg/mL` | `PMID:1400771`, AIFA SmPC | No liposomal/phytosome reformulation needed |
| `[I]gut` (300 / 600 mg) | `3,188 µM` / `6,376 µM` (250 mL) | Dose / `(MW × 0.25 L)` | Drives intestinal `CYP3A4` DDI risk |

**Free-Concentration & Occupancy Math (`Cmax,u = 1.288 µM`):**
- **Docking `Kd` Ceiling (unvalidated):** `ΔG = RT ln(Kd)` maps `-9.861 kcal/mol` to `59.1 nM` (`298.15 K`) or `112.6 nM` (`310.15 K`); typical docking RMSE (`2–3 kcal/mol`, `30–160×`) prevents quantitative reliance.
- **Required `15-PGDH` Potency:** At `fCmax = 1.288 µM`, 50% / 90% / 95% occupancy requires `IC50,u ≤ 1,288 nM` / **`≤ 143 nM`** / **`≤ 68 nM`**.
- **Primary Target (`TBXA2R`):** `[3H]-picotamide` `KD = 325 nM` (`PMID:8032666`); radioligand `Ki = 1,472 ± 321 nM` (`[125I]PTA-OH`) / `1,648 ± 431 nM` (`[3H]U46619`; `PMID:2532145`). Thus **`fCmax/KD = 3.96×`** and **`fCmax/Ki = 0.78–0.88×`** (constitutive TP blockade). Novartis SPA `CHEMBL5291889` (`>30 µM`) reflects slow-onset, washout-resistant membrane binding (`PMID:9058495`).
- **`CYP3A4` Static DDI (FDA 2020 Basic Model):** NCATS qHTS hits `CYP3A4` (**Active**, `AC50 = 3.162 µM`; `CHEMBL1613886`/`1741324`). Setting `Ki = 1.58 µM` (`AC50/2`) to `3.16 µM` gives **`R1 = 1 + fCmax/Ki = 1.41–1.81`** (≫ `1.02`) and **`[I]gut/Ki (300 mg) = 1,008–2,016`** (≫ `11`). Caveat: `300 mg TID × 10 d` did not alter warfarin INR (`n=10`, `PMID:2151435`, mainly `CYP2C9`); dedicated midazolam/`CYP3A4` TDI testing is required.

## 3. ChEMBL Close-Analog Selectivity & SAR (`Tanimoto ≥ 0.70`)

| ChEMBL ID | Sim. | Phase | Structural Delta vs. Picotamide | `15-PGDH` | Key ChEMBL Bioactivities |
| :--- | :---: | :---: | :--- | :---: | :--- |
| `CHEMBL1257015` | `1.00` | `4.0` | Parent (anhydrous) | Not tested | `CYP3A4 3.16 µM` (Active); `BLM 2.8 nM` (Inconc.); `hERG >30 µM`; `hBSEP 441 µM`; rat PRP `760 nM` |
| `CHEMBL1317747` | `1.00` | — | Monohydrate | Not tested | `CYP3A4 3.16 µM` (Active); `CYP1A2 10 µM` (Inconc.); `L3MBTL1 6.31 µM` (Inconc.) |
| `CHEMBL1446220` | `0.82` | — | 2,4-diOMe mono-picolylamide | Not tested | `ALDH1A1 25.1 µM` (Active); `USP2a 25.1 µM` (Inconc.) |
| `CHEMBL1723277` | `0.77` | — | 5-Br-2-OMe mono-picolylamide | Not tested | `NRF2 184 nM` / `HCV 12.6 µM` (Inconc.); `p53`/`BAZ2B` inactive |
| `CHEMBL1710858` | `0.77` | — | 3-Br-4-OMe mono-picolylamide | Not tested | `HepG2` inactive (`7.9 µM`); `PLK1 26.7 µM` (Inconc.) |
| `CHEMBL1354086` | `0.76` | — | 2,4,5-triOMe mono-picolylamide | Not tested | **`RECQ1 562 nM` (Inconc., AID 594)**—matches helicase artifact pattern |
| `CHEMBL2158388` | `0.73` | — | **Bis-benzyl** isophthalamide (no N) | Not tested | Rat PRP `IC50 = 580 nM` (`PMID:23010272`)—**stronger, no pyridine heme-binder** |
| `CHEMBL1346980` | `0.70` | — | 2,4-diOMe anthranilamide-picolyl | Not tested | `EHMT2 70.8 µM` (Active); `ATXN2 100 nM` (Inconc.) |

No analog has `15-PGDH` data. **`CHEMBL2158388`** removes both 3-picolyl rings (shedding Type II `CYP3A4` coordination) while improving antiplatelet potency vs picotamide; 4-ethoxy (`PMID:26362278`) and `2NTX-99` (`PMID:16399881`) expand SAR.

## 4. Safety, Off-Target, Structural Alerts & Clinical Profile

- **Alerts / Metabolism:** `0` ChEMBL alerts (no PAINS/quinone/Michael acceptors). Manual flags: (1) **twin 3-picolyl N** → Type II `CYP3A4` coordination / *N*-oxidation; (2) **4-OMe-isophthalamide** → *O*-demethylation / amide hydrolysis (check GSH trapping).
- **Clinical Safety (PAD):** `ADEP` (`n=2,304`, `900 mg/d × 18 mo`, `PMID:8491012`: ITT RRR `18.9%`, `p=0.056`; on-treatment `23%`, `p=0.029`); `DAVID` (`n=1,209` T2D+PAD, `1,200 mg/d × 24 mo`, `PMID:15474700`: **2-yr mortality `3.0%` vs `5.5%` aspirin**, RR `0.55`, CI `0.31–0.98`; bleeding `1.3%` vs `2.0%`, hospitalized `0.2%` vs `1.2%`); 6-yr T2D (`n=50`, `PMID:9818786`); thrombocytosis (`n=15`, `PMID:8725994`); NMAs (`PMID:26274912`, `32819249`). **No neutropenia, thrombocytopenia, or major DILI signal.** Spares `PGI2`; leaves urinary `2,3-dinor-TXB2` intact (`PMID:2048055`).
- **Off-Target / Organ Tox:** Novartis panel (`CHEMBL5291721`, `PMID:37468498`): `AC50 > 30 µM` across **68 assays**, incl. `hERG/KCNH2`, `PTGS1/2`, GPCRs, `PDE3A/4D`, `NR1I2`, `MAOA`, `SLC6A3/4`, `Cacna1c`, `Grin1`, `Gabra1`. Contrast: organ baths show non-TXA2 relaxation (`5-HT pA2 = 5.81 ≈ 1.55 µM`, near `fCmax`!; `PMID:9408024`, `28315343`, `33929093`). `DILIps = 0.0` (`CHEMBL1909322`, `PMID:22194678`); `hBSEP 441 µM` (`342×` `fCmax`; `rBsep 636.5 µM`, `494×`; `PMID:21965623`). Not in FDA DILIrank/LiverTox or CredibleMeds QT lists. No verified public GLP AMES ID.

## 5. FTO, Patent & Liability Matrix

| Dimension | Evidence / Identifier | Margin vs. `fCmax` (`1.288 µM`) | Risk | Required Mitigation |
| :--- | :--- | :--- | :---: | :--- |
| **CoM Patent** | `US3973026` (Manetti & Roberts, 1976-08-03) | Expired ~1993–1996 | **LOW** | Confirm no EU salt/polymorph SPCs |
| **15-PGDH MoU FTO** | `WO2020252146A1` (Stanford/Blau); `WO2013158649A1`; `US-9790233-B2`; `US-9789116-B2`; `US-11345702-B1`; `WO2021151014` | Compound unnamed; broad MoU risk | **MED** | US/EP FTO counsel; analog IP (`CHEMBL2158388`) |
| **`15-PGDH` Potency** | Docking `-9.861 kcal/mol`; `0` hits | Th. `Kd 59–113 nM`; need `≤143 nM` | **HIGH** | Cell-free rh15-PGDH NADH + LC-MS, SPR/DSF |
| **`CYP3A4` DDI** | `CHEMBL1613886`/`1741324`: **`3.16 µM`, Active** | `2.46×` (`R1 1.41–1.81`; `[I]gut/Ki >1,000`) | **HIGH** | HLM midazolam `IC50`/TDI; `CYP1A2` (`15.8 µM`) |
| **`TBXA2R` / Bleeding** | `KD 325 nM` (`PMID:8032666`), `Ki 1.47–1.65 µM` | **`0.25×` (`fCmax/KD = 3.96×`)** | **HIGH** | Exclude bleeding/peri-op; pulse/topical |
| **`BLM` Helicase** | `CHEMBL1614067`/`1614522` (AID 2528/2364): `2.8 nM`, **Inconc.** | If real: `460×` (pro-aging!) | **MED** | Likely optical artifact (`AID 593`); gel/ATPase |
| **`hERG` / QT** | `CHEMBL5291828` (`PMID:37468498`): `>30 µM` | `>23.3×` (<30× Redfern cap) | **LOW-MED** | Patch-clamp `hERG` to `100 µM` |
| **DILI / BSEP** | `CHEMBL1909322`: `0.0`; `hBSEP 441 µM` | **`342×`** (clean) | **LOW** | Routine ALT/AST; GSH trapping |
| **Assay Interference** | `PGE2` shunt (`PMID:2552606`); Lassa `51.7 nM` (Inconc.) | High cell-assay FP risk | **HIGH** | 0.01% Triton, non-optical, `TXB2`/`6-keto-PGF1α` |
| **AMES / Genotox** | No public GLP AMES study ID | N/A | **MED** | Mini-AMES (`TA98/TA100 ±S9`) + MN |
| **Access / PK / CNS** | Rx Italy (*Plactidil*); no FDA/central EMA; `0` CT.gov; `TPSA 93.2` | No verified `%F`/`t1/2` | **MED** | Ph1 PK bridge; periphery (sarcopenia), not CNS |

## 6. Lab/OTC Access & Go/No-Go Plan

- **Access & Cost:** **Not OTC**; Rx-only in Italy (*Plactidil* 300 mg, Teofarma). Not FDA/EMA-central approved. Vendors: Sigma-Aldrich `P8477-5MG` (CAS `32828-81-2`, USD 270.30/5 mg, list 318.00) & EP Ref Std `P1645000` (CAS `80530-63-8`, USD 154.00/125 mg); MedChemExpress `HY-B1735`/`HY-B1735A` (USD 56/1 mg; USD 176/10 mM×1 mL DMSO); Cayman `#21690` (5–50 mg).
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY` (conditional).** Chronic `600–1,200 mg/d` safety is shown in diabetic PAD (`PMID:15474700`, `9818786`), **not** healthy-aging prophylaxis given unvalidated `15-PGDH` potency, active `CYP3A4` inhibition, `TXA2R` bleeding, and potential excess-`PGE2` synergy.
- **Kill-Gates:** (1) Cell-free rh15-PGDH (`P15428`) NADH + LC-MS `15-keto-PGE2` ±0.01% Triton + SPR/DSF (`SW033291` control; **kill if `IC50 > 1 µM`**); (2) non-fluorescent `BLM` ATPase/gel; (3) HLM midazolam `CYP3A4 IC50`/TDI, patch-clamp `hERG` to `100 µM`, mini-AMES ±S9; (4) if active, profile bis-benzyl **`CHEMBL2158388`** to shed pyridine `CYP3A4` risk and gain IP.