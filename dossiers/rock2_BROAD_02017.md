# Tier 1 Primary Audit: GSK163090 (`BROAD_02017`) for ROCK2 (`CHEMBL2973`)

## 1. Executive Verdict & Novelty
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Target & Candidate**: **GSK163090** (`CHEMBL1631540`, PubChem `CID 11292933`, `CAS 844903-58-8`) docked against **Rho-associated protein kinase 2 (ROCK2)** (`CHEMBL2973`, UniProt `O75116`).
- **Docking & Structural Novelty**: Consensus docking affinity is **-10.707 kcal/mol** (conf1 `-10.495`, conf2 `-10.920 kcal/mol`; `17` total contacts, `2` polar contacts across `ALA119_A, ARG100_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, ILE98_A, LEU123_A, LEU221_A`; `QED = 0.6937`; `max_tanimoto = 0.2381`). No MD simulation (`md_verdict: null`) has been run.
- **Literature & Assay Novelty**: EuropePMC searches returned **0 hits** for `GSK163090 AND (ROCK2 OR aging OR senescence)`, and ChEMBL contains **0 bioactivity records** linking `CHEMBL1631540` to `CHEMBL2973` (ROCK2). Thus, the ROCK2/aging repurposing hypothesis is computationally novel, but experimentally unverified.

## 2. ChEMBL Pharmacology & Off-Target Liability (`CHEMBL1631540` / `PMID:21053897`)
GSK163090 was developed by GlaxoSmithKline as an orally active, selective pan-5-HT1 autoreceptor antagonist for major depressive disorder (MDD) (`PMID:21053897`, `CHEMBL1629528`). Known human/mammalian affinities demonstrate potent CNS and vascular off-target engagement relative to any putative ROCK2 activity:
- **Primary 5-HT1 Antagonism**: 5-HT1D (`CHEMBL1983`, `Ki = 0.20 nM`), 5-HT1A (`CHEMBL214`, `Ki = 0.40 nM`), 5-HT1B (`CHEMBL1898`, `Ki = 3.16 nM`), each with `0.0` intrinsic activity.
- **Adrenergic & Monoamine Off-Targets**: Rat alpha-1A (`CHEMBL319`, `IC50 = 25.12 nM`) and alpha-1B (`CHEMBL315`, `IC50 = 25.12 nM`) adrenergic receptors; 5-HT7 (`CHEMBL3155`, `Ki = 158.49 nM`); D3 (`CHEMBL234`, `Ki = 199.53 nM`); D2 (`CHEMBL217`, `Ki = 501.19 nM`); 5-HT2B (`CHEMBL1833`, `Ki = 501.19 nM`); rat SERT (`CHEMBL313`, `Ki = 794.33 nM`); 5-HT2A (`CHEMBL224`, `Ki = 1000 nM`); 5-HT2C (`CHEMBL225`, `Ki = 1585 nM`).
- **Implication**: Because GSK163090 saturates 5-HT1D/1A/1B in the sub-nanomolar to low-nanomolar range and inhibits alpha-1A/1B at `25.12 nM`, ROCK2 repurposing without substantial selectivity inversion would carry high CNS serotonergic and orthostatic hypotensive liability unless ROCK2 potency were unexpectedly sub-nanomolar.

