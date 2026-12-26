# Primary Audit Dossier: Pimodivir (`BROAD_03450`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `UNCERTAIN_NEEDS_DATA` | **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(provisional; unproven for `CHRONIC_DAILY_CANDIDATE`)*  
**Target:** Human NLRP3 (`CHEMBL1741208`, `UniProt:Q96P20`, 1,036 aa) | **Compound:** Pimodivir (`VX-787`, `JNJ-63623872`, `JNJ-872`; `CHEMBL3318007`, `PubChem CID:67286591`, `DB14974`, `UNII:DFC121MXC3`)  
**CAS:** `1629869-44-8` | **Formula/MW:** `C20H19F2N5O2` (`399.402 g/mol`; exact `399.151 Da`) | **InChIKey:** `JGPXDNKSIXAZEQ-SBBZOCNPSA-N` | **QED:** `0.6194` | **Max Tanimoto:** `0.1724`

## 1. Executive Summary
Pimodivir is a discontinued Phase 3 oral inhibitor of influenza A polymerase `PB2` (`Kd = 24–70 nM`; `EC50 = 0.13–22.9 nM`). Docking placed it in NLRP3's canonical CRID3/MCC950 allosteric NACHT pocket (`PDB:7PZC`, `PDB:7ALV`) with consensus `ΔG = -9.287 kcal/mol` (`conf1: -9.489`, `conf2: -9.084`; implied `Kd = 155.8 nM` at 298.15 K), high novelty (`Tanimoto = 0.1724`), and stable MD (`RMSD = 1.234 Å`, `ΔE_int = -41.08 kcal/mol`).

Four gaps prevent `PROMISING_NOVEL`: **(1)** zero experimental NLRP3 data (`0` ChEMBL/PubMed/EuropePMC `TITLE_ABS` hits) plus minimal `IL-1β/IL-6` mRNA modulation in macrophages (`PMID:41752472`); **(2)** `99%` plasma protein binding (`fu = 0.01`) limits unbound clinical `Cmax,u` to `39.8–140.6 nM` (`Cmin,u = 8.6–15.1 nM`) at `600 mg BID` — sub-`Kd` unless true `Kd < 100 nM`; **(3)** kinase/GPCR off-targets (**`TYK2`** [`PMID:43115907`], **`Aurora A`**, **`GSK3β`**, **`MAP4K4`**, **`A1R/A2AR`**); and **(4)** unproven chronic safety (max `10 days` human dosing, `19.8–27%` outpatient diarrhea, no public chronic/repro/carcinogenicity tox, `OATP1B1` DDI, acyl-glucuronide risk). Acute safety does not justify `REJECTED_CLINICAL_SAFETY` (non-cytotoxic, `hERG > 30 µM`, Phase 3 stopped for efficacy futility, not safety), yielding **`UNCERTAIN_NEEDS_DATA`**.

## 2. Novelty & Structural Pose Analysis
- **PubMed/EuropePMC/ChEMBL Novelty:** Across `43` PubMed pimodivir papers, EuropePMC `TITLE_ABS` returned **`0` hits** (`12` full-text hits are influenza reviews mentioning PB2 and NLRP3 separately), and ChEMBL holds `0/79` records on `CHEMBL1741208`. No prior experimental NLRP3 modulation is published.
- **Macrophage Counter-Evidence (Assay Caveat):** Tested in LPS- or poly(I:C)-stimulated `RAW264.7` macrophages and IFN-β–stimulated `THP-1` cells (`PMID:41752472`), pimodivir showed **minimal regulation of `IL-1β`, `IL-6`, `IFN-α/β` transcription and `STAT2` phosphorylation** (cf. `PMID:27451344`). *Caveat:* priming assays measure pro-`IL-1β` mRNA, not canonical NLRP3 assembly, ASC specks, or caspase-1 cleavage.
- **Analog SAR & Reference:** `Y19` (`PMID:40833438`), a `7-azaindole-3-acrylamide`, inhibits NLRP3/IL-1β (`IC50 = 1.26 µM`) plus AIM2/NLRC4 via a **covalent Michael acceptor** disrupting NEK7–NLRP3/ASC PPIs — a distinct mechanism from pimodivir's non-covalent carboxylic acid scaffold. Reference `MCC950` (`CRID3`) inhibits NLRP3 at nanomolar potency (`PMID:25686105`).
- **Binding Site Verification:** All 10 contacts match human `Q96P20`: `ALA227/ALA228` (Walker A `225-QGAAGIGKTILA-236`), `PHE410/ILE411`, `ILE574/PHE575/ARG578`, `GLU629`, `MET661/ASP662` — the exact CRID3 pocket (`PDB:7PZC`, `3.9 Å`; `PDB:7ALV`, `2.835 Å`). Anionic `-COOH`–`ARG578` complementarity is plausible, but Vina's `±1.5–2.0 kcal/mol` error spans `Kd ≈ 12.4 nM–4.56 µM`.

