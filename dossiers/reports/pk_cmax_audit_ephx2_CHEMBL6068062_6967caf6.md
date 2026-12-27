<!-- task_key=pk_cmax_audit:ephx2_CHEMBL6068062 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK Audit: Nacresertib (`CHEMBL6068062`) vs. `EPHX2` (sEH)

**Task:** `pk_cmax_audit:ephx2_CHEMBL6068062` | **Verdict:** **`PK_LOW_EXPOSURE`** | **Date:** 2026-12-26

## 1. Executive Summary & Target-Mismatch Alert

**Nacresertib** (`CHEMBL6068062`, PubChem `CID 156710490`, CAS `2629977-59-7`, UNII `MB3QBD4BE7`, InChIKey `XYPANWHZPSKPMX-UHFFFAOYSA-N`, `BDBM803667`) is an **oral, selective IRAK4 kinase inhibitor** (human `Q9NWZ3` `IC50 = 6 nM`; **673.2-fold** over IRAK1 `P51617` `IC50 = 4,039 nM`; `US12617770B2`, `AID 2284550`/`2284551`). Originated by **Shanghai Meiyue Biotech** (`WO2021057785A1`; later assignee **Wuhan Createrna Science & Tech** on `US12617770B2`/`EP4566607A1`), it is clinically developed by **AbbVie** in Phase 2 rheumatoid arthritis (`NCT06972446`).

**Key drivers of `PK_LOW_EXPOSURE`:**
1. **No publicly disclosed human PK:** Zero FDA/EMA labels, DailyMed SPLs, PubMed/EuropePMC papers (`0` hits for `nacresertib`), or posted trial results (`hasResults=False` on all 4 NCTs; EU CTIS `2025-520721-21-00` omits Substudy 6). Exact oral dose (mg), `%F`, food effect, `fu`, `Cmax`, `AUC`, `t1/2`, and BBB data are **unavailable**.
2. **Unvalidated off-target + strong primary confound:** Zero experimental `EPHX2` (`P34913`, `CHEMBL2409`) binding/IC50 records exist in ChEMBL (`0` activities) or PubChem BioAssays. The docking/MD hit (`-11.416 kcal/mol`, `STABLE_BINDER`) lacks the canonical sEH urea pharmacophore, whereas sub-micromolar exposure saturates **IRAK4 (`6 nM`)**.
3. **Class exposure ceiling & BBB liability:** Matching the closest clinical scaffold **zabedosertib** (`BAY1834845`, `120 mg BID`, `%F=74%`, `Cmax,u=746.1 nM`, `Cav,u=567.5 nM`; `PMID:40520205`) still falls **below `1 uM` and `10 uM`**, and `TPSA = 102–103.3 A2` (`HBD=2`, polar *N*-oxide, probable CYP3A4/P-gp liability via `NCT07649954`) disfavors CNS exposure.

## 2. Identity, Patents & Physicochemical Profile

| Field | Value | Source |
| :--- | :--- | :--- |
| Synonyms / Vendor IDs | Nacresertib; Compound 001 (`WO2021057785`); `HY-159847`; `A77779` | `CID 156710490` |
| Stereodefined Name | *N*-[2-(*trans*-4-hydroxy-4-methylcyclohexyl)-6-methoxy-2*H*-indazol-5-yl]-6-methylpyridine-2-carboxamide 1-oxide | CAS / patent |
| Formula / MW | `C22H26N4O4`; MW `410.47 Da` (exact `410.1954 Da`) | `CHEMBL6068062` |
| LogP / TPSA / Charge | `XLogP=1.8`, `ALogP=3.11`; `TPSA=102 A2` (PubChem) / `103.32 A2` (ChEMBL); charge `0` | PubChem / ChEMBL |
| HBD / HBA / RotB / QED | `2` / `5–6` / `4` / `QED=0.51`; `0` Ro5 violations; `3` aromatic rings | PubChem / ChEMBL |
| Patent Family | `WO2021057785A1` (pri `2019-09-24`, pub `2021-04-01`), `EP4015513B1` (`2023-11-01`), `CN114391013B` (`2024-01-26`), `CN115109035A` (`2022-09-27`)/`EP4310080A1` (`2024-01-24`, polymorph), `EP4566607A1` (`2025-06-11`), `US12617770B2` (`2026-05-05`) | PubChem Patents |
| Unconfirmed Code | `MY-004` (Shanghai Meiyue Phase 2, `CTR20211804`–`CTR20231762`; `PMID:39807338`): structure undisclosed; link to nacresertib **unverified** | `PMID:39807338` |