## 3. Human Pharmacokinetics, Bioavailability & Exposure vs. Predicted Affinity
- **Physicochemical & ADME Profile**: MW `415.54` g/mol, `XLogP = 3.4`, `5` rotatable bonds; MDCK-MDR1 efflux ratio `2.8` (`1.6` with GF120918). Human plasma protein binding (`PPB`) is **95.9%** (`fu = 0.041`, equilibrium dialysis at `1 ug/mL`; rat `95.9%`, dog `95.5%`). Human liver microsomal intrinsic clearance is low (**1.2 mL/min/g**; rat `0.7`, dog `5.0 mL/min/g`).
- **Oral Bioavailability (`%F`) & `Cmax` Gap**: Preclinical characterization confirms oral activity (`PMID:21053897`), and 4 Phase 1–2 clinical trials (`NCT00536679`, `NCT00435695`, `NCT00559299`, `NCT00896363`) evaluated oral 1 mg and 3 mg capsule/tablet regimens. However, exact human absolute oral `%F` and Phase 1 `Cmax` values remain unpublished in open literature (`NCT00896363` `Cave` and steady-state `AUC` fields contain no posted numeric data).
- **Clinical Plasma Concentration (`NCT00896363`)**: Mean last observed quantifiable plasma concentration (`Ct`) over the 42-day MDD trial was **0.951 ug/L** (SD `0.6987`) at **1 mg** (`2.29 nM` total -> **0.094 nM unbound** at `fu = 0.041`) and **3.239 ug/L** (SD `2.1849`) at **3 mg** (`7.79 nM` total -> **0.32 nM unbound**). While `0.094–0.32 nM` unbound aligns well with 5-HT1D/1A occupancy (`NCT00435695`), it is ~30–1,000x below typical kinase hit potencies (`10–300 nM`) unless ROCK2 `Ki/IC50` is sub-nanomolar.

## 4. Clinical Safety, DILI, hERG & Regimen Classification
- **Cardiac / CYP Safety**: Low hERG (`CHEMBL240`) liability (`Ki = 12,589.25 nM` / `12.59 uM` by `[3H]`dofetilide displacement) and minimal CYP450 inhibition (`CYP3A4 IC50 = 21–67 uM`, `CYP2C9 = 60 uM`, `CYP2C19 = 76 uM`, `CYP2D6 = 86 uM`, `CYP1A2 = 96 uM`).
- **Clinical Trial Safety (`NCT00896363`)**: Across 99 randomized MDD subjects treated up to 42 days (Placebo `n=31`, `1 mg` `n=36`, `3 mg` `n=32`), **0 serious adverse events (SAEs)** occurred. Non-serious AEs occurred in `24/36` (`1 mg`), `14/32` (`3 mg`), and `17/31` (Placebo), led by headache, nausea, dizziness, anxiety, insomnia, tinnitus (`4/36` at 1 mg), and minor transient transaminase/GGT elevations (`ALT increased`: `3/36` at 1 mg vs `2/31` placebo, `0/32` at 3 mg). Efficacy failed on HAMD17 at Day 42 (`-18.4` for 1 mg, `-16.7` for 3 mg vs `-18.6` placebo), halting development before Phase 3. No black-box warning or carcinogenicity signal is documented.
- **Regimen Classification**: **`CHRONIC_DAILY_CANDIDATE`** *(provisional only at 1–3 mg/day; contingent on demonstrating sub-nanomolar ROCK2 IC50/Ki, because dose escalation above 3 mg/day to force kinase engagement would trigger unacceptable 5-HT1A/1B/1D and alpha-1A/1B `25.12 nM` off-target pharmacology)*.

## 5. CAS Verification & Commercial Availability
- **CAS Number**: `844903-58-8` (verified via PubChem `CID 11292933` and ChEMBL `CHEMBL1631540`).
- **Availability**: Discontinued investigational drug (never FDA/EMA approved; **not OTC**). Commercially available solely as a preclinical research reagent from chemical vendors (e.g., MedChemExpress, Sigma-Aldrich, AdooQ).

## 6. Recommended Next Experimental Gates
1. Biochemical kinase assay (`IC50`/`Kd`) against human recombinant ROCK2 (`CHEMBL2973`, UniProt `O75116`) and ROCK1 selectivity panel.
2. MD simulation stability check (`md_verdict`) on the `-10.707 kcal/mol` pose.
3. If ROCK2 `IC50 > 1 nM`, deprioritize immediately due to sub-nanomolar 5-HT1D/1A/1B (`0.20–3.16 nM`) off-target dominance at achievable human unbound plasma levels (`0.094–0.32 nM` at 1–3 mg).