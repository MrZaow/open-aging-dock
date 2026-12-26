<!-- task_key=deep_red_team:ephx2_CHEMBL2107826:r2 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — Vibegron (`CHEMBL2107826`) vs. sEH (`EPHX2` / `CHEMBL2409`)

## Executive Verdict: `PATENT_BLOCK` *(+ Severe Scientific/Translational Downgrade Risks)*

**Vibegron** (`MK-4618`/`KRP-114V`/`RVT-901`; **Gemtesa** US, **Obgemsa** EU; `C26H28N4O3`, MW `444.54 Da`, InChIKey `DJXRIQMCROIRCZ-XOEOCAAJSA-N`) is **blocked from direct commercial repurposing** by active composition-of-matter (CoM) patents to **Dec 23, 2034 (US)** and **Apr 2, 2034 (EU SPC)**, plus method-of-use patents to **2040–2042** and a metabolic/body-fat application (**`US20220062288A1`**). Round 1 (`PROMISING_NOVEL`) missed this IP wall and five major liabilities: (1) **0 experimental `EPHX2` records** across vibegron and close analogs, (2) **missing canonical `Tyr466` bidentate anchor**, (3) **thermal-noise docking selectivity** (`ΔE = -0.30 kcal/mol` vs `SIRT2`), (4) **dominant β3-AR agonism** (`Cmax,u/EC50 = 105–153×`), and (5) **poor predicted BBB exposure** plus Phase 3 aging/obesity trial **`NCT06987383`** (β3-AR MoA).

---

## 1. Patent / FTO & Prior-Art Landscape

No patents linking **vibegron** to **`sEH`/`EPHX2`/`soluble epoxide hydrolase`** were found in Google Patents or WIPO PATENTSCOPE. Any new `EPHX2` method-of-use claim would be **dominated by CoM patents**, blocking commercialization without licensing Merck / Sumitomo Pharma / Pierre Fabre.

| Patent / Asset | Owner / Filing Context | Scope | Key Date / Expiry | FTO Impact |
| :--- | :--- | :--- | :--- | :--- |
| **`US8247415`** (PTE) | Merck / Urovant (`NDA 213006`) | Core CoM, DP, MoU (Gemtesa 75 mg) | **Dec 23, 2034** (§156 PTE) | **Hard US block** |
| **`US8653260`** | Merck | Drug substance continuation | Apr 2, 2029 | Active US block |
| **`US12180219`** | Gemtesa Orange Book | Process, DS & DP | Mar 12, 2034 | Active US block |
| **`US12102638`** | Urovant / Sumitomo Pharma | MoU: OAB 75 mg QD (`WO2018224989/90`) | Mar 22, 2040 | Blocks OAB dosing |
| **`US12357636`** | Urovant / Sumitomo Pharma | MoU: OAB + BPH (`WO2020115705`) | Jul 6, 2042 | Blocks BPH-OAB |
| **`EP2276756`** (SPC) | Merck / Pierre Fabre (`Obgemsa`) | Core CoM (filed Apr 2, 2009; EC MA Jun 27, 2024) | **Apr 2, 2034** (SPC) | **Hard EU block** |
| **FDA Exclusivity** | Sumitomo Pharma America | 5-yr NCE (Dec 23, 2020) / BPH-OAB | NCE exp. Dec 23, 2025 / BPH **Dec 18, 2027** | PIV open; patents block |
| **`US20220062288A1`** | Jubilant Pharma Holdings | Compositions for reducing body fat / metabolic disorders | Pub. Mar 3, 2022 (prio. Sep 2, 2020) | Prior art / crowding |
| **`WO2022137178`** | Urovant / Sumitomo Pharma | Digoxin DDI monitoring w/ vibegron | Pub. Jun 30, 2022 | Secondary claim |
| **`NCT06987383`** | Wake Forest Univ. | Ph3 (`RECRUITING`, n=40): Gemtesa 75 mg QD × 12 wk, aging/obesity (RMR, OGTT, eSPPB, cognition) | Start Oct 27, 2026; est. Jul 2028 | Major clinical prior art |

