<!-- task_key=deep_red_team:nnmt_NNMT_W1_01:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier — `NNMT_W1_01` (`nnmt_NNMT_W1_01`, Round 3)

**Verdict: `DOWNGRADE_RISK`** *(demote from `PROMISING_NOVEL` pending wet-lab orthogonal confirmation, MD, and ADMET/safety panel)*
**Target:** Human Nicotinamide *N*-methyltransferase (`NNMT`, `CHEMBL2346486`, UniProt `P40261`)
**Candidate SMILES:** `Cc1[nH]c2cc(Cl)ccc2c1C(=O)N` — **6-chloro-2-methyl-1*H*-indole-3-carboxamide**
**Formula / MW / Heavy Atoms:** `C10H9ClN2O` | **208.65 Da** | **14 HA** | `HBD=3`, `HBA(N+O)=3`, `RotB=1`, `Fsp3=0.10`, `TPSA≈58.9 Å²` | **0 PAINS/Brenk** *(prior triage)* | **QED=0.742**, **SA=2.09** | `ALogP` est. **~2.1–2.6** *(vs `CHEMBL42415` `ALogP=1.62` after replacing `2-COOH` with `2-CH3`; experimental logD pending)*

> **Executive Red-Team Finding:** Although **no exact blocking composition-of-matter or NNMT method-of-use patent claim** was retrieved (`PATENT_BLOCK` not triggered), `NNMT_W1_01` carries **four severe translational defects**: (1) **fatal mechanistic mismatch** with the docking templates (`9GVW`/`9GVM`, `PMID:40209950`) because an indole NH (`pKa ~16.6`) cannot replace the nucleophilic pyridine N required for NNMT turnover/product inhibition; (2) **implausibly inflated docking ligand efficiency** (`-8.832 kcal/mol` / `14 HA` = **`LE=0.631 kcal/mol/HA`**, implied `Kd≈336 nM` at 298 K) with **zero MD or wet-lab data**; (3) **acute paralog (`INMT`, `O95050`, 53% ID, native indolethylamine binder) and indole-scaffold off-target/assay-interference liabilities**; and (4) **absent Ames/hERG/DILI/CYP/PK data** alongside **0 clinical NNMT inhibitor trials**.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

Public database checks: **ChEMBL exact match = 0**; **EuropePMC/PubMed literature hits = 0** for exact IUPAC name; **PubChem API returned HTTP 429** during both prefetch and retry (so prior `CID:0` claim could **not** be re-verified live against PubChem; web search returned no indexed PubChem CID or Enamine/Sigma stock entry for the exact primary carboxamide).

| Reference / Source | Assignee / Origin | Chemical Scope / Relevance to `NNMT_W1_01` | FTO / Novelty Impact |
| :--- | :--- | :--- | :--- |
| **`WO2025149628A1`** | AstraZeneca AB | Piperidine NNMT inhibitors; cites azaindole/heterocyclic carboxamides (*J. Med. Chem.* 2022, 65:14642; `PMID:36288465`) in background | **Low direct block**, confirms crowded nicotinamide-pocket IP |
| **`WO2025129168A1`** | HHS / U. Chicago / Leidos / Schrödinger / Curia | Triazolone-piperidine oral NNMT inhibitors | **Low direct block** (distinct scaffold) |
| **`US20250017936A1`** | Purdue Research Foundation | Cell-potent bisubstrate NNMT inhibitors | **Low direct block** (bisubstrate chemotype) |
| **`WO2023129513` / `WO2021163583`** | Oncology/metabolic NNMT filings | Small-molecule NNMT inhibitor families | **Monitor Markush claims** (no exact hit retrieved) |
| **`US9085583B2` / `CA2862289C`** | Constellation Pharmaceuticals | Modulators of methyl-modifying enzymes; discloses **ethyl 6-chloro-2-methyl-1*H*-indole-3-carboxylate** intermediate | **Moderate prior-art / obviousness risk**; check dependent claims |
| **`EP2105164A1`/`B1`** | Affectis Pharmaceuticals AG | P2X7R antagonists (indole-3-carboxamide class) | Adjacent target IP (distinct indication/R-groups) |
| **`WO2012080271A1`** | Oncology filing | Dimeric IAP inhibitors (indole-3-carboxamide references) | Non-NNMT adjacent IP |
| **Prior acid `CAS 920023-47-8`** | Commercial building block | `6-chloro-2-methyl-1H-indole-3-carboxylic acid` (vendor-listed; 1-step amide precursor) | Weakens **composition-of-matter patentability** (routine amidation) |

