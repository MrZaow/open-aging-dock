# Tier 1 Primary Audit — Tegoprazan vs. 15-PGDH (`HPGD`)

**Verdict:** `UNCERTAIN_NEEDS_DATA` | **Regimen Fit (if validated):** `INTERMITTENT_PULSE_ONLY`  
**Target:** 15-PGDH (`HPGD`, `CHEMBL1293255`, UniProt `P15428`, 266 aa) | **Candidate:** Tegoprazan (`CJ-12420`, `RQ-00000004`, `K-CAB`, `CHEMBL4297583`)  
**Audit Note (2026-12-26):** ChEMBL API timed out and PubChem returned HTTP 429; data were cross-verified via EuropePMC/PMC BioC full text, NCI Cactus, Wikidata, ClinicalTrials.gov, OpenFDA, RCSB PDB/PDBe, and UniProt.

## 1. Executive Summary
Tegoprazan is an orally active, reversible potassium-competitive acid blocker (P-CAB) approved in South Korea since 2018 for erosive/non-erosive GERD (`PMID:33332479`) and since March 2020 for *H. pylori* eradication (`PMID:43181277`), with 69 ClinicalTrials.gov entries but no US FDA approval (`404` on Drugs@FDA/OpenFDA labels). Its consensus docking score (`-9.998 kcal/mol`; `conf1: -9.834`, `conf2: -10.162`) formally maps to `Kd = 46.9 nM` (298 K) or `90.2 nM` (310 K), overlapping unbound peak plasma levels at 50 mg oral (`Cmax,u = 180–261 nM`).