Research-only biochemical testing is exempt (e.g., 35 U.S.C. §271(e)(1)); commercial aging repurposing is blocked until **2034**.

---

## 2. Structural Gap & ChEMBL Analog Selectivity (`≥ 0.70` Tanimoto)

**Docking/MD baseline:** Consensus `-11.621 kcal/mol`, Boltz-2 `72.76%` (`ipTM 0.9654`), `3×2 ns` MD `STABLE_EXPLICIT` (RMSD `2.23 ± 0.55 Å`; `[2.263, 2.888, 1.538] Å`; MM-GBSA `-38.45 kcal/mol`; H-bonds `GLN384` 68.3%, `ASP335` 62.3%, `TYR383` 48.3%), `max_tanimoto = 0.2125` vs known sEHi.

- **Missing `TYR466` anchor:** Human sEH (`UniProt:P34913`, PDB `5AM3`, `3WKE`, `3PDC`) binds **1,3-disubstituted ureas/amides** via dual H-bond donation to **`ASP335`** and acceptance from **`TYR383` + `TYR466`**. Vibegron is a secondary α-acyl-pyrrolidinyl anilide (1 amide NH, protonatable pyrrolidine, benzylic OH), and **`TYR466_A` is absent** from consensus contacts (`ASP335_A, LEU408_A, LEU499_A, MET339_A, MET419_A, PHE497_A, SER412_A, TRP336_A, TRP525_A, TYR383_A`).
- **Zero `EPHX2` data:** ChEMBL has **0 records** on `CHEMBL2409` (99 total records, `CHEMBL3763146`, **`PMID:26709102`**, *J. Med. Chem.* 2016). EuropePMC returns only 2 unrelated co-mentions (`PMID:40297137`, `PMID:28273884`).
- **Noise-level selectivity:** `ΔE = -0.30 kcal/mol` vs `SIRT2` is below thermal energy (`RT ≈ 0.60 kcal/mol`, 300 K).
- **Close analog (`≥ 0.70` Tanimoto):** Only **1 hit**, **`CHEMBL3763934`** (`T = 0.75`, pyridopyrimidinone isomer; 4 hits at `≥ 0.60`). It has **0 `EPHX2` records** and introduces **CNS monoamine transporter liabilities** (`DAT` `4.8 µM`, `SERT` `7.1 µM`):

| Target (`ChEMBL`) | Vibegron (`CHEMBL2107826`) | `CHEMBL3763934` (`T=0.75`) | Flag |
| :--- | :--- | :--- | :--- |
| Human β3-AR (`CHEMBL246`) | `EC50 = 1.1, 1.6 nM` (`pChEMBL 8.96, 8.80`) | `EC50 = 0.62 nM` (`pChEMBL 9.21`) | **Dominant primary target** |
| Rhesus / Dog / Rat β3-AR | `0.57–7.1` / `11` / **`86–122 nM`** | — | **80× weaker in rat** |
| Human β1 / β2-AR (`213`/`210`) | `IC50 > 20,000 nM` (`>7,937×`, `PMID:37656760`) | `IC50 > 20,000 nM` | Clean |
| Human `EPHX2` (`CHEMBL2409`) | **No data (0 records)** | **No data (0 records)** | **Unvalidated** |
| Human DAT (`CHEMBL238`) | Not reported | **`IC50 = 4,800 nM` (`pChEMBL 5.32`)** | **New CNS off-target** |
| Human SERT (`CHEMBL228`) | `IC50 > 10,000 nM` | **`IC50 = 7,100 nM` (`pChEMBL 5.15`)** | **New CNS off-target** |
| hERG / Cav1.2 / Nav* (`240/1940/1980`) | `IC50 > 30,000 nM` | `IC50 > 30,000 nM` | Clean (*Nav1.2 assay on Nav1.5 ID) |
| CYPs `1A2/2B6/2C8/2C9/2C19/2D6/3A4` | All `IC50 > 100,000 nM`; 3A4 TDI ≤50 µM | — | Low CYP DDI risk |
| Human PXR (`CHEMBL3401`) | `EC50 > 30,000 nM` | — | Low induction risk |

