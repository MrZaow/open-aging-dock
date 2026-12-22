# OpenAgingLab Tier 1 Primary Audit: BT-11 (Omilancor) vs. ROCK2

## 1. Candidate & Target Summary
- **Candidate:** BT-11 (Omilancor; `BROAD_00815`, `CHEMBL4788758`, PubChem CID `121299620`, CAS `1912399-75-7`)
- **Target:** Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`, UniProt `O75116`)
- **Physicochemical Profile:** Formula `C30H24N8O2`, MW `528.58 g/mol`, ALogP `4.16` (PubChem XLogP `3.4`), TPSA `123.76 Å²`, HBD `2`, HBA `6`, rotatable bonds `4`, QED `0.3542`, Ro5 violations `1` (MW > 500), ChEMBL `max_phase: 2.0`, `oral: False`.
- **Docking Metrics:** Consensus affinity `-10.783 kcal/mol` (`conf1: -10.794 kcal/mol`, `conf2: -10.772 kcal/mol`), `max_tanimoto = 0.2576` vs. known ROCK2 actives, `11` total contacts (`2` polar) spanning `ILE98_A, GLY99_A, ARG100_A, GLY101_A, ALA102_A, PHE103_A, PHE136_A, ASP218_A, LEU221_A, ASP232_A`. Molecular dynamics (`md_verdict`) has not yet been run (`null`).

## 2. Literature Novelty & Known Pharmacology
- **Target Novelty:** PubMed queries for `(BT-11 OR omilancor) AND (ROCK2 OR ROCK)` return **0 publications** (`pubmed_novelty: []`), and `CHEMBL4788758` contains **no reported ROCK2 IC50 or Ki bioactivity data**. Thus, the BT-11–ROCK2 hypothesis is computationally novel.
- **Established Mechanism:** BT-11 is an investigational **lanthionine synthetase C-like 2 (LANCL2)** agonist developed for inflammatory bowel disease (IBD) (`PMID:27933891`, `PMID:31077582`, `PMID:42623744`). In murine DSS-induced colitis, oral BT-11 (`8 mg/kg/day`) reduced inflammatory lesions 4-fold and suppressed TNF-α/IFN-γ, with efficacy abrogated in `LANCL2-/-` mice (`PMID:27933891`, `CHEMBL4715799`). Ex vivo, `0.01 µM` (`10 nM`) BT-11 modulated `IFNγ+`, `TNFα+`, and `FOXP3+` CD4+ T cells in human IBD colonic lamina propria mononuclear cells (`PMID:31077582`).

## 3. Human Oral Bioavailability, Plasma Cmax & Exposure vs. Predicted Affinity
- **Deliberately Gut-Restricted PK:** BT-11 is engineered for minimal systemic absorption (`oral: False` in ChEMBL). In the Phase 1 healthy volunteer trial (`NCT03860571`, `n = 70`, `PMID:31077582`), oral SAD/MAD dosing up to `100 mg/kg/day` for 7 days produced linear fecal accumulation (`2.39 mg/g` at `7.7 mg/kg` on MAD Day 7), whereas **human plasma Cmax was ~1/6000th of fecal/distal GI concentrations** (>99% lumen/gut-restricted; exact human %F and unbound plasma Cmax at Phase 2 doses of `440 mg` and `880 mg` QD are not disclosed in `PMID:31077582`).
- **Preclinical Systemic PK (`CHEMBL4715799`, `PMID:27933891`):** In rats given a high oral dose (`80 mg/kg` p.o.), total plasma Cmax reached only `32.16–52.97 nM` (`Tmax = 1.0–4.0 hr`, `t1/2 = 3.1 hr`, `Kel = -0.225 L/hr`).
- **Translational Gap:** While `-10.783 kcal/mol` predicts strong binding affinity, docking scores are uncalibrated for true biochemical `IC50`/`Ki` on ROCK2 (`CHEMBL2973`), and human unbound systemic plasma Cmax at therapeutic oral doses (`440–880 mg` QD, ~6–12 mg/kg) is expected to be in the low-nanomolar to sub-nanomolar range due to gut restriction. Without either (1) sub-nM experimental ROCK2 `IC50` paired with measured human unbound Cmax, or (2) a GI-restricted ROCK2 indication (e.g., intestinal fibrosis) or systemic reformulation, systemic ROCK2 target engagement in aging tissues remains unproven.

## 4. Clinical Safety, Regimen Fit & Availability
- **Clinical Trials & Safety:**
  - `NCT03860571` (Phase 1, `COMPLETED`): No dose-limiting toxicities, serious adverse events, GI AE excess, or clinically significant abnormalities in ECG (no hERG/QT signal), hematology, coagulation, urinalysis, or liver biochemistry (no DILI signal) up to `100 mg/kg` QD × 7 days (`PMID:31077582`).
  - `NCT03861143` (Phase 2 Ulcerative Colitis, `COMPLETED`, `n = 198`, `440 mg` and `880 mg` QD) and `NCT03870334` (Phase 2 Crohn's Disease, `TERMINATED`, `n = 27`, `880 mg` QD — terminated per Landos Biopharma sponsor decision, explicitly *not* related to safety or efficacy).
- **Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` (from a safety/tolerability standpoint, chronic daily oral dosing at 440–880 mg QD is well tolerated with short half-life and negligible systemic toxicity, *contingent* upon resolving the systemic PK/potency gap or targeting GI-localized ROCK2).
- **CAS & Commercial/OTC Status:** CAS `1912399-75-7` verified via PubChem (`CID 121299620`). BT-11 is **not FDA-approved and not available OTC or by prescription**; it is commercially supplied only as a preclinical research reagent (e.g., MedChemExpress, Selleckchem, Axon MedChem).

## 5. Recommended Next Steps
1. Run biochemical ROCK2 (`CHEMBL2973`, UniProt `O75116`) `IC50`/`Ki` assay and kinome selectivity panel to verify docking (`-10.783 kcal/mol`) translates to sub-10 nM inhibition.
2. Perform MD simulation (`md_verdict`) on the docked ROCK2 hinge/P-loop pose (`ILE98_A`–`PHE103_A`, `ASP218_A`, `ASP232_A`).
3. Obtain quantitative human plasma unbound Cmax and %F at `440–880 mg` QD (or evaluate colonic tissue vs. systemic exposure requirements).