**FTO Conclusion:** **No confirmed `PATENT_BLOCK`**, yet **full Markush-level legal opinion (CAS Registry/PatBase/Derwent SMILES search)** is mandatory before investment because broad heterocyclic carboxamide claims in `WO2023–2025` NNMT filings and `US9085583B2` methyltransferase intermediates sit directly adjacent. Independently, converting commercial acid (`CAS 920023-47-8`) or `CHEMBL42415` (`1992`) into a `C3-CONH2` fragment offers **weak inventive-step defensibility** unless dramatic unexpected NNMT potency is shown.

---

## 2. Structural Mechanism & Docking Physics Audit (`9GVW` / `9GVM`)

The docking templates **`9GVW`** (1.241 Å, `A1IPO` = `4-methoxy-2,3-dimethyl-pyridine`, `C8H11NO` + `SAH`) and **`9GVM`** (1.67 Å, `A1IPM` = `1,4-dimethyl-6-(methylamino)pyridine-3-carboxamide`, `C9H14N3O` + `SAH`) originate from **Akerud et al., *J. Biol. Chem.* 2025, 301(6):108492 (`PMID:40209950`, DOI `10.1016/j.jbc.2025.108492`)**.

1. **Missing Catalytic Turnover Mechanism:** `9GVW`/`9GVM` ligands are **turnover inhibitors**: cell-permeable nicotinamide analogs carrying a **nucleophilic `sp2` pyridine nitrogen** undergo on-target NNMT-catalyzed N-methylation to form **charged, tightly bound pyridinium product inhibitors**. `A1IPM` (`C9H14N3O`, `9GVM`) is the methylated product of **`CHEMBL5218573`** (`CNc1cc(C)c(C(N)=O)cn1`, `C8H11N3O`, `MW 165.20 Da`), which exhibits an **11-fold potency shift** from 20-min biochemical (`IC50=282 nM`, `pChEMBL 6.55`) to 24-h K562 cell assay (`IC50=25 nM`, `pChEMBL 7.60`, `doc=CHEMBL5214992`). By contrast, `NNMT_W1_01`'s indole NH (`pKa ~16.6`, lone pair aromatic-delocalized) is **non-nucleophilic and uncharged**, eliminating the turnover/cation-π gain.
2. **Scoring-Function Inflation vs True Fragment LE:** Reported consensus score **`-8.832 kcal/mol`** across **14 HA** yields:
   $$\Delta G = RT \ln K_d \implies K_d(298.15\text{ K}) = e^{-8.832/0.5925} = \mathbf{335.8\text{ nM}}\quad (K_d[310.15\text{ K}] = \mathbf{597.8\text{ nM}})$$
   $$\text{LE} = \frac{-\Delta G}{\text{HA}} = \frac{8.832}{14} = \mathbf{0.631\text{ kcal/mol/HA}}$$
   For a neutral, non-turnover bicyclic aromatic fragment (`Fsp3=0.10`), `LE=0.631` far exceeds typical non-covalent ceilings (`0.35–0.45 kcal/mol/HA`). Realistic expected potency is **`Kd ≈ 24–256 µM`** (`ΔG ≈ -6.30 to -4.90 kcal/mol`) — **72× to 762× weaker** than docking implies! Reported contacts (`TYR20`, `LEU164`, `ASP167`, `ALA168`, `ALA198`, `SER201`, `TYR203`, `TYR204`, `SER213`, `ALA247`) correctly lie inside the nicotinamide cavity, **but MD validation is absent** (`md_verdict=null`, `md_rmsd_mean_A=null`).
