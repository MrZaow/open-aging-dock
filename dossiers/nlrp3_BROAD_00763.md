# OpenAgingLab Tier 1 Primary Audit — BMS-986205 (Linrodostat) vs. NLRP3 (`CHEMBL1741208`)

**Verdict & Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(Not suitable as `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` for healthy-aging/NLRP3 repurposing.)*

---

## 1. Identity, Stereochemistry & Registry Verification

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Aliases** | Linrodostat (`BMS-986205`, `ONO-7701`, `F-001287`); mesylate salt `BMS-986205-04` | FDA GSRS; ChEMBL |
| **Chemical Name** | `(2R)-N-(4-chlorophenyl)-2-[cis-4-(6-fluoroquinolin-4-yl)cyclohexyl]propanamide` | FDA GSRS (`0A7729F42K`) |
| **Task SMILES Match** | Exact match to **`CHEMBL4161733`** (`KRTIYQIPSAGSBP-ZACQAIPSSA-N`); parent entry `CHEMBL4297598` (Phase 3), mesylate `CHEMBL4298147` | ChEMBL API |
| **CAS Numbers** | **`1923833-60-6`** (free base) / **`2221034-29-1`** (1:1 mesylate salt) | FDA GSRS |
| **Other IDs** | UNII `0A7729F42K` (base), `OS7OBU191R` (mesylate), `BFE1VOB95D` (dimesylate); PubChem CID `121328278`; DrugBank `DB14986`; INN `10894`; USAN `EF-138` / `FG-198`; NCI `C141135` / `C174811` | FDA GSRS |
| **Formula / MW** | `C24H24ClFN2O` / **`410.91 g/mol`** (mesylate: `507.02 g/mol`) | FDA GSRS; ChEMBL |
| **Physicochemical** | `aLogP = 6.58`, `TPSA = 41.99 Å²`, `HBD = 1`, `HBA = 2`, `RTB = 4`, `QED = 0.53` | ChEMBL (`CHEMBL4297598`) |
| **Commercial / OTC** | **Investigational only; NOT FDA/EMA approved, NOT OTC, no generic.** BMS ceased clinical supply (two long-term GBM survivors discontinued after 33 and 47 mo due to loss of manufacturer availability, `PMID:42189896`). Research chemical vendors exist (unverified GMP). | `PMID:42189896`; CT.gov |

**Structural Flag:** `aLogP = 6.58` violates Lipinski/Ro5 lipophilicity guidelines, driving extreme plasma protein binding (`≥99.7%`), tissue accumulation, and oxidative metabolic liability. Worse, BMS-986205 bears a **`4-chloroaniline` amide toxicophore** (`-C(=O)Nc1ccc(Cl)cc1`) and a **quinoline** prone to oxidative metabolism (`PMID:34267885`).

---

## 2. Novelty & Target-Binding Assessment (NLRP3, `CHEMBL1741208` / UniProt `Q96P20`)

* **Literature Novelty (Zero Direct Hits):** EuropePMC Title/Abstract queries for `("BMS-986205" OR "linrodostat" OR "ONO-7701") AND ("NLRP3" OR "inflammasome" OR "pyroptosis")` returned **0 hits**; PubMed pre-fetch novelty returned `[]`. No biochemical, biophysical, or cellular NLRP3 assay data exist for `CHEMBL4297598` or `CHEMBL4161733` in ChEMBL (0 of 87 bioactivities target `CHEMBL1741208`).
* **Docking & Structural Context:** Consensus score **`−9.433 kcal/mol`** (`conf1 −9.886`, `conf2 −8.980 kcal/mol`; MD `STABLE_BINDER`, RMSD `1.236 Å`, `−37.8 kcal/mol`) maps to the canonical NACHT allosteric pocket (`ALA227`, `ALA228`, `MET408`, `PHE410`, `ILE411`, `ARG578`, `GLN624`, `LEU628`, `MET661`, `ASP662`) defined by MCC950/CRID3 and NP3-146 co-crystal/cryo-EM structures (PDB `7ALV` `PMID:34687713`; PDB `7PZC` `PMID:35114687`; PDB `8ETR` `PMID:36279149`). Scaffold similarity is low (`max_tanimoto = 0.2778`), and BMS-986205 lacks the acidic sulfonylurea/diaryl-urea anchor characteristic of validated nanomolar NACHT inhibitors (e.g., MCC950, `CHEMBL3183703`, SPR `Kd = 38 nM` [`PMID:37756547`], human MDM `IC50 = 8.0–8.1 nM`, shifting to **`1,300 nM` in human whole blood** [`CHEMBL5356996`]).
* **Pathway Confounding Warning:** BMS-986205 is a **first-in-class suicide/apo-heme-displacing inhibitor of human IDO1 (`CHEMBL4685`)** (`PMID:30347977`; `PMID:33298590`). IDO1/kynurenine axis modulation alters immunometabolism, NF-κB/AHR signaling, and T-cell/MDSC states; indirect downstream cytokine changes cannot be ascribed to direct NLRP3 binding without orthogonal SPR/ITC and MCC950-controlled inflammasome assays.