## 3. Verified Pharmacology & Data-Curation Audit

| Target (UniProt) | Assay / Source | Value | Audit Note |
| :--- | :--- | :--- | :--- |
| **IRAK4** (`Q9NWZ3`) | `AID 2284550` (`BDBM803667`, 92.5 uM ATP) | **`IC50 = 6 nM`** | Primary target (`2.46 ng/mL`). Whole-blood `IC50` shifts higher vs. biochemical. |
| **IRAK1** (`P51617`) | `AID 2284551` (`BDBM803667`) | **`IC50 = 4,039 nM`** | **673.2×** selectivity over IRAK1. |
| **5 CYPs** (`1A2/2C9/2C19/2D6/3A4`) | `AID 2284552` (`BindingDB_13557_3`, HLM) | Raw: **`>0.03 uM`** (`>30 nM`), `Unspecified` | **Likely 1,000× unit bug:** Same CSV lists `BAY1830839` (`CID 121364971`, `CHEMBL4782801`, `BDBM395296`) as `2.91, 19.1, 23.5, >30, >30 nM`—classic **uM** CYP cocktail data (`>30 uM` top conc.). Patent PDF blocked (403/503); flagged, unconfirmed. |
| **EPHX2** (`P34913`) | ChEMBL / PubChem / EuropePMC | **None** | Docking score `-11.416 kcal/mol` is unvalidated *in silico*. |

## 4. PK Parameter Table (Direct Evidence vs. IRAK4 Class Benchmarks)

No direct human PK numbers exist publicly for nacresertib. Two Phase 2 oral IRAK4 comparators provide translational bounds: **zabedosertib** (`BAY1834845`, `CHEMBL5429345`, closest indazole-carboxamide scaffold) and **zimlovisertib** (`PF-06650833`, `CHEMBL4081711`, Phase 2 RA comparator).

| Parameter | **Nacresertib (`CHEMBL6068062`)** | **Zabedosertib (`BAY1834845`)** *(scaffold)* | **Zimlovisertib (`PF-06650833`)** *(RA)* |
| :--- | :--- | :--- | :--- |
| **MW / TPSA / ALogP** | `410.47` / `103.3 A2` / `3.11` | `470.47` / `114.2 A2` / `2.97` | `361.37` / `103.5 A2` / `1.58` |
| **Oral Dose** | **Not disclosed** (tablet; `NCT07566130`, `NCT06972446`) | **120 mg BID** (`NCT05656911`, `PMID:40906353`); SAD `15–480 mg`, MAD `45 QD–200 BID` | **MR 300 mg QD** (`PMID:31805989`, `35506501`; SAD `1–6000 mg`; RA P2 `NCT02996500`) |
| **Bioavailability (`%F`)** | **Not disclosed** | **`74%`** at `120 mg` (IV `[13C6]` microtracer, `NCT03244462`, `PMID:40520205`) | **`17.4%`** (90% CI `14.1–21.5%`, `fa=44%`, `PMID:35506501`) |
| **Food Effect** | **Not disclosed** | AUC neutral (GMR `0.98–1.07`); `Cmax +43–44%` fed (`PMID:40520205`) | IR AUC `+33%`; MR AUC neutral, `Cmax +62%` (`PMID:31805989`) |
| **Metabolism / DDI** | **Probable CYP3A4 (± P-gp)** inferred from itraconazole DDI (`NCT07649954`); CYP IC50s flagged above | `CL = 0.551 L/h` IV; sibling `BAY1830839`: HLM `CLint=1.28 mL/min/kg`, rat `F=82–84%`, dog `F=90%`, Caco-2 ER `1.2` (`CHEMBL4782801`) | **CYP3A4** (`PF-06787899`/`7900`); `<1%` renal unchanged (`PMID:35506501`, `31805989`) |
| **Protein Binding (`fu`)** | **Not disclosed** | **`1.44–4.00%`** baseline (saturable AGP, `14.9 uM`); **`7.69–8.68%`** at `240–480 mg` peak (`PMID:40520205`) | Not in abstract |
| **`Cmax,total`** | **Not disclosed** | `120 mg` SD fasted: **`3.30 mg/L`** (`7,014 nM`, SAD) / `3.22 mg/L` (FE); `480 mg`: `4.65 mg/L` | Not in abstract |
| **`Cmax,u` (free peak)** | **Not disclosed** (`1 uM = 410.47 ng/mL`) | **`120 mg BID` Day 10 fed: `0.351 mg/L = 746.1 nM`**; `200 BID`: `777.9 nM` (`PMID:40520205` T4) | Not in abstract |
| **`AUC` / `Cav,u`** | **Not disclosed** | SD `120 mg` AUC `119–161 mg*h/L`; MAD `120 BID` `AUC(0-24),u=6.40 mg*h/L`, **`Cav,u=567.5 nM`** | Sub-proportional `>100 mg` (`PMID:35506501`) |
| **`t1/2` / Accumulation** | **Not disclosed** | **`19–30 h`** (MAD `120 BID`: `25.8 h`); accum. `1.04–1.62×` | IR `Tmax 1 h`, MR `8 h`; accum. `0.9–1.4×` |
| **BBB / CNS** | **Not measured**; likely low (`TPSA=102–103 A2`, `HBD=2`, polar *N*-oxide, possible P-gp) | Not reported (`TPSA=114.2 A2`); peripheral | Not reported (`TPSA=103.5 A2`); peripheral |

