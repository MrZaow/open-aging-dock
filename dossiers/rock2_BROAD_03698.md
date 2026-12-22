# Tier 1 Primary Audit: Ravoxertinib (GDC-0994) vs. ROCK2

## 1. Identity & Chemical Verification
- **Candidate**: Ravoxertinib (`GDC-0994`, `RG-7842`, `BROAD_03698`)
- **Identifiers**: `CAS: 1453848-26-4` | `PubChem CID: 71727581` | `CHEMBL3544964`
- **Canonical SMILES**: `CN1C(=CC=N1)NC2=NC=CC(=N2)C3=CC(=O)N(C=C3)[C@H](CO)C4=CC(=C(C=C4)Cl)F`
- **Physicochemical Profile**: `MW = 440.9 Da`, `XLogP = 2`, `RotatableBondCount = 6`, `QED = 0.4777`
- **Commercial / OTC Availability**: **Research-only / investigational oncology asset** (unapproved Phase 1 small molecule; supplied only as a biochemical reagent by chemical vendors; **not OTC** and not clinically approved).

## 2. Target, Docking & PubMed Novelty
- **Target**: Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, `UniProt: O75116`).
- **Docking & Structural Novelty**: `consensus_kcal = -9.846 kcal/mol` (`conf1_kcal = -9.624`, `conf2_kcal = -10.067`), forming `16` total contacts (`4` polar) across `ALA102_A, ALA119_A, ARG100_A, ASP232_A, GLU105_A, GLY101_A, GLY104_A, ILE98_A, LEU122_A, LEU123_A`. Scaffold novelty against known ROCK2 ligands is high (`max_tanimoto = 0.1905`).
- **PubMed Novelty**: Pre-fetched PubMed novelty query returned `0` hits linking ravoxertinib (`GDC-0994`) to `ROCK2`, cellular senescence, or aging.

## 3. Primary Pharmacology & Kinome Off-Target Liability
- **Primary Mechanism**: Ravoxertinib is a potent, ATP-competitive, highly selective **ERK1/2** inhibitor developed for MAPK-driven cancers, with biochemical potency of **`ERK2 (MAPK1) IC50 ≈ 0.3 nM`** and **`ERK1 (MAPK3) IC50 ≈ 1.1 nM`** (suppressing downstream `p90RSK` around `12 nM`).
- **Selectivity vs. ROCK2**: Kinome-wide selectivity profiling characterizes ravoxertinib as highly selective for ERK1/2 with negligible reported activity against unrelated kinases such as `ROCK2`. Consequently, the predicted docking score (`-9.846 kcal/mol`, roughly mid-nanomolar inferred affinity if realized) is **2+ orders of magnitude weaker than its sub-nanomolar primary ERK1/2 inhibition (`0.3–1.1 nM`)**. Any systemic exposure high enough to test putative ROCK2 engagement would maximally suppress ERK1/2 signaling in healthy tissues.

## 4. Human Pharmacokinetics & Exposure Gap
- **Clinical Trials**: Two completed Phase 1 oncology studies (`NCT01875705`, N=40 monotherapy, `PMID: 31848189`; `NCT02457793`, N=24 combination with MEK inhibitor cobimetinib).
- **Dosing & PK (`PMID: 31848189`)**: Administered orally at `50–800 mg` QD on an **intermittent oncology schedule (21 days on / 7 days off per 28-day cycle)**, with `400 mg` QD evaluated in an expansion cohort (`N = 19`). Plasma `Cmax` and `AUC` increased dose-proportionally with a mean terminal half-life of **`t1/2 ≈ 23 h`**.
- **Missing Quantitative PK**: Exact human absolute oral bioavailability (`%F`), gut-liver first-pass extraction, plasma protein binding (`fu`), and absolute unbound plasma `Cmax` (`nM`/`uM`) are not disclosed in available public summaries (and PubMed E-utilities PK queries hit `HTTP 429`).

## 5. Clinical Safety & Regimen Fit Classification
- **Observed Clinical Toxicities**: In `NCT01875705` (`PMID: 31848189`), dose escalation produced a **Grade 3 rash dose-limiting toxicity (DLT) at `600 mg`** alongside frequent drug-related adverse events: **diarrhea, rash, nausea, fatigue, and vomiting**. In `NCT02457793` (cobimetinib + GDC-0994 `200 mg`), overlapping and cumulative MAPK-pathway toxicities (GI toxicity, dermatitis acneiform/rash, fatigue, CPK elevations) severely constrained tolerability and dosing.
- **Longevity / Repurposing Risk**: Potent systemic ERK1/2 blockade (`IC50 0.3–1.1 nM`) disrupts epithelial turnover, skin barrier homeostasis, and normal proliferative signaling, making ravoxertinib clinically unsuitable for geroprotective `ROCK2` (`UniProt: O75116`) modulation.
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`** — investigational cytotoxic/cytostatic oncology ERK1/2 inhibitor with Phase 1 MAPK DLTs, no regulatory approval, unverified ROCK2 biochemical potency, and prohibitive on-target ERK1/2 toxicity.