## 3. ChEMBL Pharmacology & Off-Target Selectivity

| Target (ID) | Assay | Potency | Margin vs. `Cmax,u` (`39.8`/`140.6 nM`) | Source |
| :--- | :--- | :--- | :--- | :--- |
| **Flu A PB2** (`CHEMBL3317339`) | ITC/SPR `Kd` | `24` / `50–70 nM` | `0.6×` / `0.2×` *(on-target)* | `PMID:25547360`, `CHEMBL4390701` |
| **Flu A** (H1N1/H3N2/H5N1) | Cell `EC50` | `0.13–22.9 nM` | `0.003–0.58×` | `PMID:30724789`, `CHEMBL3352362` |
| **hNLRP3** (`CHEMBL1741208`) | Docking `ΔG` | `-9.287 kcal/mol` (`155.8 nM`*) | `3.9×` / `1.1×` *(unverified)* | Screen (`Q96P20`) |
| **hTYK2** | Enz. + cell | Inhibits IFN–TYK2–STAT *(IC50 NA)* | Unknown (**Flag**) | `PMID:43115907` |
| **hAurora A** | Z'-LYTE `IC50` | `1,115 nM` | `28.0×` / `7.9×` | `PMID:36986465` (Tbl A2) |
| **hGSK3β** (`CHEMBL262`) | `Ki` / `IC50` | `1,600 nM` / `>3,333 nM` | `40.2×` / `11.4×` | `CHEMBL3352362`, `PMID:36986465` |
| **hMAP4K4** | Z'-LYTE `IC50` | `1,782 nM` | `44.8×` / `12.7×` | `PMID:36986465` (Tbl A2) |
| **hMINK / hTNIK** | Z'-LYTE `IC50` | `>3,333 nM` | `>83.7×` / `>23.7×` | `PMID:36986465` (Tbl A2) |
| **hJAK2 / hFLT3** (`CHEMBL2971`/`1974`) | `Ki` / `IC50` | `>4,000` / `JAK2 >10,000 nM` | `>100×` / `>28.4×` | `CHEMBL3399966`, `PMID:36986465` |
| **hA1R / hA2AR** (`CHEMBL226`/`251`) | @ `10 µM` | `96%` (A1) / `62%` (A2A) inh. | Modest (**Flag**) | `CHEMBL3352362` (`PMID:25019388`) |
| **hERG** (`CHEMBL240`) / **CYP450** | Inh. | `>30,000 nM` each | `>754×` / `>213×` | `CHEMBL3352362` |

*SAR Note:* Negative charge on `-COOH` preserves kinase selectivity; neutral isosteres increase kinase off-target activity (`PMID:25827523`). Cellular ATP competition shifts biochemical kinase `IC50`s upward, yet `PMID:43115907` confirmed **cellular** TYK2–STAT suppression. (*Docking-implied `Kd = exp(ΔG/RT)` at 298.15 K.)

## 4. Human Oral PK, Metabolism & Free-Concentration Math