---

## 3. Clinical PK, Free-Concentration Math (`Cmax,u`) & Benchmarks

**FDA `NDA 213006` / EMA `Obgemsa` (75 mg PO QD):** `Cmax,ss = 150 ± 103 ng/mL` (`337.4 nM` total; `+1 SD = 569.1 nM`), `AUC0–24,ss ≈ 1,450 ng·h/mL`, `Tmax = 1–3 h`, steady state day **7** (`Rac Cmax 1.7`, `AUC 2.4`), **PPB ≈ 50%** (`fu ≈ 0.50`, `0.1–100 µM`, B:P `0.9`), **`Vz/F = 6,304 L`**, **`t1/2,eff = 30.8 h`** (`t1/2,term ≈ 84 h`), no food effect, **>dose-proportional PK** up to `600 mg` (`8×` MRHD).
- **`Cmax,u,ss`** = `(150 / 444.54) × 1000 × 0.50` = **`168.7 nM`** (`+1 SD ≈ 284.6 nM`).
- **`Cavg,u,ss`** = `(1450 / 24 / 444.54) × 1000 × 0.50` = **`68.0 nM`**.

| Comparator | Potency | `Cmax,u / Potency` | `Cavg,u / Potency` | Assessment |
| :--- | :--- | :--- | :--- | :--- |
| **Human β3-AR** (`CHEMBL246`) | `EC50 = 1.1–1.6 nM` | **`105–153×`** | **`42.5–61.8×`** | **Full saturation; confounds aging readouts** |
| **Clinical sEHi benchmarks** | `GSK2256294` (`CHEMBL3818875`): `IC50 = 0.027 nM`; `EC5026` (`CHEMBL4752759`): `Ki < 0.05`, `IC50 = 0.4 nM`; `AR9281` (`CHEMBL436774`): `IC50 = 7–15 nM` | Bar: **pM–low nM** | — | Unoptimized hits far weaker |
| **Vibegron → sEH** (if `100 nM`) | Hypothetical | `1.69×` | `0.68×` | Marginal at best |
| **Vibegron → sEH** (if `1–10 µM`) | Likely range if active | **`0.017–0.17×`** | **`0.007–0.068×`** | **Sub-therapeutic** |
| **Prostatic α1A-AR** (`PMID:41184650`) | `~10,000 nM` | `0.017×` (`~59×` margin) | `0.007×` | Drops to `1×` if escalated |
| **hERG** (`CHEMBL240`) / **CYPs** | `>30,000` / `>100,000 nM` | **`>178×`** / **`>592×`** margin | — | Safe at 75 mg; TQT neg. at `400 mg` (`5.3×` MRHD) |

**Chronic dosing & BBB liability:** `t1/2,eff = 30.8 h` fits chronic QD dosing (tolerated ≥80 yr in HOKUTO 2, `PMID:43208931`), **but** low permeability (`LLC-PK1-MDR1 Papp = 2.4 × 10^-6 cm/s`), **P-gp efflux**, `TPSA = 96.25 Å²`, `HBD = 3`, `LogD7.4 = 0.9`, and basic amine charge predict **poor BBB penetration**, disqualifying CNS/AD sEH indications. Dose escalation triggers supraproportional PK, α1A-AR antagonism, DAT/SERT risk, and erodes hERG margin.

---

## 4. FTO & Safety Liability Matrix

