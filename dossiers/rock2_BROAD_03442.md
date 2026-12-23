## Tier 1 Primary Audit: Piketoprofen (`BROAD_03442`) vs. ROCK2 (`CHEMBL2973`)

### 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(contingent on experimental ROCK2 potency and human PK validation; `CHRONIC_DAILY_CANDIDATE` is precluded by systemic NSAID/COX class liabilities, potential amidase conversion to ketoprofen, and absence of oral safety/PK data; topical use lacks systemic exposure)*

Piketoprofen (`CHEMBL2106966`, PubChem `CID:68801`, `CAS:60576-13-8`) exhibits a strong consensus docking score (`-9.89 kcal/mol`; `conf1: -9.836`, `conf2: -9.945`) and high scaffold novelty (`max_tanimoto = 0.2361`) against Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`). However, it lacks any experimental `IC50`/`Ki` validation on ROCK2, has no molecular dynamics (`md_verdict: null`) confirmation, and is clinically marketed strictly as a topical NSAID with zero human oral bioavailability (`%F`) or plasma $C_{\max}$ data.

---

### 2. Target Rationale & PubMed Novelty
- **Target Biology:** `ROCK2` (`CHEMBL2973`, UniProt `O75116`) is a validated driver of fibrotic cellular senescence and senescence-associated secretory phenotype (SASP) signaling (`PMID:41839244`, `PMID:40960571`).
- **Literature Novelty:** PubMed queries confirm **0 publications** linking piketoprofen to ROCK2 or aging/senescence (`0` clinical trials on ClinicalTrials.gov). Across all indexed literature, only 8 PubMed records mention piketoprofen, primarily addressing topical percutaneous absorption (`PMID:3487466`), COX-2/cardiovascular reviews (`PMID:34592918`), multi-omics target screening (`PMID:36180835`), and contact/photoallergic dermatitis (`PMID:18186752`, `PMID:15725293`, `PMID:11016682`, `PMID:7774201`).
- **Structural Engagement (In Silico):** Predicted `15` total contacts (`1` polar contact) spanning canonical ROCK2 ATP-binding pocket and hinge/DFG residues (`ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU105_A`, `GLU170_A`, `GLY101_A`, `GLY104_A`, `ILE98_A`, `LEU122_A`). At 298 K, `-9.89 kcal/mol` corresponds theoretically to ~$56\text{ nM}$ ($0.056\text{ }\mu\text{M}$), though uncalibrated docking scores frequently overestimate kinase potency and require biochemical `IC50`/`Ki` verification.

---

### 3. ChEMBL Pharmacology & Off-Target Profile
- **Compound Status:** `CHEMBL2106966` (`MW 344.4`, `XLogP 4.2`, `5` rotatable bonds, `QED 0.6996`, SMILES `Cc1ccnc(NC(=O)[C@H](C)c2cccc(C(=O)c3ccccc3)c2)c1`). ChEMBL lists `max_phase: 2.0` (`black_box_warning: 0`, `withdrawn: false`), with no curated mechanism of action records.
- **Recorded ChEMBL Assays:** No ROCK2 (`CHEMBL2973`) or COX-1/COX-2 `IC50`/`Ki` values are deposited in ChEMBL. Available screening data show weak or negligible off-target activity: human HDAC6 (`CHEMBL1865`: `39.14%` and `3.29%` inhibition), SARS-CoV-2 3CL-Pro (`CHEMBL4523582`: `5.87%` inhibition at `20 uM`), and SARS-CoV-2 cytopathic assay (`CHEMBL4303835`: `0.09–13.52%` inhibition).
- **Pharmacological Class & Metabolic Liability:** Piketoprofen is the 4-methylpyridin-2-yl amide derivative of ketoprofen (`PMID:34592918`). Oral systemic delivery risks gut/hepatic amidase hydrolysis releasing free ketoprofen, introducing potent systemic COX-1/COX-2 off-target inhibition.

---

### 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Commercial / OTC Availability:** Verified `CAS:60576-13-8`. Marketed in Europe (e.g., Spain as *Calmatel*) as a `1.8% w/w` (`18 mg/g`) topical cream, gel, or aerosol spray for localized musculoskeletal inflammation (adult/adolescent >12 y dose: `1.5–2 g` applied topically 3×/day, typically ≤7 days OTC).
- **Oral `%F` & Plasma $C_{\max}$ Gap:** No human oral formulation exists, and **human oral bioavailability (`%F`), first-pass amide stability, and unbound plasma $C_{\max}$ are uncharacterized** in PubMed or regulatory databases.
- **Topical Exposure Mismatch:** Topical arylpropionic NSAIDs achieve minimal systemic absorption (typically `<1%` of equivalent oral NSAID plasma $C_{\max}$; rabbit percutaneous studies in `PMID:3487466`). Consequently, approved topical dosing cannot reach systemic unbound plasma concentrations comparable to nanomolar–micromolar ROCK2 engagement, though localized cutaneous/subcutaneous tissue exposure remains plausible.

---

### 5. Clinical Safety Assessment
- **Established Topical Risks:** Multiple clinical reports document allergic contact dermatitis (`PMID:15725293`, `PMID:7774201`) and **photoallergic/photocontact dermatitis** (`PMID:18186752`, `PMID:11016682`), with cross-reactivity to ketoprofen and dexketoprofen (`PMID:15552721`) driven by the photoreactive benzophenone core. UV protection of treated skin is required.
- **Systemic Safety Gaps:** No human chronic oral toxicology, hERG `IC50`, or DILI datasets exist for intact piketoprofen. Systemic repurposing would inherit arylpropionic NSAID class risks (GI mucosal injury/bleeding, nephrotoxicity, cardiovascular risk, and aspirin/NSAID-sensitive bronchospasm).
- **Recommended Next Steps:** (1) Run MD simulation (`100 ns` ROCK2 complex) to check binding stability; (2) measure biochemical human ROCK2 `IC50`/`Ki` (and ROCK1 selectivity); (3) assess hepatocyte/plasma amidase stability to quantify conversion to ketoprofen before considering any systemic `INTERMITTENT_PULSE_ONLY` or localized dermal aging study.