3. **Pocket Stereochemical Cliff:** In `CHEMBL5214992` (`PMID:36288465`), **`CHEMBL5220590`** (`NNMT-IN-4`, `(R)`-2-methyl-azaindoline-5-carboxamide, `MW 177.21`) achieves **`IC50=42 nM`** (biochem) / **`38 nM`** (K562), whereas its enantiomer **`CHEMBL5220577`** (`(S)`) drops to **`IC50 > 10,000 nM`** (**>238-fold cliff**). This demonstrates extreme steric intolerance incompatible with unvalidated placement of a bulky `6-chloro` fused benzene ring.

### Validated NNMT Reference Benchmark Comparison (`CHEMBL2346486`)

| Ligand / ChEMBL ID | Scaffold / Mechanism | MW (Da) / ALogP | `IC50` / `Ki` (NNMT) | Preclinical PK / Key Safety | Citation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`NNMT_W1_01`** *(candidate)* | `6-Cl-2-Me-indole-3-CONH2` / **non-turnover** | 208.65 / est. ~2.1–2.6 | **Untested** *(docked `Kd≈336 nM`, realistic `24–256 µM`)* | **No PK, no hERG/Ames/DILI, no MD** | Task JSON |
| **`JBSNF-000088`** (`CHEMBL4206972`) | `6-MeO-nicotinamide` / slow turnover | 152.15 / 0.19 | **1.8 µM** (h), **2.8 µM** (cyno), **5.0 µM** (m); `2.37 µM` (`CHEMBL4184280`) | `10 mg/kg PO`: `Cmax=3,568 ng/mL` (**23.45 µM**), `t1/2=0.4–0.5 h`, `CL=21 mL/min/kg`, `Vss=0.7 L/kg`, `F≈40–43%`; hERG `<30% @ 10 µM`, Ames (-), HepG2 clean `≤100 µM`, CYP `>20 µM` | `PMID:29483571` |
| **`JBSNF-000028`** | Tricyclic NAM-site analog | — | **33 nM** (h), 190 nM (cyno), 210 nM (m); cell `EC50=2.5 µM` | Off-target warning: **`~90%` MAO-A inhibition @ 10 µM**; hERG `<30% @ 10 µM`; CYPs clean | Literature panel |
| **`NNMT-IN-4` / cpd 38** (`CHEMBL5220590`) | `(R)`-2-Me-azaindoline-5-CONH2 / uncompetitive vs SAM | 177.21 / 0.54 | **42 nM** (biochem), **38 nM** (K562); `(S)` `CHEMBL5220577` **`>10 µM`** | `50 mg/kg PO`: `Cmax=22,500 ng/mL` (**126.98 µM**), `AUC=51,115 ng·h/mL`, `Tmax=0.25 h`, `t1/2=2.89 h`, `CL=36.1 mL/min/kg`; HLM 97% / MLM 93% | `PMID:36288465` (`CHEMBL5214992`) |
| **Precursor to `A1IPM`** (`CHEMBL5218573`) | `4-Me-6-MeNH-pyridine-3-CONH2` / turnover | 165.20 / 0.53 | **282 nM** (biochem) → **25 nM** (K562, 24 h) | `50 mg/kg PO`: `t1/2=1.79 h`; HLM 95% / MLM 85% | `CHEMBL5214992` / `PMID:40209950` |
| **`5-amino-1MQ`** (`CHEMBL4088008`, I⁻ salt) | Charged quinolinium / NAM-competitive | 286.12 (159.21 cation) / 1.25 | **1.2 ± 0.1 µM** (`pChEMBL 5.92`, `CHEMBL4011619`) | Selective vs COMT/DNMT1/PRMT3/NAMPT/SIRT1; 3T3-L1 toxicity emerges `>100–300 µM` | `PMID:29155147` |
| **`CHEMBL5194905`** | Peptide-derived azaindole-piperidine | — | **1.1 nM** (biochem) / **0.40 µM** (cell) | Requires extended pocket contacts (`Tyr11`/`Tyr86`), absent in 14-HA fragment | `PMID:35904556` (`CHEMBL5137077`) |
| **Bisubstrate / Macrocycle** (`CHEMBL4553052` / `CHEMBL5408922` / `CHEMBL4867273`) | SAM+NAM bisubstrates / macrocyclic peptide | >450–1200 | **`Ki 0.19 nM` / `1.2 nM` / `IC50 0.15 nM`** | Polarity/permeability limits; sets potency ceiling | `PMID:31589440`; `37523719`; `34267879` |