---

## 3. Primary & Off-Target Pharmacology (`CHEMBL4161733` / `CHEMBL4297598`)

| Target (`ChEMBL ID`) | Readout | Value | Assay / Source |
| :--- | :--- | :--- | :--- |
| **IDO1 (`CHEMBL4685`)** | Cellular `IC50` | **`0.23–4.2 nM`** | HeLa/SKOV3 kynurenine (`CHEMBL6115019`, `PMID:29220788`, `PMID:33603977`, `PMID:33738077`); outlier HEK293 `1.1–1.7 µM` in external labs |
| **IDO1 (`CHEMBL4685`)** | Human whole blood `IC50` | **`9.0–47 nM`** | IFNγ/LPS HWB (`PMID:33603977`, `PMID:33333163`) |
| **IDO1 (`CHEMBL4685`)** | Recombinant SPR `Kd` | **`20.7 nM`** (BLI `470 nM`) | `CHEMBL6115019`, `CHEMBL5150051`; `ΔTm = +19.0 °C` at 5 µM (`PMID:33333163`) |
| **Human T-eff MLR** | Functional `EC50` | **`2.0 nM`** | T-cell/DC proliferation (`PMID:33738077`) |
| **TDO (`CHEMBL2140`)** | `IC50` | `3,900 nM` (HEK); `>10,000 nM` | >900–2,000× selective over TDO (`PMID:33333163`, `PMID:33883013` notes `>20 µM`) |
| **CYP2C9 (`CHEMBL3397`)** | `IC50` | **`730 nM`** (`pChEMBL 6.14`) | Direct inhibition (`PMID:33333163`) — DDI alert |
| **CYP2C8 (`CHEMBL3721`)** | `IC50` | **`2,000 nM`** (`pChEMBL 5.70`) | Direct inhibition (`PMID:33333163`) |
| **CYP3A4 (`CHEMBL340`)** | `IC50` | **`5,100 nM`** (`pChEMBL 5.29`) | Direct inhibition (`PMID:33333163`) |
| **CYP2D6 (`CHEMBL289`)** | `IC50` | `>10,000 nM` | `PMID:33333163` |
| **hERG / KCNH2 (`CHEMBL240`)** | Patch-clamp @ 10 µM | **`38%` inhibition** | Implied Hill(`n=1`) `IC50 ≈ 16.3 µM` (`PMID:33333163`) |
| **Cytotoxicity (CCK8, 3 d)** | `IC50` | **`18.65 µM`** (MDA-MB-231), **`23.15 µM`** (CT26) | `CHEMBL6115019` |

*(Note: BMS-986205 acts as a suicide inhibitor of apo-IDO1: binding induces partial unfolding, heme release, and rearrangement into a bent high-affinity state [`PMID:30347977`], yielding **persistent IDO1 ablation at single-digit nM free plasma levels**.)*

---

## 4. Quantitative Human Oral PK & Free-Concentration Realism

**Preclinical PK & Oral Bioavailability (`%F`):** In rats, dogs, and cynomolgus monkeys (0.5 mg/kg IV), `CL` = `27 / 25 / 19 mL/min/kg`, `Vss` = `3.8 / 5.7 / 4.1 L/kg`, `t1/2` = `3.9 / 4.7 / 6.6 h`, and **`%F = 4% (rat), 39% (dog), 10% (cyno)`** (`PMID:33883013`, Table 3). Human absolute `%F` was evaluated via `[13C7,15N]` microdose IV in `NCT03374228` (`n = 7`, no results posted) using the validated LC-MS/MS assay (`PMID:30553110`), so **exact human `%F` is not publicly disclosed**. First-pass metabolism includes **amide hydrolysis to `4-chloroaniline` and downstream metabolites** (`PMID:35839627`), plus oxidative quinoline vulnerability (`PMID:34267885`). Human hepatocyte `CL_int = 4.5 µL/min/10⁶ cells` (`t1/2 = 2.55 h`, `PMID:33316404`).

**Human Plasma Protein Binding (`PPB`):** **`99.7%` bound (`fu = 0.003`, `PMID:33333163`)** and **`<0.1%` free (`fu < 0.001`, `PMID:34267885`)** in independent BMS reports.

**Observed Human Steady-State PK (`NCT02658890`, Cycle 0 Day 14, Geometric Mean, `MW = 410.91 g/mol`):**

