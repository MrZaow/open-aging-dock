## Tier 1 Primary Audit: Terguride (`BROAD_04322`) vs. ROCK2 (`CHEMBL2973`)

### 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** `CHRONIC_DAILY_CANDIDATE` (clinically established for chronic daily oral dosing at 0.5–3 mg/day, e.g., `PMID:25187719`, `PMID:20039417`; **not** `REJECTED_CLINICAL_SAFETY`, though systemic D2/5-HT2A off-target pharmacology and low oral exposure create a major PK/PD selectivity barrier for ROCK2 repurposing).

### 2. Identity, Commercial Status & Structural Novelty
- **Compound:** Terguride (`BROAD_04322`, `CHEMBL73151`, PubChem CID `443951`, CAS `37686-84-3`), *trans*-dihydrolisuride; MW `340.5 g/mol`, XLogP `2.5`, 3 rotatable bonds, QED `0.9025`.
- **Regulatory / Commercial Status:** Prescription ergoline drug launched/marketed outside the US (e.g., Teluron / Mysalfon in Japan and Czech Republic) for hyperprolactinemia and ovulation disorders (`PMID:20947677`, `PMID:12704865`). Not OTC. Granted Orphan Drug status in Europe for pulmonary arterial hypertension (PAH) and CTEPH (Phase II evaluated via EU Clinical Trials Register; `0` trials on ClinicalTrials.gov), with PAH development later discontinued (`PMID:27133570`). Commercially available as a research chemical/API (`CAS 37686-84-3`).
- **PubMed & ChEMBL Novelty vs. ROCK2:** **Completely novel for direct ROCK2 inhibition.** PubMed search for `terguride` + `(ROCK2 OR "Rho kinase" OR "Rho-associated")` yielded **0 hits**, and `CHEMBL73151` has **0 recorded bioactivities** against `CHEMBL2973` (out of 105 total ChEMBL activities). Structurally distant from known ROCK2 inhibitors (`max_tanimoto = 0.1856`).
- **Docking Summary:** Consensus score `-9.961 kcal/mol` (`conf1 = -10.022`, `conf2 = -9.900 kcal/mol`; theoretical `Kd ≈ 50–95 nM`), `11` contacts (`2` polar) spanning ROCK2 ATP-pocket/hinge residues (`ILE98_A`, `GLY99_A`, `ALA119_A`, `MET169_A`, `GLU170_A`, `TYR171_A`, `MET172_A`, `LEU221_A`, `ALA231_A`, `PHE384_A`). No MD simulation data (`md_verdict: null`).

### 3. ChEMBL Pharmacology & Pathway Overlap
Terguride is a high-affinity monoaminergic ligand (`CHEMBL73151`):
- **Dopamine D2 (`CHEMBL339`):** `IC50 = 4.0 nM` (partial agonist with low intrinsic activity; `PMID:17070976`, `PMID:11862337`, `PMID:12704865`)
- **5-HT2A (`CHEMBL5377`):** `EC50 = 3.8 nM` (potent antagonist; `PMID:22049464`)
- **Dopamine D3 (`CHEMBL234`):** `Potency = 7.9 nM`
- **5-HT1A (`CHEMBL273`):** `IC50 = 25.0 nM`; **Dopamine D1A (`CHEMBL265`):** `IC50 = 69.0 nM`
- **5-HT2B:** Potent functional antagonist (`PMID:22049464`, `PMID:25667920`, `PMID:30207074`).

Although terguride attenuates pulmonary vascular remodeling, right ventricular failure, and TGF-β1/STAT3 fibrotic signaling in preclinical PAH/fibrosis models (`PMID:20947677` [erratum `PMID:34916252`], `PMID:25667920`, `PMID:30207074`, `PMID:28821451`), those effects are attributed to 5-HT2A/2B antagonism rather than direct ROCK2 inhibition.

### 4. Human PK, Bioavailability & Unbound Exposure vs. Affinity
- **Oral Bioavailability (`%F`):** `20%` in healthy human volunteers (confirmed in ChEMBL ADMET `CHEMBL612558`: `F = 20.0%`), reflecting substantial first-pass metabolism and short biphasic elimination (`t1/2 ≈ 0.2 h` and `1.5 h`; `PMID:10649819`).
- **Human `Cmax` vs. Predicted ROCK2 Affinity:** After a `1 mg` oral dose in prolactinoma patients (standard clinical range `0.5–1 mg/day`, `PMID:25187719`; up to `3 mg/day` in RCT `PMID:20039417`), total plasma `Cmax ≈ 2.3 ± 0.7 ng/mL` at `tmax ≈ 1 h`, corresponding to **`~6.8 nM` total plasma** (`MW = 340.5 g/mol`). Unbound plasma `Cmax` is lower still after plasma protein binding.
- **Selectivity / Exposure Gap:** Unbound human `Cmax` (`<6.8 nM`) falls **~10- to 50-fold below** the docking-implied ROCK2 `Kd` (`~50–95 nM`), while matching or exceeding terguride's `3.8–7.9 nM` potencies at D2, 5-HT2A, and D3. Achieving systemic ROCK2 occupancy at clinical doses is therefore implausible unless experimental `IC50` against ROCK2 proves unexpectedly low (`<5–10 nM`).

### 5. Clinical Safety Assessment
- **Cardiac Valvulopathy Risk Cleared:** Unlike ergot 5-HT2B *agonists* (e.g., pergolide, cabergoline), terguride acts as a 5-HT2B **antagonist** in porcine pulmonary/coronary assays and human valvular interstitial cells (`PMID:22049464`), avoiding drug-induced valvular fibrosis.
- **Tolerability & Dose Limits:** No hERG, DILI, or black-box flags found, and a 12-week double-blind RCT in 99 fibromyalgia patients titrated up to `3 mg/day` (`PMID:20039417`) demonstrated clinical tolerability. However, D2/5-HT2 pharmacology drives dose-limiting nausea, vomiting, dizziness, insomnia/agitation, prolactin suppression, and antipsychotic interactions.

### 6. Recommended Next Step
Run a direct biochemical **ROCK2 (`CHEMBL2973`) enzymatic IC50/Ki assay** (e.g., `10 nM–10 µM` dose-response) alongside MD simulation of the docked hinge pose before any cell-based or in vivo aging follow-up.