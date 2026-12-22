## Tier 1 Primary Audit: BIIB-095 (`CHEMBL3341997`) vs. ROCK2 (`CHEMBL2973` / UniProt `O75116`)

### 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(tentative; contraindicated for `CHRONIC_DAILY_CANDIDATE` until unpublished human PK/safety data and biochemical ROCK2 potency are established, though no confirmed clinical toxicity currently mandates `REJECTED_CLINICAL_SAFETY`)*

BIIB-095 (`CHEMBL3341997`, PubChem `CID:72188645`, CAS `1493790-64-9`) is a discontinued Biogen Phase 1 voltage-gated sodium channel ($\text{Na}_\text{V}1.7$) inhibitor developed for neuropathic pain. While *in silico* docking to Rho-associated protein kinase 2 (ROCK2, UniProt `O75116`, EC `2.7.11.39`) yields a favorable consensus score (`-9.997 kcal/mol`) and high scaffold novelty (`max_tanimoto = 0.2051`), **zero experimental ROCK2 (`IC50`/`Ki`) data, zero MD validation, and zero published human `Cmax` or oral `%F` values** exist to substantiate target engagement or therapeutic margin.

---

### 2. Compound Identity & Commercial Availability
- **Identifiers:** `CHEMBL3341997` | PubChem `CID:72188645` | CAS `1493790-64-9` | UNII `8M7EWM4FYE` | `PD191526` | `BDBM50497927`
- **Chemical Name:** `(2R,5S)-7-methyl-2-[4-methyl-6-[4-(trifluoromethyl)phenyl]pyrimidin-2-yl]-1,7-diazaspiro[4.4]nonan-6-one`
- **SMILES:** `Cc1cc(-c2ccc(C(F)(F)F)cc2)nc([C@H]2CC[C@@]3(CCN(C)C3=O)N2)n1`
- **Physicochemical Profile:** MW `390.4 Da`, XLogP `2.6`, TPSA `58.1 Å²`, HBD `1`, HBA `7`, rotatable bonds `2`, heavy atoms `28`, QED `0.8529` (favorable Lipinski/Veber oral profile).
- **Approval / OTC Status:** Unapproved experimental asset (discontinued Biogen neuropathic pain candidate). **Not available OTC**; CAS `1493790-64-9` is strictly a preclinical/clinical reference chemical.

---

### 3. PubMed Novelty & Target Rationale (ROCK2)
- **Target Biology:** ROCK2 (`CHEMBL2973`, UniProt `O75116`) is implicated in vascular/renal senescence and age-related pathology (`66` PubMed hits for `ROCK2 AND (aging OR senescence OR longevity)`, e.g., `PMID:41839244` linking Rock2 downregulation to attenuated cellular senescence, and `PMID:41779095` on Rock2/Add1 signaling in aged mice).
- **Repurposing Novelty:** PubMed queries for `BIIB095`, `BIIB-095`, `1493790-64-9`, and protocol `255HV101` return **0 publications** linking BIIB-095 to ROCK2 or aging.
- **In Silico Docking:** Consensus binding energy `-9.997 kcal/mol` (`conf1: -10.057 kcal/mol`, `conf2: -9.936 kcal/mol`), `9` contacts (`3` polar) across `ALA119_A, ARG100_A, ASP218_A, GLU170_A, GLY99_A, ILE98_A, LEU221_A, MET172_A, PHE384_A, TYR171_A` (hinge/ATP pocket residues including `GLU170_A`/`MET172_A`), with `max_tanimoto = 0.2051`. MD simulation has not been run (`md_verdict: null`).

---

### 4. Known Pharmacology & Off-Target Profile
- **ChEMBL Status:** The ChEMBL REST API returned `HTTP 500 Internal Server Error` during pre-fetch and audit queries; however, PubChem BioAssay records verified bioactivity data.
- **Primary Target Activity:** In PubChem BioAssay `AID:1185479` (`PMID:25060923`), BIIB-095 inhibits human **$\text{Na}_\text{V}1.7$** (UniProt `Q15858`, *SCN9A*) expressed in HEK293 cells (QPatch steady-state inactivation) with **`IC50 = 1.995 uM`** (`1.99526 µM`).
- **Kinase / ROCK2 Gap:** No experimental kinase panel or ROCK2 `IC50`/`Ki` data exist. Without biochemical kinase profiling, off-target $\text{Na}_\text{V}1.7$ inhibition (`1.995 uM`)—and potential selectivity risks across $\text{Na}_\text{V}$ isoforms such as cardiac $\text{Na}_\text{V}1.5$—dominates known pharmacology.

---

### 5. Human Oral PK (%F, Cmax) vs. Predicted Affinity
- **`NCT03454126` (Study `255HV101`, EudraCT `2017-003982-90`, Status: `COMPLETED`):** Randomized, double-blind, placebo-controlled oral SAD/MAD and food-effect Phase 1 trial in `N = 80` healthy participants (2018–2019). Tested oral single doses (`5, 25, 100, 200 [fasted/fed], 400, 600 mg`) and 14-day BID multiple doses (`50, 100, 200, 300 mg BID`).
- **`NCT04106050` (Status: `WITHDRAWN`):** Planned Phase 1b PD/PK study of BIIB-095 and BIIB074 (vixotrigine) in healthy volunteers and painful diabetic polyneuropathy; withdrawn prior to completion (`"Sponsor Decision"`).
- **PK Data Gap:** ClinicalTrials.gov reports `hasResults: False` for `NCT03454126`, and no peer-reviewed PK disclosures exist. Consequently, human oral bioavailability (`%F`), first-pass hepatic extraction, unbound fraction (`fu`), and unbound plasma `Cmax` at clinical doses (`5–600 mg`) are **unquantified** and cannot be compared against the predicted ROCK2 docking affinity or the `1.995 uM` $\text{Na}_\text{V}1.7$ `IC50`.

---

### 6. Clinical Safety & Next-Step Requirements
- **Safety Summary:** No human SAEs, DILI, hERG/QT, or black-box warnings have been publicly reported, but full Phase 1 safety/tolerability tables from `NCT03454126` remain unpublished and human exposure did not exceed 14 days BID (`NCT04106050` withdrawn). Chronic daily dosing cannot be supported without >14-day toxicology and cardiac ion-channel ($\text{Na}_\text{V}1.5$/hERG) counter-screening.
- **Required Next Data:** (1) MD stability validation on ROCK2 (`O75116`); (2) *in vitro* ROCK2 enzymatic `IC50`/`Ki` and kinome selectivity screen; (3) human plasma protein binding and `Cmax`/`%F` retrieval or hepatocyte clearance profiling.