| Oral Dose QD (+ Nivo) | `Cmax` D14 (ng/mL) | `Cmax,total` (nM) | `AUC(τ)` (h·ng/mL) | `CL_T/F` (L/h) | `AI_AUC` (`t1/2,eff`) | `Cmax,u` (`fu=0.003` / `<0.001`) | `Cmax,u / Kd_est`* |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **25 mg QD** (`OG000`) | 152.1 (CV 33%) | 370.1 nM | 2,079 | 12.0 | 2.97 (~40.5 h) | **1.11 / <0.37 nM** | 0.009 / <0.003 |
| **50 mg QD** (`OG001`) | 220.2 (CV 44%) | 535.9 nM | 2,531 | 19.8 | 2.38 (~30.5 h) | **1.61 / <0.54 nM** | 0.013 / <0.004 |
| **100 mg QD** (`OG002`, Ph3) | 475.7 (CV 32%) | **1,157.8 nM** | 4,950 | 20.2 | 2.29 (~29.0 h) | **3.47 / <1.16 nM** | **0.029 / <0.010** |
| **200 mg QD** (`OG003`, MTD) | 1,091.5 (CV 50%) | 2,656.4 nM | 13,073 | 15.3 | 2.36 (~30.2 h) | **7.97 / <2.66 nM** | 0.065 / <0.022 |
| **400 mg QD** (`OG004`, >MTD) | 1,912.7 (CV 61%) | 4,654.7 nM | 19,473 | 20.5 | 1.90 (~22.3 h) | **13.96 / <4.65 nM** | 0.115 / <0.038 |

*\*Idealized docking `Kd = exp(−9.433 / 0.5924) = 121.8 nM` at 298.15 K (`conf1 −9.886` → `56.7 nM`, `conf2 −8.980` → `261.6 nM`). Docking scores are empirical, NOT experimental `Kd`. Median `Tmax` at D14 = `3.0–4.0 h`.*

**Critical PK/PD Math & Target Selectivity Inversion:**
1. **NLRP3 Under-Engagement:** At the Phase 3 dose (`100 mg QD`), **`Cmax,u = 1.16–3.47 nM` is 35-fold to >105-fold below** even the optimistic idealized docking `Kd` (`121.8 nM`). Factoring realistic whole-blood shift (MCC950 shifts ~160× from 8 nM MDM to 1,300 nM HWB, `CHEMBL5356996`), effective NLRP3 target coverage would require **orders-of-magnitude supratoxic doses**.
2. **Guaranteed IDO1 On-Target Ablation:** At `100 mg QD`, `Cmax,total` (`1,158 nM`) is **25–129× above IDO1 human whole-blood `IC50` (9–47 nM)**, and `Cmax,u` (`3.47 nM`) exceeds cellular `IC50` (`0.23–2.8 nM`) by **1.2–15×** — confirmed clinically by **`−46.6%` (50 mg), `−56.4%` (100 mg), and `−44.7%` (200 mg) serum kynurenine suppression** (`NCT02658890`, `OM[17]`). Long effective half-life (`t1/2,eff ≈ 29–40 h` from `AI_AUC = 2.29–2.97`; substantial trough buildup up to `112–373 ng/mL` at D14) precludes rapid washout.
3. **CNS / BBB Penetration:** No quantitative human CSF/`Kpuu` data are published; despite low `TPSA` (`42 Å²`) and `HBD = 1`, extreme `PPB` (`≥99.7%`) and `aLogP = 6.58` limit unbound brain exposure. Note `NCT04047706` (GBM) tested it clinically without reported CSF levels (`PMID:42189896`).

---

## 5. Clinical Safety, Toxicity & Translational Liability Audit