*Note:* Zabedosertib was safe in Phase 1/2a (`DAMASK`, `PMID:40906353`, no serious TEAEs; ~`80%` IRAK4 occupancy at `120 mg BID`), yet missed efficacy in atopic dermatitis (EASI-75 `32.3%` vs. `37.4%` placebo).

## 5. Free-Concentration Math & Target-Engagement Ratios

Nacresertib (`MW=410.47`): `C (nM) = C (ng/mL) / 0.41047`. Direct `Cmax,u = Cmax,total × fu` cannot be computed without AbbVie's PK data.

### (A) Zabedosertib Benchmark Ratios (`Cmax,u / Assumed EPHX2 IC50`, `MW=470.47`)

| Regimen | Arithmetic (`Cmax,total × fu` or measured free) | `Cmax,u` | `vs 100 nM` | `vs 1 uM` | `vs 10 uM` |
| :--- | :--- | :--- | :---: | :---: | :---: |
| `120 mg` SD (`fu=1.44%`) | `7,014.3 nM × 0.0144` | `101.0 nM` | `1.01×` | `0.10×` | `0.01×` |
| `120 mg` SD (`fu=4.00%`) | `7,014.3 nM × 0.0400` | `280.6 nM` | `2.81×` | `0.28×` | `0.03×` |
| `120 mg` SD (`fu=8.68%` sat.) | `7,014.3 nM × 0.0868` | `608.8 nM` | `6.09×` | `0.61×` | `0.06×` |
| **`120 mg BID` D10 (free)** | `0.351 mg/L / 470.47 × 1e6` | **`746.1 nM`** | **`7.46×`** | **`0.75×`** | **`0.07×`** |
| `120 mg BID` `Cav,u` (free) | `0.267 mg/L / 470.47 × 1e6` | `567.5 nM` | `5.68×` | `0.57×` | `0.06×` |
| `45 mg QD` D10 (free) | `0.109 mg/L / 470.47 × 1e6` | `231.7 nM` | `2.32×` | `0.23×` | `0.02×` |
| `200 mg BID` D10 (plateau) | `0.366 mg/L / 470.47 × 1e6` | `777.9 nM` | `7.78×` | `0.78×` | `0.08×` |

### (B) Nacresertib Feasibility Envelope & On-Target IRAK4 Confound