However, **no experimental 15-PGDH bioactivity or MD data exist** (`md_verdict: null`), and **a key structural red flag** challenges the docked pose: vs. human 15-PGDH cryo-EM complexes (`PDB:8CVN`, `PDB:8CWL`; `PMID:36774348`), tegoprazan omits canonical catalytic-dyad H-bond anchors (`SER138`, `TYR151`, `LYS155`), the second lid hinge (`TYR217`), and the PGE2 tail pocket (`ILE190/LEU191/ILE194`). Combined with unreported public human IV `%F`, `hERG IC50`, and BBB `Kp,uu`, plus dual liabilities (`H+/K+-ATPase` acid suppression and 15-PGDH's colonic tumor-suppressor role), a low-cost biochemical IC50 counter-screen is required before repurposing advancement.

## 2. Identity, Novelty & Target Pharmacology

| Parameter | Verified Value / Evidence | Source |
| :--- | :--- | :--- |
| **SMILES** | `Cc1nc2cc(C(=O)N(C)C)cc(O[C@H]3CCOc4cc(F)cc(F)c43)c2[nH]1` | Task / Cactus |
| **Formula / MW / InChIKey** | `C20H19F2N3O3` / `387.3852 Da` (exp. `387.38`) / `CLIQCDHNPDMGSL-HNNXBMFYSA-N` | Cactus / `PMC8464955` |
| **CAS / PubChem CID** | `942195-55-3` / `23582846` (matched via InChIKey) | Wikidata `Q27292116` |
| **PhysChem** | Exp. `LogP 3.0` (calc. `2.323`); `pKa1 5.2, pKa2 12`; Ertl `TPSA 67.45 Å²`; `HBD 1`, `N+O 6`, `QED 0.7433` | `PMC8464955`, `PMC9230797` |
| **Scaffold Novelty** | `max_tanimoto = 0.1778` (difluorochromanyl–benzimidazole carboxamide) | Task JSON |
| **Primary Target** | Gastric `H+/K+-ATPase`: `IC50 = 0.47 µM` (leaky vesicles); app. `Kd = 0.56 ± 0.04` & `2.70 ± 0.24 µM` (pH 7.2; tighter at low pH) | `PMID:32055586`, `PMID:39547508` |
| **Metabolite `M1`** | *N*-demethyl (`C19H17F2N3O3`, MW `373.36 Da`, `TPSA 76.24 Å²`, pred. `pKa 5.35`, `fu 0.257`); exact `M1` IC50 unavailable (ChEMBL timeout) | `PMC9230797` (`PMID:35745870`) |
| **15-PGDH Benchmark** | `SW033291`: `Ki = 0.1 nM` (469–902× tighter than docking `Kd`) | `PMID:26068857`, `PMC11434390` |
| **Commercial / Access** | Rx-only (`K-CAB`, Korea/regional); **not** FDA-approved, **not** OTC, **not** cheap US/EU generic. Research-grade CAS `942195-55-3` stocked by specialty suppliers (SKUs/pricing unverified). | OpenFDA `404`, `PMID:33332479` |

**Novelty:** Strictly novel. EuropePMC query `("tegoprazan" OR "CJ-12420" OR "RQ-00000004" OR "K-CAB") AND ("15-PGDH" OR "HPGD" OR "hydroxyprostaglandin" OR "15-keto-PGE2" OR "PGDH")` returned **1 noise hit** (2026 reviewer-thanks letter). Checking other P-CABs (`vonoprazan`, `fexuprazan`, `revaprazan`, `keverprazan`, `zastaprazan`) yielded **0 relevant hits**. Reported murine colitis (`PMID:35693794`) and NSAID-enteropathy (`PMID:39511288`) benefits involve gut barrier/*Bacteroides vulgatus*, not 15-PGDH/PGE2.

## 3. Structural & Binding-Site Audit (`P15428`)
15-PGDH inhibition is validated in aging models across sarcopenia (`PMID:33303683`), OA/cartilage (`PMID:41308124`), hematopoiesis (`PMID:40608981`), AD/TBI (`PMID:40397680`), and PD (`PMID:42398271`). Reference structures: `PDB:2GDZ` (1.65 Å, NAD+), cryo-EM `PDB:8CVN` (2.4 Å, `(+)-SW209415`), and `PDB:8CWL` (2.9 Å, `SW222746`) (`PMID:36774348`).

| Site / Motif (`P15428`) | Canonical (`SW209415` / `SW033291`) | Tegoprazan Pose (`14` contacts, `3` polar) | Audit |
| :--- | :--- | :--- | :--- |
| **Catalytic triad** (`S138/Y151/K155`) | Essential H-bonds (sulfoxide mimics PGE2 C15-OH) | **Absent** | **CRITICAL RED FLAG** |
| **Polar anchor** (`Q148`) | H-bond (`PMID:34641449`, `PMC9922282`) | **Present** (`GLN147_A`, `GLN148_A`) | Favorable |
| **Lid hinge #1** (`F185`) | Dominant π-stacking driver (`PMC9922282`) | **Present** (`PHE185_A`, `GLY184_A`) | Favorable |
| **Lid hinge #2** (`Y217`) | π-stacks to lock α10–α12 lid closed | **Absent** | **MAJOR GAP** |
| **Core / Cofactor** (`L139`, `NAD+`) | Hydrophobic sandwich & cofactor edge | **Present** (`LEU139`, `MET143`, `PRO144`, `ILE210`, `MET213`, `NAD301`) | Peripheral cleft fit |
| **C16–C20 pocket** (`I190/L191/I194`) | Occupied by butyl tail | **Absent** | **GAP** |

**SAR Assessment:** Missing `S138/Y151/K155` and `Y217` suggests a likely peripheral hydrophobic docking artifact rather than a closed-lid transition-state inhibitor. MD/re-docking must test whether the benzimidazole or amide `C=O` can productively engage `S138/Y151`.

## 4. Quantitative Human Oral PK & Free-Concentration Math

| PK / ADME Parameter | Human Value (Verified) | Citation / Notes |
| :--- | :--- | :--- |
| **Clinical Doses** | `50 mg` QD (EE/NERD); `25 mg` QD or `12.5 mg` BID (maint./NSAID); `50–100 mg` BID (*H. pylori*) | `NCT04022096`, `PMID:41551733`, `PMID:42325011`, `PMID:41531249` |
| **Oral Bioavailability (`%F`)** | **Unreported** (no human IV data found) | Rapid (`Tmax 0.5–1.0 h`), linear 50–400 mg (`PMID:31437865`). High permeability (`PAMPA 68.4 × 10⁻⁶ cm/s`), **BCS Class II** low pH-dependent solubility; TPGS (`PMID:42883150`) & 270 nm nanosuspension (`PMID:43093721`) boosted **rat** AUC 1.8–2.1×. |
| **Food Effect (`50 mg`, high-fat)** | Post-meal `Cmax GMR 0.54` (`492 vs 803 µg/L`), `Tmax 3.0 h`, `AUClast GMR 1.05` | Pre-meal `Cmax GMR 0.96`, `AUC 0.94` (`NCT03863938`, `PMID:33382926`) |
| **`t1/2` / `Vd` / `CL/F` / `CLR`** | `3.87–5.00 h` (3.65–6.46 h); `107.9 L` (`Vss 1.13 L/kg`); `17.6 L/h`; `1.31 L/h` | Minimal renal excretion; no accumulation (`100 mg QD × 10 d`, `PMID:33355910`, `PMC8464955`) |
| **Protein Binding (`fu`) & `B/P`** | `fu = 0.087–0.124` (87.6–91.3% bound); `B/P = 0.792–0.868` | Exp. `fu 0.124` (`PMC8464955`); `0.087` (`PMC9230797`) |
| **Metabolism & Active `M1`** | Hepatic CYP `fm = 0.92`, **CYP3A4 `fm = 0.73–0.75`** → `M1` (`t1/2 15.4 h`, `MRd 1.74`) | Clarithromycin: AUC GMR `2.62`, `Cmax 1.88` (`PMID:40697654`); rifampicin: AUC ~`0.30×` (`PMC8464955`). |
| **Hepatic Impairment / Ethnicity** | Mild/mod/severe (*n*=1) AUC GMR: `1.23 / 1.77 / 1.96` (`fu` unchanged); MX ≈ KR PK | `NCT04494269` (`PMID:39932678`); `PMID:41553168` |
| **CNS / BBB Penetration** | **Human CSF / `Kp,uu`: unreported** | Physicochemically plausible (`MW 387`, `TPSA 67.5 Å²`, `HBD 1`); P-gp/BCRP efflux unknown. |

### Exposure vs. Potency (`MW = 387.3852 Da`; `nM = (ng/mL)/0.3873852`)

| Scenario | Total `Cmax` (ng/mL / µM) | `Cmax,u` (`fu 0.087–0.124`) | `Cave,u`* | `Cmax,u / 46.9 nM` (298 K) | `Cmax,u / 90.2 nM` (310 K) | `Cmax,u / 1 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **50 mg SD fasted** (KR, `PMID:33382926`) | `803.0 / 2.07` | **`180–257 nM`** | `29–42 nM` | `3.8–5.5×` | `2.0–2.9×` | `0.18–0.26×` |
| **50 mg SD post-meal** (`PMID:33382926`) | `492.0 / 1.27` | `111–158 nM` | `31–44 nM` | `2.4–3.4×` | `1.2–1.7×` | `0.11–0.16×` |
| **50 mg SD fasted** (CN, `PMID:33355910`) | `813.8 / 2.10` | `183–261 nM` | `26–37 nM` | `3.9–5.6×` | `2.0–2.9×` | `0.18–0.26×` |
| **100 mg SD fasted** (`PMID:32055586`/`33355910`) | `1,416–1,495 / 3.66–3.86` | `318–478 nM` | `56–80 nM` | `6.8–10.2×` | `3.5–5.3×` | `0.32–0.48×` |
| **200 mg SD fasted** (CN, `PMID:33355910`) | `2,829.0 / 7.30` | `635–906 nM` | `103–147 nM` | `13.5–19.3×` | `7.0–10.0×` | `0.64–0.91×` |
| **50 mg + clarithromycin** (`1.88×`) | `1,506.4 / 3.89` | `338–482 nM` | `~77–110 nM` | `7.2–10.3×` | `3.8–5.3×` | `0.34–0.48×` |
| **`M1` (50 mg fasted; pred. `fu 0.257`)** | `198.8 / 0.53` | `~137 nM` | — | — | — | — |

*\*`Cave,u = (AUCinf/24 h) × fu`. With `t1/2 ≈ 4.1 h`, 24 h QD trough `C24h,u` is `<2%` of `Cmax,u` (`<<10 nM`).*

At `50 mg QD`, theoretical peak occupancy (`Cmax,u/[Cmax,u+Kd]`) is **67–85%** *only if* true `Kd = 47–90 nM`. Typical docking error (±2–3 kcal/mol) puts realistic empirical `IC50` at `1–10 µM`, collapsing peak occupancy to **1.8–20%** (`<5%` 24 h average). Dose escalation is constrained by potent on-target gastric `H+/K+-ATPase` blockade (`IC50 0.47 µM` neutral; amplified by `pKa1 5.2` parietal trapping).

## 5. Clinical Safety & Regimen Fit Classification

| Safety Domain | Verified Evidence | Risk |
| :--- | :--- | :--- |
| **Hepatotoxicity / DILI** | RUCAM multicenter cohort (`n=5,586`, `PMID:42854772`): 3/2/3 *possible* events (`0.17/0.07/0.15` per 100 PY; Firth HR vs H2RA `0.98 [0.20–4.95]`, vs PPI `1.63 [0.28–9.56]`; none >"possible"). Korean cohort (`PMID:42846181`): *fewer* hepatic events vs esomeprazole (`aHR 0.73 [0.56–0.95]`; ALT >100 U/L `0.8% vs 2.0%`, *p*=0.007). | **LOW** |
| **Hypergastrinemia / Gastric** | `25 mg QD` showed lower gastrin and hypergastrinemia (`>115 pg/mL`) than lansoprazole over 24 wk (`PMID:41077753`), but long-term class surveillance (fundic dilatation, metachronous gastric cancer) applies (`PMID:43017358`, `PMID:42653667`). | **MODERATE** |
| **On-Target 15-PGDH Cancer** | 15-PGDH is a colonic tumor suppressor; `SW033291` drove colon liver metastasis & EMT (*N*-cadherin/Snail/Twist2) in mice (`PMID:36288851`). | **HIGH** (chronic) |
| **hERG/QT, Carc., Reprotox** | No clinical QT signal in RCT meta-analyses (`PMID:40452708`, `PMID:42325011`). OpenFDA FAERS (`103` reports, `100` serious) is confounded by oncology co-meds (e.g., ponatinib). **Numeric `hERG IC50`, 2-yr carc., Ames, and reprotox NOAELs absent from public English/FDA sources.** | **DATA GAP** |
| **Microbiome / CDI / Other** | Mild 24-wk beta-diversity shift similar to pantoprazole (`PMID:42935576`); CDI class vigilance (`PMID:43036402`); favorable CKD (`PMID:42088029`) & depression profile vs PPIs (`PMID:41527317`). | **LOW–MOD** |
| **DDI Liability** | Sensitive **CYP3A4** substrate (`clarithromycin 2.62× AUC`, `rifampicin 0.30×`); no atorvastatin DDI (`PMID:34867368`); pH-dependent contraindications: atazanavir/nelfinavir/rilpivirine (`NCT07687706`). | **MODERATE** |

**Regimen Fit: `INTERMITTENT_PULSE_ONLY` (conditional on validation).** Approved/well-tolerated hepatic safety rules out `REJECTED_CLINICAL_SAFETY`, while (1) chronic 15-PGDH inhibition's colonic EMT/metastasis risk (`PMID:36288851`) and (2) chronic acid-suppression/hypergastrinemia (`PMID:43017358`) preclude `CHRONIC_DAILY_CANDIDATE`. Short pulsed dosing aligns better with regenerative biology and the `~4 h` half-life.

## 6. Go/No-Go Validation Roadmap
1. **Gate 1 — Enzymatic IC50:** Recombinant human 15-PGDH (+NAD+/PGE2) assay for tegoprazan (CAS `942195-55-3`) and `M1` vs. `SW033291` (`Ki 0.1 nM`). **Go:** `IC50 ≤ 200 nM`; **No-Go:** `IC50 > 1 µM`.
2. **Gate 2 — Biophysical & MD:** SPR/ITC (exclude PAINS/aggregation) + 200 ns MD/re-docking in `PDB:8CVN` checking `S138/Y151/Y217` engagement.
3. **Gate 3 — Cellular Selectivity:** PGE2 accumulation in myoblasts/chondrocytes, colon EMT screen, and `15-PGDH` vs. `H+/K+-ATPase` selectivity window (pH 7.2 & pH 1–2).
4. **Gate 4 — ADME/Tox Closure:** Measure `Kp,uu,brain`, P-gp/BCRP efflux, `hERG IC50`, and source MFDS/NDA filings for human `%F`, genotox, carc., and reprotox.