| PK / ADME Parameter | Value | Source |
| :--- | :--- | :--- |
| **Clinical regimen** | `600 mg BID` PO (5–10 d); single up to `3,200 mg` | `PMID:30724789`, `PMID:30098042` |
| **Oral `%F`** | Human tablet **`~46%`**; mouse `100%`; rat `26%` | `PMID:30724789`, `CHEMBL4325902`, `CHEMBL3352362` |
| **`Tmax` / Food effect** | `0.5–6 h`; no AUC change, `~+50% Cmax` fed | `PMID:30724789` (Tbl 2) |
| **PPB / `fu`** | **`99%`** bound (**`fu = 0.01`**) | `PMID:30724789` (Tbl 2) |
| **`t1/2,elim` / Accumulation** | `13–28 h` (mean `~24 h`; `~16 h` in `PMID:42434556`); SS Day 3–4 (`1.2× Cmax`, `1.8× AUC12h`) | `PMID:30724789`, `PMID:30098042`, `PMID:29244026` |
| **Metabolism & Excretion** | **`~95%` fecal**, `~5%` renal; **`<10%`** metabolized via **CYP3A4**, **AO** (`HLM t1/2 349 min`, `human cytosol 150 min`, `72%` rem. @ 60 min), & **glucuronidation** | `PMID:30724789`, `PMID:36838837`, `PMID:41531980` |
| **Transporters & DDI** | **P-gp substrate**; **OATP1B1 substrate & inhibitor** (statin DDI). Oseltamivir: `+31% Cmax`, unchanged `AUC` | `PMID:30724789`, `PMID:30098042`, `NCT03768609` |
| **CNS / BBB** | No CSF/`Kp,uu` data; **poor predicted entry** (anionic `-COOH`, `TPSA ~104 Å²`, `HBD = 3`, P-gp substrate) | Structure + `PMID:30724789` |

| Cohort (`600 mg BID` SS) | Total `Cmax`/`Cmin` (`nM`) | Unbound **`Cmax,u`/`Cmin,u`** | `Cmax,u/Kd` (`155.8 nM`) | Peak / Trough Occ.* |
| :--- | :--- | :--- | :--- | :--- |
| Healthy/Std (`PMID:30724789`) | `3,981` / `864` | **`39.8`** / **`8.6 nM`** | `0.26×` | **`20.4%`** / **`5.3%`** |
| OPAL 18–64 y (`NCT02532283`) | `13,465` / `1,269` | **`134.7`** / **`12.7 nM`** | `0.86×` | **`46.4%`** / **`7.5%`** |
| OPAL 65–85 y (`NCT02532283`) | `14,855` / `1,848` | **`148.5`** / **`18.5 nM`** | `0.95×` | **`48.8%`** / **`10.6%`** |
| OPAL Overall (`PMID:32604406`) | `14,061` / `1,510` | **`140.6`** / **`15.1 nM`** | `0.90×` | **`47.4%`** / **`8.8%`** |
| *If true `Kd = 2.0 µM`* | `3,981–14,855` | `39.8–148.5 nM` | `0.02–0.07×` | **`2.0–6.9%`** |

*\*`Occ = [Cu]/([Cu]+Kd)`. OPAL `AUC0–12`: `27,386` (elderly) vs `20,101 ng·h/mL` (non-elderly). Tablet absorption (`~46%`) needs no phytosome/sublingual fix; **`99%` PPB** is the bottleneck. Maintaining ≥80% trough occupancy requires **`IC50/Kd ≤ 2–4 nM`** (~`40×` tighter than docking).*

## 5. Clinical Safety, Toxicology & Status

