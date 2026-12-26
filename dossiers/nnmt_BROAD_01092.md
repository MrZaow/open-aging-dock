# OpenAgingLab Tier 1 Primary Audit: Chromocarb (`BROAD_01092`) vs. NNMT (`CHEMBL2346486`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Classification:** `CHRONIC_DAILY_CANDIDATE`
- **Candidate Summary:** Chromocarb (`BROAD_01092`, `CHEMBL83628`, PubChem `CID 2741`, `CAS 4940-39-0`, 4-oxo-4H-chromene-2-carboxylic acid) is a launched legacy European vasoprotective/venotonic drug (typically formulated as chromocarb diethylamine, e.g., *Fludarene* / *Campel*). It is completely novel against Nicotinamide N-methyltransferase (NNMT, `UniProt:P40261`, `CHEMBL2346486`), engages canonical cofactor/substrate pocket residues in docking and MD (`STABLE_BINDER`), and has a clean ChEMBL safety panel (`hERG AC50 > 30 uM`). However, it requires experimental validation because quantitative human oral `%F` and unbound plasma `Cmax` are absent from accessible PK abstracts, and its strongly acidic carboxylate (`pKa < 2.0`) poses intracellular permeability questions for cytosolic NNMT.

## 2. Target Rationale & Novelty Assessment
- **Aging Target Biology:** NNMT (`UniProt:P40261`, `CHEMBL2346486`, 593 ChEMBL bioactivity records) methylates nicotinamide (NAM) using SAM, depleting NAD+ salvage pools and dampening SIRT1 signaling. NNMT upregulation in aged skeletal muscle drives muscle stem cell senescence, whereas small-molecule NNMT inhibition restores regenerative capacity (`PMID:30753815`).
- **Literature Novelty:** **Novel.** Pre-fetched and live PubMed searches returned `0` publications linking chromocarb (`4940-39-0` / `chromone-2-carboxylic acid`) to NNMT. Structurally, chromocarb is distinct from known NNMT inhibitors (`max_tanimoto = 0.1778`).
- **Structural Binding & MD Metrics:**
  - Consensus docking score: **-9.063 kcal/mol** (`conf1 = -8.845`, `conf2 = -9.281 kcal/mol`, corresponding to a theoretical ~230 nM affinity if taken at face value).
  - MD simulation: **`STABLE_BINDER`** (`RMSD = 2.037 A`, interaction energy **-21.03 kcal/mol**), with **12 total contacts (5 polar)**.
  - **Pocket Verification:** Docked contacts (`TYR20_A`, `LEU164_A`, `ASP167_A`, `ALA168_A`, `ASP197_A`, `ALA198_A`, `SER201_A`, `TYR204_A`, `SER213_A`, `ALA247_A`) directly include UniProt `P40261`-annotated **SAM-binding residue Tyr20** and **nicotinamide-binding residues Asp197 and Ser213**.
  - **Caveat:** As a fragment-sized carboxylic acid (`MW 190.15`, 14 heavy atoms, `1` rotatable bond), chromocarb's docking/MD score may be inflated by ionic/H-bond interactions; no experimental NNMT `IC50`/`Ki` exists.

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL83628`)
Across **69 ChEMBL bioactivity records**, chromocarb shows a remarkably clean safety and receptor profile:
- **Cardiotoxicity & Broad Safety Panel:** Inactive (`AC50 > 30,000 nM` / `> 30 uM`) against **hERG (`CHEMBL240` / KCNH2)**, `DRD1`, `DRD3`, `HTR1A`, `HTR2B`, `ADRA1A`, `ADRA2A`, `CHRM1`, `CHRM2`, `OPRM1`, `HRH3`, `ADORA3`, `SLC6A2/3/4`, `ESR1`, `AR`, `PGR`, `KDR`, `PDE3A`, `PDE4A`, `ACHE`, `F2`, and `MAOA` (`CHEMBL1951`, consistent with `PMID:20382016` showing chromone-2-carboxylic acid is nearly inactive on hMAO-A/B). `PTGS1` (`CHEMBL221`) showed `AC50 = 23,852.8 nM` and `> 30,000 nM`.
- **Weak Biochemical Hits:** `CK2` (`CHEMBL3832943`, `IC50 = 5,980 nM`), `TDP1` (`CHEMBL1075138`, `Potency = 7,499.3 nM`), `USP2a` (`CHEMBL1293227`, `31,622.8 nM`), `JMJD2E` (`CHEMBL1293226`, `39,810.7 nM`), `PTP1B` (`CHEMBL335`, `IC50 > 1,000,000 nM`), and `HDAC6` (`CHEMBL1865`, <=10.17% inhibition).
- **Transporter Interaction (Flag):** Inhibited sodium fluorescein uptake via hepatic **OATP1B1 (`CHEMBL1697668`, 133.61%)** and **OATP1B3 (`CHEMBL1743121`, 93.0%)** at equimolar concentration, reflecting its anionic organic acid scaffold (`pKa_A1 < 2.0`, `CHEMBL2362975`).

## 4. Oral Bioavailability, Clinical PK & Dose Realism
- **Clinical Dosing:** Historically prescribed in Europe as chromocarb diethylamine 200 mg oral capsules (*Fludarene*, *Campel*) at **400–1,200 mg/day** (typically 200 mg 2–3x daily) for peripheral venous insufficiency (`PMID:6391359`, `PMID:3358250`) and diabetic retinopathy (`PMID:7332980`).
- **Absorption & Clearance:** Orally absorbed in humans; fasting morning vs. lunch dosing yielded bioequivalent `Cmax`, `tmax`, and `AUC` in 8 volunteers, whereas pre-dinner dosing delayed/reduced absorption (`PMID:3730530`). Distribution `t1/2` is ~47.4 min and elimination `t1/2` is ~**5.6 h**, with **77–80% excreted unchanged in urine** within 24–36 h—indicating minimal first-pass hepatic glucuronidation/sulfation or CYP loss.
- **PK/PD & Delivery Gap:** Exact numeric human `%F`, plasma protein binding (`fu`), and absolute unbound plasma `Cmax` (`nM`/`uM`) could not be confirmed from accessible primary PK abstracts. Moreover, with `pKa < 2.0` (`XLogP 1.6`, `PSA 67.51 A^2`, `QED 0.7392`), chromocarb is >99.9% ionized as a carboxylate at pH 7.4; passive cytosolic penetration to inhibit intracellular NNMT may be limited unless carrier-mediated, potentially requiring an ester prodrug or liposomal/derivative optimization if cellular potency lags biochemical potency.

## 5. Safety, Regimen Fit & Sourcing
- **Clinical Safety:** Longstanding human clinical use as a venoprotectant with only mild, infrequent GI discomfort reported, no DILI or black-box warnings, and `hERG AC50 > 30 uM` (`CHEMBL240`). Preclinical oral dosing (50–100 mg/kg/day) reduced exercise-induced oxidative stress (`PMID:11881979`) and post-vitrectomy retinal lipoperoxidation (`PMID:11878815`). Fits **`CHRONIC_DAILY_CANDIDATE`** if target engagement is confirmed.
- **Lab & Commercial Access:** `CAS 4940-39-0` (free acid) is cheaply available from standard chemical vendors (Sigma-Aldrich, MedChemExpress, InVivoChem). Not FDA-approved (`0` ClinicalTrials.gov records) and not a standard global OTC supplement, though legacy European *Fludarene* 200 mg formulations exist.

## 6. Recommended Next Steps
1. Run a biochemical human recombinant NNMT (`CHEMBL2346486`) `IC50` assay (both free acid and ester prodrug controls) to test whether the `-9.063 kcal/mol` pose translates to sub-10 uM enzymatic inhibition.
2. Measure cellular 1-methylnicotinamide (MNA) suppression and `NAD+` sparing in C2C12/human myoblasts to evaluate membrane permeability of the `pKa < 2.0` carboxylate.