## Tier 1 Primary Audit: Dutasteride (`BROAD_01541`) → NLRP3 (`CHEMBL1741208`)

### 1. Computational Hit & Structural Novelty
- **Target**: Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`).
- **Ligand**: Dutasteride (`CHEMBL1200969`, PubChem `CID 6918296`, `CAS 164656-23-9`, MW `528.5 g/mol`, `XLogP = 5.4`, `QED = 0.4265`).
- **Docking & MD**: Strong consensus score of `-10.513 kcal/mol` (`conf1: -10.764`, `conf2: -10.262 kcal/mol`) with `16` contacts (`3` polar) engaging `ALA227_A`, `ALA228_A`, `GLY229_A` (Walker A / P-loop region), `MET408_A`, `ILE411_A`, `LEU413_A`, `ARG578_A`, `LEU628_A`, `MET661_A`, and `ASP662_A`. Confirmed `STABLE_BINDER` in MD (`md_rmsd_mean_A = 1.247 Å`, `md_interaction_kcal = -40.91 kcal/mol`) with high scaffold novelty (`max_tanimoto = 0.2041`).

### 2. PubMed & ChEMBL Novelty
- **Novelty Confirmed**: EuropePMC/PubMed title-abstract searches returned **0 hits** for `"dutasteride" AND "NLRP3"` and **0 hits** for `"dutasteride" AND "inflammasome"`. ChEMBL (`CHEMBL1200969`) contains **0 bioactivity records** against `CHEMBL1741208`.
- **Clinical Trials**: Sampled trials (`NCT07643220`, `NCT07417449`, `NCT00668642`, `NCT00701779`, `NCT00853697`) evaluate bioequivalence, benign prostatic hyperplasia (BPH), and prostate cancer—none test inflammasome modulation.
- **Biological Caveat**: A 2025 clinical observation (`PMID:39441013`) reported that dutasteride could be associated with exacerbation of prostatic inflammation in BPH patients, underscoring that anti-inflammatory translation is unproven.

### 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Targets**: Dual steroid 5α-reductase inhibitor with picomolar/low-nanomolar potency on `SRD5A2` (`CHEMBL1856`, `IC50 = 0.1 nM`) and `SRD5A1` (`CHEMBL1787`, `IC50 = 4.0 nM`).
- **Known Off-Targets**: Weak or high-nanomolar/micromolar activity in ChEMBL: `GlyR alpha-1` (`CHEMBL5845`, `EC50 = 330 nM`), `Keap1/Nrf2` (`CHEMBL3038498`, `IC50 = 2810 nM`), `BSEP` (`CHEMBL6020`, `IC50 = 29800 nM`, `AC50 = 14000.1 nM`), `hERG/KCNH2` (`CHEMBL240`, `AC50 = 30000 nM`), `ABCC2/3/4` (`IC50 = 133000 nM`), `3β-HSD` (`CHEMBL1744528`, `IC50 = 150000 nM`), and broad GPCR/nuclear receptor panels (`AC50 = 10000–30000 nM`).

### 4. Human Oral Bioavailability, PK & Exposure Realism
- **Absorption & Metabolism**: Human oral bioavailability is **~60%** (`40–94%`, `CHEMBL1141299` / `PMID:17870541` & FDA Avodart label), food-independent (`Tmax = 1–3 h`), with extensive hepatic metabolism via `CYP3A4`/`CYP3A5` (`CHEMBL340`). No phytosome/liposomal delivery is needed for absorption, though its nonlinear TMDD-influenced PK (`PMID:41366580`) yields a **3–5 week terminal `t1/2`** (~35 days) and detectable serum levels (`>0.1 ng/mL`) for 4–6 months post-cessation.
- **Unbound Plasma `Cmax` vs Predicted Affinity**: At the approved `0.5 mg/day` oral dose, single-dose total `Cmax` is `2.1–2.5 ng/mL` (`4.0–4.7 nM`), rising to steady-state total `Css ~40 ng/mL` (`~75.7 nM`) after ~6 months. Crucially, plasma protein binding is **>99.5%** (`fu < 0.005`, `Vd = 300–500 L`), yielding an **unbound steady-state plasma concentration (`Css,u`) of `<0.2 ng/mL` (`<0.38 nM`)**. Unless dutasteride inhibits NLRP3 at sub-nanomolar concentrations (`<=0.5 nM`, comparable to `SRD5A2`) or achieves substantial intracellular tissue accumulation, systemic unbound exposure is far below typical repurposing thresholds (`~10–1000 nM`).

### 5. Safety Profile & Regimen Classification
- **Low Organ/Cardiotoxicity Risk**: FDA-approved (`max_phase = 4.0`), `black_box_warning = 0`, `hERG AC50 = 30000 nM`, and `DILI_severity_class = 0.0` (`CHEMBL1909294` / `PMID:22194678`).
- **Major Endocrine & Teratogenic Liabilities**:
  - **Strict Pregnancy Contraindication**: Blocks DHT synthesis, causing male fetal genital abnormalities; transdermally absorbed from leaking capsules; requires **6-month blood donation deferral** after stopping.
  - **High-Grade Prostate Cancer & PSA Masking**: Reduces serum PSA by ~50% after 3–6 months and carries an FDA warning regarding increased incidence of high-grade prostate cancer (REDUCE trial, `PMID:42671204`).
  - **Endocrine Adverse Effects**: Sexual dysfunction, decreased libido, and gynecomastia (`PMID:39880789`, `PMID:41667130`).
- **Regimen Classification**: **`CHRONIC_DAILY_CANDIDATE` (strictly restricted to medically screened adult males; contraindicated in pregnancy/women of childbearing potential)** — `INTERMITTENT_PULSE_ONLY` is pharmacologically inapplicable because its 3–5 week `t1/2` produces continuous multi-month exposure even after single or spaced dosing. Not `REJECTED_CLINICAL_SAFETY` given its clean hERG/DILI profile and established chronic male clinical use, though unsuitable for unscreened or female longevity cohorts.

### 6. Lab & Commercial Access
- **CAS**: `164656-23-9` (FDA-approved AB-rated generic `0.5 mg` soft-gel capsules, widely available cheaply by **prescription only**, not OTC; research-grade powder available via standard chemical vendors).

### 7. Recommended Next Experiments
1. Cell-free NLRP3 (`Q96P20`) ATPase / thermal shift (DSF) assay and LPS+nigericin THP-1/BMDM IL-1β/pyroptosis dose-response (`0.1 nM – 10 µM`) to determine whether `IC50` reaches sub-nanomolar `Css,u` (`<0.38 nM`).
2. Compare against structurally related non-antiandrogenic scaffolds if micromolar `IC50` is observed, avoiding unnecessary systemic DHT blockade.