| Domain | Verified Quantitative Evidence | Risk | Required Mitigation / Gate |
| :--- | :--- | :--- | :--- |
| **CoM Patents** | `US8247415` (Dec 23, 2034), `EP2276756` SPC (Apr 2, 2034), `US12180219` (Mar 12, 2034) | **CRITICAL** | License or scaffold-hop off CoM |
| **`EPHX2` Validation** | `0` ChEMBL records; no `TYR466`; `ΔE = -0.30 kcal/mol` vs `SIRT2` | **CRITICAL** | hEPHX2 IC50/Ki (`EC5026` ctrl) + `SPR`/`ITC` |
| **β3-AR Confounding** | Full agonist (`1.1 nM`); `Cmax,u/EC50 = 105–153×`; `NCT06987383` (β3-AR) | **CRITICAL** | β3-AR counter-screen + `ADRB3`-KO/antagonist |
| **Alerts / AMES / Carc.** | `0` ChEMBL alerts (PAINS-free; `RDKit` not installed locally). Latent *p*-aminobenzyl aniline on amide cleavage — mitigated by human mass balance (`54%` feces, `19%` urine unchanged; `~8.2%` metab.; minor `M1/3/4/6/11/17`, major plasma *O*-gluc. `M7`) + **neg. Ames, PBL, micronucleus, 2-yr mouse (21–55× AUC) & rat (18–117× AUC)** | Low (75 mg) | Monitor cleavage / GSH trapping on analogs |
| **hERG / QT / AFib** | `IC50 > 30 µM` (`>178×`); **TQT neg. 400 mg**; AFib in JADER/FAERS (`PMID:41585889`) = *solifenacin/mirabegron*, **not vibegron** | Low (75 mg) | Re-screen ion channels on analogs |
| **DILI / Clinical / FAERS** | HepG2 PLD `A50 > 70 µM`; Child-Pugh C & ESRD (`eGFR <15`) unstudied. **Labeled angioedema** (laryngeal risk) & **urinary retention** (BOO/antimuscarinics). FAERS (`PMID:40016845`, n=1,137): renal/urinary **`ROR 7.72`** (6.83–8.72), GI `1.38`, resp. `1.21`, dry mouth, hot flush, constipation, **↑BP** | Moderate | Exclude Child-Pugh C/ESRD/BOO; monitor BP/angioedema |
| **DDI / ADME / BBB** | `CYP3A4`/UGT1A3/`P-gp` substrate; weak P-gp inhib. (digoxin `Cmax +21%`); **OCT1** inhib.; `Vz/F = 6,304 L` (slow washout); low BBB | Mod–High | Measure `Kp,uu,brain` before CNS claims |
| **Assay Interference** | Sol. `>4,000 µg/mL` (pH ≤7.2, SGF/FaSSIF/FeSSIF); low aggregation/quenching | Low | Orthogonal LC-MS `14,15-EET/DHET` assay |

---

## 5. Actionable Go / No-Go Gates

1. **Block commercial repurposing** of intact vibegron for `EPHX2`/aging without licensing Merck/Sumitomo/Pierre Fabre (**blocked to 2034**).
2. **Optional falsification screen (research-only):** 10-pt recombinant hEPHX2 IC50 via **LC-MS/MS** (`14,15-EET → DHET`) + `EC5026`/`GSK2256294` control. **Kill gate:** drop unless **`IC50 ≤ 100 nM`** (ideally `< 20 nM`).
3. **Counter-screens:** Human `β3-AR` cAMP, `SIRT2`, `EPHX1` (mEH), `DAT`/`SERT` (per `CHEMBL3763934`). Note **rat β3-AR is ~80× weaker** (`86–122 nM`).
4. **If hit confirmed (`≤ 100 nM`):** Pivot to **scaffold-hopping** (escape CoM, strip β3-AR agonism, lower `TPSA`/P-gp for CNS if needed, remove `DAT`/`SERT` + aniline liabilities).

*Verified Citations:* `PMID:26709102` (Edmondson 2016; note `26741525` is erroneous in some search indexes), `PMID:29366513`, `PMID:30411311`, `PMID:37656760`, `PMID:40016845`, `PMID:41184650`, `PMID:41585889`, `PMID:43208931`; `NCT06987383`; FDA `NDA 213006`; EMA `Obgemsa` EPAR; `CHEMBL2107826`, `CHEMBL3763934`, `CHEMBL2409`, `CHEMBL3818875`, `CHEMBL4752759`, `CHEMBL436774`; `UniProt:P34913`; PDB `5AM3`, `3WKE`, `3PDC`.