| Safety Domain | Evidence & Quantitative Signal | Source / Attribution Caveat |
| :--- | :--- | :--- |
| **Toxic Reactive Metabolite** | **Forms `4-chloroaniline` (PCA) and downstream metabolites in vivo** — explicitly flagged as a toxicity concern requiring dual-mode LC-MS/MS bioanalysis. PCA undergoes hemoglobin N-oxidation → **methemoglobinemia** (`PMID:6412761`), hepatotoxicity, splenotoxicity, nephrotoxicity & covalent binding (`PMID:9928626`); primary aromatic amines carry carcinogenicity concerns (`PMID:35341833`). | `PMID:35839627` (direct BMS-986205 finding) |
| **Methemoglobinemia** | `Methaemoglobinaemia`: 2/626; `Blood methaemoglobin present`: 6/626 (total **8/626** non-serious AEs); prior clinical reports cited in `PMID:42189896` (Siu et al. CT116). Consistent with arylamine metabolite formation. | `NCT02658890`; `PMID:42189896` |
| **Hepatotoxicity / DILI (Hy's Law Range)** | In `NCT02658890` (`n = 587` lab-evaluable, +nivo ±ipi): **ALT/AST >3× ULN: 119 (20.3%)**; **>5×: 82 (14.0%)**; **>10×: 34 (5.8%)**; **>20×: 15 (2.6%)**; **T.Bili >2× ULN: 27 (4.6%)**; **Concurrent ALT/AST >3× + T.Bili >2× ULN (30 d): 19 (3.2%)**. SAEs: autoimmune hepatitis (9), immune-mediated hepatitis (7), **DILI (2)**, hepatic failure (1), cholestatic hepatitis (1). In `NCT04047706` (GBM Ph1), **grade 3 transaminase elevations were DLTs** at 50 mg (2 pts) and 100 mg (2–3 pts; abstract vs. body text discrepancy), lowering RP2D to 50 mg QD. `NCT02935634`: hepatic failure SAE=2, autoimmune hepatitis SAE=4. `NCT03695250` (HCC, `n=8`): ALT/AST ↑ in 3/8 each. | `NCT02658890`, `PMID:42189896`, `NCT02935634`, `NCT03695250`. *Caveat: ICI co-therapy confounds monotherapy attribution, but dose-dependent DLTs implicate BMS-986205.* |
| **Trial Terminated for Toxicity** | **`NCT03854032`** (Ph2 HNSCC, `n = 65`): *"Study was terminated early due to toxicity concerns by the Sponsor."* SAEs: **Arm A (BMS-986205 + nivo) = 6/31 (19.4%)** vs. nivo-only **1/11 (9.1%)** & **1/23 (4.3%)** — **2.1–4.5× higher SAE rate**. | ClinicalTrials.gov v2 (`NCT03854032`) |
| **SCAR / Cutaneous** | **Stevens-Johnson syndrome (SAE: 1/626)**; **DRESS (SAE: 1/626)**; rash 74/626, maculopapular rash 36/626 (`NCT02658890`). | Confounded by nivo ± ipi; severe immunotoxicity risk |
| **hERG / QT Prolongation** | hERG **`38%` block @ 10 µM** (est. `IC50 ≈ 16.3 µM`): **4,700×** margin vs. `Cmax,u` (3.47 nM) at 100 mg, **but only 14× vs. `Cmax,total` (1.16 µM)** and **3.5× at 400 mg**. Clinical `ECG QT prolonged` (non-serious): `NCT02658890` (2), `NCT02935634` (3), `NCT02750514` (4). | `PMID:33333163`; CT.gov v2 |
| **CYP DDI Liability** | `CYP2C9 IC50 = 730 nM`, `CYP2C8 = 2,000 nM`, `CYP3A4 = 5,100 nM`. Systemic `R1 = 1 + Cmax,u/IC50 ≈ 1.005` (`100 mg`, `fu=0.003`; low if unbound governs), **but theoretical `[I]gut` (100 mg/250 mL = 973 µM) exceeds `IC50` by 1,333× (CYP2C9) and 191× (CYP3A4)** (mitigated by poor aqueous solubility). | `PMID:33333163` |
| **Immune-Tolerance & Clinical Status** | Chronic systemic IDO1 ablation (`PMID:39670852`) disrupts mucosal/hepatic/maternal tolerance; overall Gr 3/4 AEs in `NCT02658890` were **50.1–63.4%** (MTD 200 mg, +nivo ±ipi). `NCT03417037` (Ph3 HNSCC) withdrawn (business); `NCT03661320` (Ph3 ENERGIZE, `n = 855`, `PMID:31823654`) completed Feb 2026 without posted results; `NCT03329846` (Ph3 melanoma) capped at `n = 20`. | `PMID:39670852`; CT.gov v2 |

---

## 6. Regimen Fit & Strategic Recommendation

* **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** — Unacceptable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging-target repurposing due to (1) **in vivo `4-chloroaniline` reactive metabolite release** with confirmed human **methemoglobinemia**, (2) **dose-limiting grade 3 transaminitis & Hy's Law–range hepatotoxicity** plus Sponsor toxicity termination of `NCT03854032` (2.1–4.5× higher SAEs vs. nivolumab alone), (3) **≥100-fold inverted selectivity** (full irreversible IDO1 blockade at `1.2–3.5 nM` `Cmax,u` vs. `122 nM` idealized docking `Kd` for NLRP3), (4) **extreme lipophilicity/PPB (`aLogP = 6.58`, `PPB ≥ 99.7%`) and long accumulation (`t1/2,eff ≈ 29–40 h`)**, and (5) **discontinued clinical supply**.
* **Forward Path (Do NOT Repurpose):** Do not advance BMS-986205 into geroscience or NLRP3 translational studies. Prioritize purpose-built, non-arylamine, IDO1-sparing NACHT-pocket inhibitors (e.g., GDC-2394 analog space, `PMID:36279149`) with verified whole-blood NLRP3 potency, `Cmax,u/IC50 > 1`, and clean DILI/methemoglobinemia profiles.