---

## 3. ChEMBL Similarity (`≥0.70` Tanimoto) & Substructure Selectivity Flags

- **ChEMBL Similarity (`Cc1[nH]c2cc(Cl)ccc2c1C(=O)N`):** **`0` hits at `≥0.70` Tanimoto**; **`1` hit at `≥0.60`** (`CHEMBL42415`, `65.8%`); **`7` hits at `≥0.50`** (`CHEMBL1985792` `57.8%`, `CHEMBL244988`, `CHEMBL4576553`, `CHEMBL3622732`, `CHEMBL4779208`, `CHEMBL1321238` all `50.0%`).
- **Exact-Scaffold Substructure Hits (`16` compounds in ChEMBL):**

| ChEMBL ID (Sim / Substruct) | Target (`ChEMBL ID`) | Potency | Structural Caveat & Translational Flag | Citation |
| :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL42415`** (65.8% sim; `2-COOH` parent) | NMDA1 glycine site (`CHEMBL330`) | **`IC50 = 810 nM`** (`pChEMBL 6.09`) | Carboxylate removed in `NNMT_W1_01` (lowers NMDA risk, but **counter-screen required**) | `CHEMBL1126381` (*BMCL* 1992, 2:1627; `10.1016/S0960-894X(00)80444-8`) |
| **`CHEMBL232045` / `CHEMBL397259` / `CHEMBL234947`** (substruct) | **5-HT2C (`CHEMBL225`) / 5-HT2B (`CHEMBL1833`) / 5-HT2A (`CHEMBL224`)** | `Ki` **4.0–6.3 nM** (2C); **158–200 nM** (2B); **251–501 nM** (2A) | Bear basic amine side-chains, absent here, but **5-HT2B valvular heart disease** liability mandates GPCR SafetyScreen | `PMID:17079142` (`CHEMBL1146275`) |
| **`CHEMBL6171688` (+6 analogs)** (substruct) | Autotaxin / ENPP2 (`CHEMBL3691`) | **`IC50 = 1.08–146.7 nM`** | Carry carboxylic/hydroxamic acid anchors; lower direct risk; include in panel | ChEMBL substructure query |
| **`CHEMBL4441927`** (substruct) | ALOX15 (`CHEMBL2903`) | `IC50 = 2,870 nM` (`pChEMBL 5.54`) | Lipoxygenase cross-reactivity watch (`2-COOEt` + lipophilic amide) | `PMID:30964295` (`CHEMBL4385612`) |
| **`CHEMBL1603093`** (substruct, `N-OH` indole) | Lysosomal α-glucosidase (`CHEMBL2608`) | `Potency = 19,953 nM` (`pChEMBL 4.70`) | Minor weak hit | `CHEMBL1201862` |

- **Critical Paralog Risk — `INMT` (`O95050`) & `PNMT` (`P11086`):** Human `INMT` shares **~53% identity** (`~67%` similarity) with `NNMT`, preserving **`Tyr20` and `Tyr204`**, while `PNMT` shares **~38–39% identity**. Because **`INMT` natively N-methylates indolethylamines**, the **indole core of `NNMT_W1_01` creates a heightened paralog off-target risk** (`INMT` > `PNMT` > `COMT`) compared with pyridine/azaindoline leads.
- **Cannabinoid (`CB1`/`CB2`) & `MAO-A` Class Risk:** `6-Cl` / `2-Me` indole-3-carboxamides overlap generic synthetic-cannabinoid motifs (typically needing *N1*-alkyl + bulky amide, hence lower direct affinity, yet mandatory `CB1`/`CB2` counter-screen) and `MAO-A` (cf. `JBSNF-000028` ~90% @ 10 µM!).

---

## 4. Assay Interference, Reactive Metabolites, ADMET & `Cmax,u` Safety Math

- **Assay Interference (High Risk):** Indole-3-carboxamides are **known risk scaffolds in coupled bioluminescent assays (e.g., `MTase-Glo` / Ultra-Glo luciferase)**—used directly in `CHEMBL5214992`—via luciferase inhibition or auxiliary-enzyme competition, generating false positives. The indole chromophore (~280/340 nm) also risks **fluorescence quenching/autofluorescence**, and flat lipophilic rings (`Fsp3=0.10`) require **0.01% Triton X-100 / DLS aggregation checks**. **Mandatory:** enzyme-free `+SAH` counter-screen + direct **LC-MS/MS / HILIC `1-MNA`/`SAH` quantification**.
- **Reactive Metabolites / CYP / Toxicity:** Indoles are substrates for **CYP1A2/2E1/3A4** (risk of 2,3-epoxidation / oxidative bioactivation / aromatic hydroxylation; partially tempered by electron-withdrawing `3-CONH2` and `6-Cl` vs skatole `3-methylindole`). **Ames, micronucleus, HepG2/DILI, hERG/Nav1.5, and TDI-CYP data are 100% absent.** Baseline structural hERG affinity is likely low-to-moderate (neutral, `MW 208.65 Da`, lacks basic amine), **but margin fails completely if potency is weak**.
- **Clinical & Aging Translation:** **ClinicalTrials.gov v2 = 0 interventional NNMT inhibitor trials** (`NCT04052464`, `NCT01144169` are non-NNMT-drug biomarker/hydroxychloroquine studies). Preclinical aging efficacy (muscle stem-cell reactivation, sarcopenia grip strength) is largely anchored to `5-amino-1MQ` / `JBSNF-000088`. **Chronic systemic risk:** perturbation of **one-carbon / SAM:SAH ratio / homocysteine** homeostasis and complex-I/dopaminergic vulnerability (brain NNMT linked to endogenous `MPP+`-like methylated `TIQ`/`β-carbolines` and `NAD+` salvage; `TPSA≈58.9 Å²` sits near passive BBB permeation borderline).

### Parametric Unbound Exposure (`Cmax,u`) & Redfern 30× hERG Safety-Margin Math

*No experimental `fu,p` or `Cmax` exists for `NNMT_W1_01`.* Benchmarking against preclinical oral `Cmax` of **`JBSNF-000088`** (`10 mg/kg PO`: `23.45 µM`) and **`NNMT-IN-4`** (`50 mg/kg PO`: `126.98 µM`), plus target-engagement occupancy for **80% inhibition (`Cmax,u = 4 × IC50`)**:

| True `NNMT` `IC50` Assumption | Required `Cmax,u` for 80% Occupancy (`4×IC50`) | Min. `hERG IC50` for Redfern `30×` Margin (`30×Cmax,u`) | Exposure Feasibility Assessment |
| :--- | :--- | :--- | :--- |
| **`0.04 µM`** (`NNMT-IN-4` benchmark) | `0.16 µM` | `≥ 4.8 µM` | Achievable safely (`NNMT-IN-4` analog class) |
| **`0.336 µM`** *(raw docking `Kd`, unlikely)* | `1.34 µM` | `≥ 40.3 µM` | Tight; requires clean patch-clamp `hERG >50 µM` |
| **`1.8 µM`** (`JBSNF-000088` benchmark) | `7.20 µM` | `≥ 216 µM` | Difficult if `fu < 0.3`; solubility/DILI pressure |
| **`10 µM`** *(optimistic non-turnover hit)* | `40.0 µM` | `≥ 1,200 µM` | **Translational failure** (dose/DILI/off-target collapse) |
| **`50 µM`** *(realistic 14-HA fragment LE≈0.42)* | `200.0 µM` | `≥ 6,000 µM` | **Unviable** as drug without >100× lead optimization |

*Sensitivity at human-like oral `Cmax,tot = 2.0 µM` (`fu=0.05 / 0.10 / 0.30`):* `Cmax,u = 0.10 / 0.20 / 0.60 µM` → **0.002×–0.012×** coverage of a realistic `50 µM` fragment `Kd` (vs only **0.3×–1.8×** even at the inflated `0.336 µM` docking `Kd`).

---

## 5. Consolidated FTO & Liability Gate Matrix

| Axis | Rating | Key Verified Evidence / Gap | Required Gate Experiment |
| :--- | :--- | :--- | :--- |
| **Patent / FTO** | **AMBER** | 0 exact NNMT blocks (`WO2025149628A1`, `WO2025129168A1`, `US20250017936A1`), but adjacent `US9085583B2` intermediate & commercial `CAS 920023-47-8` | Full Markush SMILES FTO search (PatBase/CAS/Derwent) |
| **Mechanism & Potency** | **RED** | Indole NH (`pKa ~16.6`) lacks `9GVW`/`9GVM` turnover N (`PMID:40209950`); inflated `LE=0.631`; no MD | **≥100 ns MD + FEP**; direct **LC-MS/MS `1-MNA`/`SAH` `IC50`**, SPR `Kd`, `MTase-Glo` `+SAH` control, turnover MS check |
| **Selectivity / Off-Target** | **RED** | **`INMT` (`O95050`, 53% ID)** indole risk; `CHEMBL42415` NMDA `810 nM`; `5-HT2B` `158–200 nM` analogs; `MAO-A` benchmark warning | `INMT`/`PNMT`/`COMT` selectivity + SafetyScreen44 (`5-HT2B`, `CB1/2`, `NMDA-glycine`, `MAO-A`, `ENPP2`, `ALOX15`) |
| **ADMET / Reactive Metab.** | **AMBER–RED** | Indole CYP bioactivation potential; zero `fu,p`, solubility, HLM/MLM, permeability data | Kinetic solubility, `logD7.4`, HLM/MLM + **GSH/KCN trapping**, CYP/TDI panel, `fu,p` (mouse/human) |
| **AMES / hERG / DILI / QT** | **RED (untested)** | 0 experimental tox data; Redfern `30×` floor unachievable if `IC50 ≥ 10 µM` | Mini-Ames, HepG2/primary-hepatocyte ATP DILI (`≤100 µM`), manual patch-clamp `hERG`/`Nav1.5`, **14-day chronic SAM/SAH/Hcy PD** |

**Recommendation:** Downgrade to **`DOWNGRADE_RISK`**. Synthesize (or source) alongside **controls `NNMT-IN-4` (`CHEMBL5220590`) and `JBSNF-000088` (`CHEMBL4206972`)** and test **only** via non-coupled LC-MS/MS + SPR + `INMT` selectivity before allocating MD/in vivo budget. Do not advance unless experimental `hNNMT IC50 ≤ 1 µM`, `INMT`/`PNMT` selectivity `≥ 30×`, no turnover/artifact confound, and `Cmax,u` achieves `≥ 30×` hERG margin.