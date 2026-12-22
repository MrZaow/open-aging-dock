# Tier 1 Primary Audit: AMG-548 (BROAD_00319) vs. ROCK2

## 1. Candidate & Target Identity
- **Compound**: AMG-548 (`BROAD_00319`, `CHEMBL585902`, PubChem CID `11167112`, UNII `PGR0H531I4`, CAS `864249-60-5`)
- **Physicochemical Profile**: MW `461.6` g/mol, XLogP `3.8`, rotatable bonds `7`, QED `0.3687`
- **Commercial / OTC Status**: **Not approved / not OTC.** Discontinued Phase 1 investigational small molecule; available solely as a laboratory research reagent.
- **Target**: Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116` / `ROCK2_HUMAN`), implicated in fibrosis, vascular remodeling, and cellular senescence (`PMID:41839244`, `PMID:42312904`).
- **In Silico Docking**: Consensus `-9.919 kcal/mol` (conf1 `-9.294`, conf2 `-10.545`), `7` contacts (`2` polar) at `ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `ILE98_A`, `LEU123_A`, `LEU221_A`; `max_tanimoto = 0.2289`.

## 2. Novelty & Known Pharmacology (ChEMBL / PubChem / PubMed)
- **ROCK2 Novelty**: **Novel in silico hypothesis with zero experimental validation.** PubMed (`pubmed_novelty: []`) and PubChem BioAssays (111 assays for CID `11167112`) show no confirmed ROCK2 binding or inhibition data for AMG-548.
- **Canonical Pharmacology & Off-Targets**: AMG-548 is a potent, ATP-competitive **p38alpha MAPK (`MAPK14`, UniProt `Q16539`)** inhibitor developed by Amgen (`Ki = 0.5 nM` for p38alpha, `Ki = 3.6 nM` for p38beta, >1,000-fold selectivity over p38gamma/delta; `PMID:16022178`). Verified PubChem assay data confirm sub-to-low nanomolar p38alpha engagement:
  - `MAPK14` HTRF `IC50 = 35 nM` (`0.035 uM`, AID 445088, `PMID:19928858`) and displacement `IC50 = 75 nM` (`0.075 uM`, AID 445087).
  - HiBiT cellular `MAPK14` thermal shift `EC50 = 2.06 nM` (`0.00206 uM`, AID 1768827, `PMID:34413958`); LPS-stimulated whole-blood TNF-alpha `IC50 = 3 nM`.
  - **Wnt / CK1 Off-Targets**: Cross-reacts with **casein kinase 1 delta/epsilon (CK1delta/epsilon)**, inhibiting Wnt/beta-catenin signaling (`PMID:21513885`).
  - **Additional Kinase & CYP Off-Targets**: **JNK2 (`MAPK9`, UniProt `P45984`)** `IC50 = 76 nM` (`0.076 uM`, AID 445090, `PMID:19928858`); **p38delta (`MAPK13`, UniProt `O15264`)** `IC50 = 7.74 uM` (AID 1801902); **CYP3A4** antagonism (`1.51 uM`, AID 1645841); **CYP3A7** (`3.55 uM`, AID 1963596); **CYP2D6** (`19.0 uM`, AID 1645840); and **CAR (`NR1I3`)** agonism in HepG2 (`23.1 uM`, AID 2202728).

## 3. Human PK, Bioavailability (%F), & Exposure vs. Affinity
- **Oral Bioavailability & Clinical PK**: Orally bioavailable in preclinical models and evaluated in first-in-human and multidose Phase 1 trials (`PMID:16022178`). However, **quantitative human oral %F, clinical dosing regimens, and unbound plasma Cmax are unpublished** due to early program termination (`clinical_trials_count: 0` on ClinicalTrials.gov).
- **Target Engagement Margin**: Even if unbound plasma Cmax reaches low-nanomolar levels sufficient for p38alpha (`Ki = 0.5 nM`, whole-blood `IC50 = 3 nM`), systemic administration will overwhelmingly engage p38alpha, CK1delta/epsilon (suppressing Wnt/beta-catenin stem-cell maintenance, `PMID:21513885`), and JNK2 (`IC50 = 76 nM`) before achieving selective ROCK2 modulation, while micromolar exposure triggers CYP3A4 inhibition (`1.51 uM`).

## 4. Clinical Safety & Regimen Classification
- **Hepatotoxicity / Clinical Termination (Disqualifying Liability)**: AMG-548 clinical development was **terminated after Phase 1 multidose testing due to unanticipated liver transaminase elevations (hepatotoxicity)**, a critical safety failure shared with other early p38alpha inhibitors (`PMID:16022178`).
- **Preclinical Cytotoxicity & DDI Flags**: Quantitative HTS shows cellular viability loss at `6.6–31.6 uM` across multiple cell lines (e.g., MV4-11 `6.61–7.42 uM` AID 1963823/1963824; liver cancer qHTS `12.59 uM` AID 2202548; Vero E6 `15.85 uM` AID 1508605), alongside CYP3A4 inhibition (`1.51 uM`) and HepG2 CAR activation (`23.1 uM`). No hERG (`KCNH2`) activity was reported in PubChem assays.
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`** (ineligible for `CHRONIC_DAILY_CANDIDATE` and unsuitable for `INTERMITTENT_PULSE_ONLY` given human Phase 1 hepatotoxicity, potent immunosuppressive p38alpha/TNF-alpha and Wnt/CK1 off-target blockade, and CYP3A4 DDI risk).

## 5. Final Recommendation
**Reject (`REJECTED_CLINICAL_SAFETY`).** Do not advance AMG-548 for ROCK2 aging repurposing or MD follow-up.