| Assumed `EPHX2 IC50` | Req. `Cmax,total` (`fu=0.02`) | `fu=0.05` | `fu=0.10` | `IRAK4` Occ. (`6 nM`) | `IRAK1` Occ. (`4,039 nM`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`100 nM`** (`41.0 ng/mL` free) | `5.0 uM` (`2,052 ng/mL`) | `2.0 uM` (`821 ng/mL`) | `1.0 uM` (`410 ng/mL`) | **`94.3%`** | `2.4%` |
| **`1 uM`** (`410.5 ng/mL` free) | `50.0 uM` (`20,524 ng/mL`) | `20.0 uM` (`8,209 ng/mL`) | `10.0 uM` (`4,105 ng/mL`) | **`99.4%`** | `19.8%` |
| **`10 uM`** (`4,105 ng/mL` free) | `500.0 uM` (`205,235 ng/mL`) | `200.0 uM` (`82,094 ng/mL`) | `100.0 uM` (`41,047 ng/mL`) | **`99.9%`** | **`71.2%`** |

*Takeaway:* Reaching even `100 nM` free produces `94.3%` biochemical IRAK4 occupancy, severely confounding sEH attribution and raising chronic innate-immunity risk in elderly cohorts. `10 uM` free demands implausible `100–500 uM` total plasma levels.

## 6. ClinicalTrials.gov & Aging / `EPHX2` Context

| NCT (Protocol) | Phase / Status | `N` / Cohort | Relevance (`hasResults=False` all) |
| :--- | :--- | :--- | :--- |
| `NCT07566130` (`M25-471`) | P1 / COMPLETED (`2026-05`) | `93` healthy (`18–65 y`, US) | SAD (`A–E`) + MAD (`F–H`, D14 `AUCtau`), `Cmax`/`AUC`/`t1/2` |
| `NCT07600762` (`M25-765`) | P1 / COMPLETED (`2026-06`) | `12` Japanese (`18–65 y`, US) | Single oral tablet PK bridging |
| `NCT07649954` (`M25-472`) | P1 / COMPLETED (`2026-10`) | `12` healthy (`18–65 y`, US) | **Itraconazole DDI** (D1–11 + nacresertib D4); CYP3A4 (± P-gp) signal |
| `NCT06972446` (`M25-056`) | P2 / RECRUITING (pri `2027-02`) | `412` RA (`>=18 y`, 97 sites, 12 countries) | **Substudy 6:** oral nacresertib vs. placebo (+ SC adalimumab); W16 ACR50 |

- **Aging/Longevity Trials:** **0** trials in aging, longevity, frailty, or AD. RA is the sole chronic inflammaging-adjacent indication.
- **`EPHX2` Context:** sEH drives vascular aging (`PMID:43101376`) and AD ferroptosis/neuroinflammation (`PMID:39503424`, `PMID:43121311`). CNS `EPHX2` targeting additionally demands BBB penetration, which `TPSA=102–103 A2` disfavors.

## 7. Verdict & Gating Actions

**Verdict: `PK_LOW_EXPOSURE`** (moderate confidence; **no clinical safety block** observed in Phase 1/2). Exposure is *unverified* pending AbbVie's PK readouts, *sub-threshold* vs. `1–10 uM` even at zabedosertib-like `Cmax,u` (`746 nM`), *likely BBB-restricted*, and *confounded* by `6 nM` IRAK4 potency.
1. **Run human `EPHX2` (`P34913`) `IC50` assay** vs. `GSK2256294`/`TPPU` (stop if `IC50 > 300 nM`).
2. **Re-audit upon readout** of `NCT07566130`/`NCT07600762`/`NCT07649954` (`%F`, `fu`, `Cmax,u`, `t1/2`, DDI).
3. If `EPHX2 IC50 < 100 nM`, test MDCK-MDR1 efflux and rodent `Kp,uu,brain` before any CNS claim.

## 8. Verified References

- **APIs / IDs:** PubChem `CID 156710490` (`AID 2284550–2284552`, `BDBM803667`), `CID 121364971` (`BDBM395296`); ChEMBL `CHEMBL6068062`, `CHEMBL5429345`, `CHEMBL4782801`, `CHEMBL4081711`, `CHEMBL2409`; UniProt `Q9NWZ3`, `P51617`, `P34913`, `P05177`, `P11712`, `P33261`, `P10635`, `P08684`; openFDA/DailyMed (`0` hits); EU CTIS `2025-520721-21-00`.
- **Patents:** `WO2021057785A1`, `EP4015513B1`, `CN114391013B`, `CN115109035A`, `EP4310080A1`, `EP4566607A1`, `US12617770B2`.
- **Trials:** `NCT07566130`, `NCT07600762`, `NCT07649954`, `NCT06972446`, `NCT03244462`, `NCT05656911`, `NCT02996500`.
- **PMIDs:** `PMID:39807338` (`PMC11725142`), `PMID:40520205` (`PMC12163019`), `PMID:40906353`, `PMID:38228402` (`PMC10823478`), `PMID:35506501` (`PMC9322294`), `PMID:31805989`, `PMID:40382809`, `PMID:43101376`, `PMID:39503424`, `PMID:43121311`.