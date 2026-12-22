# Primary Audit: Radiprodil (`BROAD_03682`) vs. ROCK2 (`CHEMBL2973`)

## 1. Candidate Identity & Commercial Availability
- **Compound**: Radiprodil (`RGH-896`, `CHEMBL182066`, `PubChem CID: 10200813`, `CAS: 496054-87-6`)
- **Structure / Properties**: `O=C(Nc1ccc2[nH]c(=O)oc2c1)C(=O)N1CCC(Cc2ccc(F)cc2)CC1` | MW `397.4 g/mol`, XLogP `3`, Rotatable Bonds `3`, QED `0.6645`
- **Target**: Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, `UniProt: O75116`)
- **Commercial / OTC Status**: **Not OTC and not FDA/EMA-approved.** Radiprodil is a Phase 2 investigational small-molecule drug (originally developed for neuropathic pain and pediatric epileptic encephalopathies). It is available commercially only as a research-grade reagent and via clinical trials.

## 2. Docking & PubMed Novelty Assessment
- **In Silico Docking**: Consensus `-10.505 kcal/mol` (Conf1 `-10.525 kcal/mol`, Conf2 `-10.484 kcal/mol`), `17` protein contacts (`4` polar) spanning `ILE98_A`, `GLY99_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `ALA119_A`, `LEU123_A`, `GLU170_A`, `ASP218_A`, and `ASP232_A`. Low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.2558`).
- **MD & Biochemical Validation Gap**: `md_verdict` is `null` (no MD stability metrics), and no experimental `ROCK2` kinase `IC50` or `Ki` exists in ChEMBL for `CHEMBL182066`.
- **PubMed Novelty**: **Novel (`0` hits)** for `radiprodil` combined with `ROCK2`, `ROCK1`, `Rho-associated`, `aging`, or `senescence`. Prior literature focuses exclusively on NMDA NR2B pharmacology and neurology (`PMID:38794209`, `PMID:37655228`, `PMID:32106360`, `PMID:32822519`, `PMID:30705758`).

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Primary Mechanism (`CHEMBL182066`)**: Potent, selective negative allosteric modulator (NAM) binding the ifenprodil site of GluN2B (NR2B)-containing NMDA receptors:
  - Human `GRIN1/GRIN2B` (`CHEMBL1907603`): `IC50 = 4.0 nM` (NMDA-evoked Ca2+ influx), `IC50 = 6.0 nM` (`[3H]-Ro-25-6981` displacement), `IC50 = 69.91 nM` (HEK293 functional antagonism).
  - Rat cortex NR2B (`CHEMBL311`): `IC50 = 31.62 nM`; Mouse NR2B (`CHEMBL3442`): `IC50 = 3.162 nM`.
  - Selectivity over `GRIN1/GRIN2A` (`CHEMBL1907604`): only `5.0%–10.14%` inhibition.
- **Implication for Repurposing**: Any putative `ROCK2` modulation will occur alongside **potent single-to-double-digit nanomolar CNS NR2B NMDA blockade**, creating a narrow therapeutic window if `ROCK2` affinity is weaker than ~`50 nM`.

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Preclinical PK (`CHEMBL376`, Sprague-Dawley rat)**: Oral bioavailability `F = 30.0%`, clearance `CL = 37.1 mL/min/kg`, and high brain penetration (`Kp = 1.0`).
- **Human PK (`PMID:30705758`, Phase 1 `NCT02647697`, single `30 mg` oral suspension in healthy adults)**: Geometric mean total plasma `Cmax = 89.4 ng/mL` (`~225 nM` total), `tmax = 4 h` (range `3–6 h`), `t1/2 = 15.8 h`, `AUCinf = 2042 h*ng/mL`.
- **Unbound Exposure vs. Target Affinity**: Absolute human oral `%F` and exact human plasma protein binding (`fu`) are not published in the retrieved open sources. However, a published PBPK-PD model (`PMID:32822519`) calibrated pediatric `b.i.d.` doses (`0.04–0.21 mg/kg`) to achieve `20%–60%` NR2B receptor occupancy from average unbound plasma concentrations, confirming clinically achievable unbound `Cmax` is in the low-to-mid nanomolar range (consistent with `225 nM` total `Cmax` and typical `fu` for `XLogP = 3`). While this could plausibly engage a true `~20 nM` target (`-10.505 kcal/mol`), biochemical `ROCK2` `IC50` is completely unverified.

## 5. Clinical Safety & Regimen Classification
- **Clinical Trials (`5` registered)**: Completed Phase 1 studies in healthy adults (`NCT02647697`) and hepatic impairment (`NCT07457229`); terminated Phase 2 in infantile spasms (`NCT02829827`); ongoing/planned Phase 1/2 neurodevelopmental studies (`NCT06392009`, `NCT07941206`). Earlier diabetic neuropathic pain trials did not meet primary efficacy endpoints.
- **Safety Profile**: Generally tolerated in short-term adult (`PMID:30705758`) and up to 34-day pediatric dosing (`PMID:32106360`), with mild-to-moderate AEs (respiratory infections, pyrexia, GI upset, fatigue, agitation/behavioral symptoms). In ChEMBL (`CHEMBL240`), hERG inhibition at `1 uM` is listed as `Not Determined` (no confirmed QT liability, no black-box/DILI warnings reported).
- **Regimen Classification**: **`INTERMITTENT_PULSE_ONLY`** (provisional, pending experimental validation). Chronic daily geriatric administration is **not justified** without proving biochemical `ROCK2` potency (`IC50` in `nM`), confirming human `fu`, and ruling out cumulative CNS NR2B NMDA antagonism side effects in aging adults.

## 6. Next Steps to Resolve Uncertainty
1. Run biochemical `ROCK2` (`UniProt: O75116`) kinase `IC50` + kinome selectivity panel (including `ROCK1`) to rule out a docking false positive.
2. Perform MD simulation on the `ROCK2` docked pose (`ASP218_A`/`GLU170_A` hinge interactions).
3. Obtain human plasma `fu` and `%F` from `NCT07457229` / PBPK parameters (`PMID:32822519`).