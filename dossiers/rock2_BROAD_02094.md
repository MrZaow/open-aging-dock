# Primary Audit: Halopemide (`BROAD_02094`) vs. ROCK2 (`CHEMBL2973`)

## 1. Candidate & Target Summary
- **Compound**: Halopemide (`CHEMBL245621`, PubChem CID `65490`, CAS `59831-65-1`, developmental codes `R 34301` / `NSC 354856`)
- **Structure & Properties**: `O=C(NCCN1CCC(n2c(=O)[nH]c3cc(Cl)ccc32)CC1)c1ccc(F)cc1`; MW `416.88 g/mol`, XLogP `3.7` (ChEMBL ALogP `3.19`), PSA `70.13 Å²`, HBD `2`, HBA `4`, 5 rotatable bonds, 0 Lipinski violations, QED `0.6707`.
- **Target**: Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **Docking & Structural Novelty**: Consensus docking score `-10.352 kcal/mol` (`conf1 = -10.365`, `conf2 = -10.339`), `17` total contacts (`5` polar) across residues `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `GLY104_A`, `GLU105_A`, `ALA119_A`, `GLU170_A`, `ASP218_A`, `ASP232_A`. Structurally distinct from known ROCK2 ligands (`max_tanimoto = 0.2326`). **MD validation (`md_verdict`) is not yet performed (`null`).**
- **Clinical & Commercial Status**: Historical Phase 2 neuropsychiatric candidate (`max_phase = 2.0` in ChEMBL; 0 trials on ClinicalTrials.gov), never marketed. **Not OTC**; available solely as a research chemical (CAS `59831-65-1`, e.g., Cayman Chemical / Sigma-Aldrich).

## 2. Literature Novelty (PubMed / EuropePMC)
- **ROCK2 & Aging Novelty**: EuropePMC/PubMed queries show **zero published experimental data** linking halopemide to ROCK2 (`CHEMBL2973`) inhibition, RhoA/ROCK signaling, or lifespan/senescence modulation. Only downstream analogs (e.g., FIPI) appear in PLD-focused neurodegeneration or cancer studies (`PMID: 32345615`, `PMID: 35450377`). Thus, the ROCK2 aging hypothesis is computationally novel but **biochemically unverified**.

## 3. ChEMBL Pharmacology & Off-Target Burden
Halopemide carries potent, verified nanomolar primary pharmacology on unrelated targets that heavily confound systemic ROCK2 repurposing:
- **Dopamine D2 Receptor (`CHEMBL217`)**: `IC50 = 7.0 nM` (`pChEMBL = 8.15`, `PMID: 23445448`).
- **Phospholipase D1 (`CHEMBL2536` / `CHEMBL3308939`)**: `IC50 = 8.0–220.0 nM` (e.g., `IC50 = 21.0 nM`, `pChEMBL = 7.68`, `PMID: 19268584`; `IC50 = 11.0 nM`, `pChEMBL = 7.96`, `PMID: 19136975`).
- **Phospholipase D2 (`CHEMBL2734`)**: `IC50 = 280.0–1500.0 nM` (e.g., `IC50 = 300.0 nM`, `PMID: 19268584`; `IC50 = 310.0 nM`, `PMID: 19136975`, `PMID: 23445448`).
- **CNS / Monoamine Targets**: Weak inhibition of rat forebrain benzodiazepine binding (`IC50 = 16–25 µM`, `PMID: 6291472`), dose-dependent platelet 5-HT uptake blockade (`PMID: 39525`), and altered monoamine release (`PMID: 6108745`).
- **ROCK2 (`CHEMBL2973`)**: Zero experimental bioactivity records in ChEMBL.

## 4. Human PK, Bioavailability & Exposure vs. Affinity
- **Oral Bioavailability (`%F`) & PK Gaps**: Halopemide is orally active in humans (`PMID: 6398861`), with HPLC plasma assay methods reported (`PMID: 541408`), but **human absolute oral bioavailability (`%F`), terminal $t_{1/2}$, and plasma protein binding ($f_u$) are missing** from public datasets (structurally related analog FIPI shows ~18% oral `%F` in rodents).
- **Clinical Dosing & Plasma Cmax**: In a double-blind psychiatric trial (`PMID: 6398861`), patients received **`20 mg/day` (`2 × 10 mg`) to `40 mg/day` (`2 × 20 mg`)** orally without significant placebo-separated efficacy. Historical human clinical evaluations reported plasma levels of **`100–360 ng/mL`** (`~240–864 nM` total plasma concentration at MW `416.88`).
- **Exposure Margin**: Without measured human $f_u$ or biochemical ROCK2 `IC50`, unbound Cmax vs. target affinity cannot be established. Critically, any systemic free exposure reaching tens of nanomolar will saturate **DRD2 (`IC50 = 7.0 nM`)** and substantially inhibit **PLD1/2 (`21–310 nM`)**.

## 5. Clinical Safety & Regimen Classification
- **Extrapyramidal / CNS Liability**: Despite early reports suggesting low parkinsonism risk in humans (`PMID: 2984638`), halopemide (`10 mg/kg`) elicited **acute dyskinesias / extrapyramidal syndrome** in squirrel monkeys indistinguishable from haloperidol (`1.25 mg/kg PO`) (`PMID: 6798615`), alongside pituitary/brain D2 occupancy (`PMID: 29759`).
- **hERG & Hepatotoxicity**: No dedicated hERG (`CHEMBL240`) patch-clamp `IC50` exists in ChEMBL, though its butyrophenone/piperidinyl-benzimidazolone neuroleptic scaffold carries class-level QT-prolongation caution. ChEMBL (`CHEMBL3137667`) records `0%` acute hepatitis/cholestasis/cirrhosis flags alongside a `27%` moderate hepatotoxicity annotation.
- **PLD Chronicity Concern**: Review evidence (`PMID: 25661257`) indicates PLD1/2 inhibition is better suited to **acute rather than chronic** therapeutic settings.
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY`** (explicitly **disqualified as `CHRONIC_DAILY_CANDIDATE`** due to `7.0 nM` DRD2 antagonism, primate acute dyskinesia `PMID: 6798615`, chronic PLD1/2 inhibition concerns `PMID: 25661257`, and uncharacterized hERG risk). Requires biochemical ROCK2 `IC50`, MD validation, and hERG/selectivity profiling before advancement.