| Domain | Verified Findings (`NCT03376321`, `NCT03381196`, `NCT02532283`, ChEMBL) | Risk |
| :--- | :--- | :--- |
| **Regulatory / Termination** | **Not approved** (`OpenFDA 404`); `19` trials; no black-box warning. `NCT03376321` (Ph3 hosp., Day 6 HRS `OR=0.943, P=0.397`) & `NCT03381196` (Ph3 outpt., TTR `92.6` vs `105.1 h, P=0.0216`) stopped Aug 2020 for **efficacy futility** (`PMID:39172627`); `NCT03947814` strategic stop. | Discontinued (non-safety) |
| **Cytotoxicity** | `PBMC >100 µM`, `Huh-7 95.8 µM`, `CEM 48.9 µM`, `A549 20 µM` (`CHEMBL4396965`) / `>200 µM` (`PMID:42427235`), `HEK293 >200 µM`, `Jurkat 112.1 µM`, `MDCK 12–22.6 µM` (5 d) / `>100 µM` (72 h), `RBC HC10 >20 µM`. | Clean (`>140× Cmax,u`) |
| **Diarrhea (GI)** | **`NCT03381196`: `54/273 (19.8%)` vs `18/271 (6.6%)` (`RR 2.98`)**; `OPAL`: `13/64 (20.3%)` vs `4/35 (11.4%)` (**elderly `24% [6/25]` vs `7.1% [1/14]`**); `TOPAZ`: `27%` (`PMID:30724789`); `NCT03376321`: `15/163 (9.2%)` vs `15/163 (9.2%)`. | **High chronic burden** |
| **Hepatic / DILI** | `OPAL`: `1/64` stopped (**hyperbilirubinemia**). `NCT03376321`: hepatitis `2/163` vs `0`, hepatic enz.↑ `2/163` vs `0`, toxic hepatitis `0` vs `1/163`. `NCT03381196`: ALT↑ `1/273` vs `4/271`, transaminases↑ `2/273` vs `0`, bilirubin↑ `1/273` vs `0`. Acyl-glucuronide risk. | Low acute; **untested chronic** |
| **CV / QT / Deaths** | `hERG >30 µM`; TQT `NCT02658825` (n=66) unposted. `NCT03376321`: **HTN `11/163 (6.7%)` vs `3/163 (1.8%)`**, cardiac arrest SAE `2/163` vs `0`, deaths `4/163 (2.5%)` vs `0` *(severe hosp. flu; `NCT03381196`: deaths `0/273` vs `1/271`, HTN `1/273` vs `0`)*. Pooled Ph3 SAEs: `16/436` vs `19/434`. | Monitor BP/TQT |
| **Heme / Infections** | Neutropenia lower/balanced in Ph3 (`NCT03381196`: `3/273` vs `7/271`; `NCT03376321`: `1/163` vs `1/163`). `UTI` in `NCT03381196`: **`11/273 (4.0%)` vs `2/271 (0.7%)`**. | Watch TYK2 immunity |
| **Chronic / Repro / Carc.** | **No public preclinical safety, 6–12 mo tox, genotox, carcinogenicity, or repro/embryo-fetal data** (`PMID:30724789`). Max human dosing = **`10 days`**. | **Major gap** |

*Unposted completed Ph1 trials:* `NCT02860806` (IV/`%F`), `NCT02448004` (`14C` ADME), `NCT02658825` (TQT), `NCT03768609` (cyclosporine DDI), `NCT03816631` (hepatic impairment).

## 6. Commercial Access & Go/No-Go Plan
- **Access:** Not OTC, no generic, not approved; **research-grade reagent only** (`CAS 1629869-44-8`).
- **Critical Path:** **(1)** SPR/MST/DSF binding to NLRP3 NACHT + canonical inflammasome assay (`LPS+nigericin` in THP-1/PBMCs: cleaved `IL-1β`, `ASC` speck, caspase-1 vs `MCC950`; **kill if `IC50 > 200 nM`**). **(2)** Cellular counter-screen vs `TYK2`, `Aurora A`, `GSK3β`, `MAP4K4`, `A1R`. **(3)** If `<100 nM`, re-engineer the `7-azaindole` (AO/CYP3A4/TYK2; `PMID:41531980`, `PMID:43115907`) and `-COOH` (acyl-glucuronidation/`OATP1B1`/BBB).