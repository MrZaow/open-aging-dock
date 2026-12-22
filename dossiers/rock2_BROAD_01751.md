# Primary Scientific Audit: Fananserin (`rock2_BROAD_01751`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective use)*
- **Rationale:** Although fananserin (`CHEMBL83894`, RP 62203) shows a strong *in silico* docking score against Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`; consensus `-10.448 kcal/mol`) with a novel scaffold (`max_tanimoto = 0.2338`), it has **zero experimental ROCK2 bioactivity**, **unpublished human PK (`%F`, `Cmax`)**, and **severe off-target safety liabilities**—notably **hERG (`KCNH2`, `CHEMBL240`) binding at `Ki = 200 nM`** (`PMID:11784153`, `PMID:19534531`), sub-nanomolar **5-HT2A** (`Ki = 0.04 nM`) and low-nanomolar **alpha-1 adrenergic** (`Ki = 13–38 nM`) / **H1** (`Ki = 25 nM`) blockade, **dose-limiting clinical hypotension** (`PMID:10513457`), and **akathisia** (`PMID:10080558`).

---

## 2. Compound Identity & Commercial Availability
- **Name / Synonyms:** Fananserin, RP 62203, RP62203 (`BROAD_01751`)
- **Identifiers:** CAS `127625-29-0` | PubChem `CID:60785` | ChEMBL `CHEMBL83894` (Max Phase 2; discontinued)
- **SMILES:** `O=S1(=O)c2cccc3cccc(c23)N1CCCN1CCN(c2ccc(F)cc2)CC1`
- **Physicochemical Profile:** Formula `C23H24FN3O2S`, MW `425.53` Da, ALogP `3.70` (XLogP `4`), PSA `43.86` Å², HBA `4`, HBD `0`, rotatable bonds `5`, QED `0.6253` (0 Lipinski Ro5 violations).
- **Commercial / OTC Status:** **Not approved and not available OTC.** Originated by Rhône-Poulenc Rorer as an atypical antipsychotic candidate; discontinued after Phase 2 efficacy failure (`PMID:10080558`). Available only as a research reagent.

---

## 3. Target Novelty & Structural Docking Assessment
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **PubMed & ChEMBL Novelty:** `0` PubMed hits linking fananserin/RP 62203 to ROCK2, senescence, or aging; `0` experimental ROCK2 assays in ChEMBL for `CHEMBL83894`.
- **Docking Geometry:** Consensus `-10.448 kcal/mol` (`conf1`: `-10.478 kcal/mol`, `conf2`: `-10.418 kcal/mol`), `14` total contacts, `1` polar contact across P-loop/ATP-site/DFG residues (`ILE98_A, GLY99_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, LYS121_A, LEU221_A, ALA231_A, ASP232_A`). Reliance on a single polar contact with hydrophobic naphthosultam/arylpiperazine packing suggests high risk of non-specific kinase/GPCR promiscuity rather than selective hinge H-bonding.

---

## 4. ChEMBL Pharmacology & Off-Target Liabilities
Fananserin is an ultra-potent monoaminergic antagonist with narrow or inverted selectivity relative to cardiac and autonomic off-targets:
- **5-HT2A (`CHEMBL224` human / `CHEMBL322` rat):** `Ki = 0.04 nM` (human, `PMID:11784153`, `PMID:11170639`), `Ki = 0.06 nM` (rat, `PMID:11784153`), `Ki = 0.37 nM` (`PMID:8957240`), `IC50 = 0.5 nM` (`PMID:1908521`).
- **5-HT2C (`CHEMBL225`):** `Ki = 1.0 nM` (`PMID:11784153`).
- **Dopamine D4 (`CHEMBL219`):** `Ki = 2.9 nM` (`PMID:11170639`, `PMID:16168646`; `Ki = 2.93 nM`, `[3H]fananserin KD = 0.725 nM`, `PMID:8957240`).
- **Alpha-1 / Alpha-1A Adrenergic (`CHEMBL1907610` / `CHEMBL319`):** `Ki = 13.0 nM` (`PMID:11784153`), `Ki = 38.0 nM` (`PMID:11170639`, `PMID:1908521`), `IC50 = 103.0 nM` (`PMID:1908521`).
- **Histamine H1 (`CHEMBL3943`):** `Ki = 25.0 nM` (`PMID:1908521`).
- **5-HT1A (`CHEMBL273`):** `Ki = 70.0 nM` (`PMID:1908521`).
- **Dopamine D2 (`CHEMBL217` / `CHEMBL339`):** `Ki = 180.0 nM` (`PMID:11784153`) to `>1000 nM` (`PMID:11170639`, `PMID:1908521`).
- **hERG Potassium Channel (`KCNH2`, `CHEMBL240`):** **`Ki = 200.0 nM`** (`PMID:11784153`, `PMID:19534531`) — major cardiac QT-prolongation / arrhythmia liability.

---

## 5. Human Oral PK, Clinical Dosing & Exposure Margin
- **Oral Bioavailability (`%F`) & PK Parameters:** Preclinical models confirm oral CNS penetration (`ED50 = 0.16–2.4 mg/kg` in mice/rats, `PMID:1908521`, `PMID:11170639`), and human studies used oral tablets (`PMID:10513457`, `PMID:10080558`). However, **human absolute `%F`, unbound/total `Cmax`, `AUC`, `t1/2`, and hepatic first-pass clearance are unpublished** (`clinical_trials_count = 0` on ClinicalTrials.gov).
- **Clinical Doses Explored:**
  - *Schizophrenic patients:* Escalated up to `600 mg/day` over 16 days in a bridging study (`n=26`, `PMID:10513457`), and dosed at `250 mg b.i.d.` (`500 mg/day`) for 28 days in a Phase 2 RCT (`n=97`, `PMID:10080558`).
  - *Healthy volunteers:* Single-dose MTD in healthy subjects was **4-fold lower** (`~150 mg` equivalent) than the multi-dose MTD in schizophrenic patients (`PMID:10513457`).
- **Cmax vs. Affinity Assessment:** Without published `Cmax` and `fu`, target engagement for ROCK2 cannot be quantified. Critically, any unbound systemic concentration ≥`10–100 nM` needed for plausible off-target kinase occupancy would completely saturate 5-HT2A (`0.04 nM`), 5-HT2C (`1.0 nM`), D4 (`2.9 nM`), alpha-1 (`13–38 nM`), and H1 (`25 nM`), and encroach directly on **hERG (`Ki = 200 nM`)**, violating the standard ≥30× cardiac safety margin.

---

## 6. Clinical Safety & Geroprotective Suitability
- **Cardiovascular / Autonomic Toxicity:** Rapid oral titration (`200 mg` steps every 3 days toward `600 mg/day`) caused **dose-limiting hypotension in 3/6 (50%) patients**, forcing early arm termination on Day 10; even intermediate titration produced transient hypotension in `2/10 (20%)` (`PMID:10513457`). Combined with `200 nM` **hERG (`KCNH2`)** binding (`PMID:19534531`), orthostatic hypotension, falls, and QTc prolongation present unacceptable risks in older adults.
- **CNS / Motor / Endocrine Liabilities:** Increased **akathisia** in the 28-day Phase 2 trial (`PMID:10080558`; dropout `30%` fananserin vs. `27%` placebo), catalepsy in rats (`3 mg/kg s.c.`, `PMID:9570468`), sedation via H1/5-HT2A blockade (`PMID:1908521`), and disruption of estradiol-induced LHRH/LH surges in female rats via 5-HT2A antagonism (`PMID:9918230`).
- **Cytotoxicity / DILI / Carcinogenicity:** No formal human DILI or carcinogenicity signals reported; high-throughput screens (`CHEMBL1201862`, `CHEMBL4689842`) show only weak `12–50 uM` AC50 values and inactive/minimal cytotoxicity in HEK-293T, U2OS, and fibroblasts.
- **Conclusion:** **Rejected for clinical safety (`REJECTED_CLINICAL_SAFETY`).** Unvalidated ROCK2 binding combined with sub-nanomolar CNS polypharmacology, dose-limiting hypotension, akathisia, 4-fold lower healthy-subject tolerability, and `200 nM` hERG liability makes fananserin unsuitable for chronic or intermittent aging repurposing.