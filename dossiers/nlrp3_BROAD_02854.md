## Tier 1 Primary Audit: MLN8054 (`nlrp3_BROAD_02854`) vs. NLRP3 (`CHEMBL1741208`)

### 1. Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`). MLN8054 is a discontinued Phase 1 cytotoxic antimitotic Aurora A kinase inhibitor whose clinical development was terminated due to dose-limiting benzodiazepine-like CNS somnolence (`GABAA` off-target), transaminitis, and failure to reach target-modulating plasma concentrations.

---

### 2. Computational Docking & MD Summary
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3, `CHEMBL1741208`)
- **Docking & MD:** Consensus Vina score **`-9.806 kcal/mol`** (`conf1`: `-10.024 kcal/mol`; `conf2`: `-9.588 kcal/mol`; estimated `Kd ~ 65 nM` at 298 K). MD confirmed **`STABLE_BINDER`** (`RMSD = 2.664 Å`, MM interaction energy `-35.29 kcal/mol`) across 12 contacts (4 polar) involving `ALA227_A, ALA228_A, ARG351_A, ARG578_A, GLN624_A, GLU629_A, LEU628_A, PHE410_A, PRO352_A, SER626_A`.
- **Physicochemical & Novelty:** `max_tanimoto = 0.2045` vs. known ChEMBL NLRP3 ligands; `QED = 0.3845`; PubChem `CID:11712649`, MW `476.9 g/mol`, `XLogP = 5.2`, 4 rotatable bonds (lipophilic carboxylic acid).

---

### 3. PubMed Novelty & Mechanistic Confounding
- **Direct NLRP3 Novelty:** Pre-fetched PubMed novelty search returned **0 hits** linking MLN8054 directly to NLRP3 binding.
- **Pathway Confounding:** Recent mechanistic work shows **Aurora A kinase** directly phosphorylates the inflammasome adaptor **ASC**, driving ASC oligomerization and **NLRP3/AIM2** inflammasome activation (`PMID:42706431`). Consequently, any cellular suppression of IL-1β or NLRP3 signaling by MLN8054 is strongly confounded by indirect `4 nM` Aurora A kinase inhibition rather than direct NLRP3 NACHT pocket engagement.

---

### 4. ChEMBL Pharmacology & Off-Target Profile
- **Primary Pharmacology (`CHEMBL259084`):** Potent, ATP-competitive **Aurora A kinase** inhibitor (`CHEMBL2211`, **`IC50 = 4.0 nM`**; mechanism `CHEMBL4722`), with ~43-fold selectivity over **Aurora B** (`CHEMBL1075275`, `IC50 = 172.0 nM`) and >800-fold selectivity over Lck (`CHEMBL258`, `IC50 = 3200 nM`), CK2α (`CHEMBL3629`, `IC50 = 20500 nM`), Chk2 (`CHEMBL2527`, `IC50 = 28000 nM`), and PLK1 (`CHEMBL3024`, `IC50 = 53000 nM`).
- **Critical CNS Off-Target:** MLN8054 binds the **`GABAA` receptor benzodiazepine site** (`IC50 ≈ 490 nM`) with substantial brain penetration, triggering severe CNS sedation in humans (`PMID:20607239`, `PMID:20724522`).

---

### 5. Human PK, Oral Bioavailability & Unbound Cmax vs. Affinity
- **Oral Absorption & Half-Life:** MLN8054 is orally bioavailable (`PMID:17360485`, `PMID:26101564`) with rapid absorption, roughly dose-proportional exposure, and a long terminal half-life of **`30–40 hours`** (`PMID:20724522`, `PMID:20607239`). Exact human `%F` and unbound `Cmax` are not reported in published Phase 1 abstracts, though this acidic benzazepine class exhibits high plasma protein binding (>98%).
- **Exposure Ceiling:** Even with QID divided dosing plus co-administered stimulants (methylphenidate or modafinil), Phase 1 escalation capped at an MTD of `60 mg/day` (QID/M × 14 days). Crucially, investigators concluded that *"reversible somnolence was dose limiting and prevented achievement of plasma concentrations predicted necessary for target modulation"* (`PMID:20607239`). Thus, free plasma `Cmax` at tolerated doses cannot safely sustain systemic target engagement without severe CNS toxicity.

---

### 6. Clinical Safety & Trial Status
- **Terminated Clinical Development:** Both registered Phase 1 oncology trials—**`NCT00249301`** (`n = 61`, `PMID:20607239`) and **`NCT00652158`** (`n = 43`, `PMID:20724522`)—are **`TERMINATED`**. No recommended Phase 2 dose (RP2D) was established, and Millennium/Takeda abandoned MLN8054 in favor of second-generation alisertib (`MLN8237`, `PMID:26101564`).
- **Documented Human Toxicities:**
  1. **CNS Neurotoxicity:** Dose-limiting **Grade 3 reversible benzodiazepine-like somnolence** starting as low as `20 mg/day` (`PMID:20724522`, `PMID:20607239`).
  2. **Hepatotoxicity:** Dose-limiting **transaminitis** at `80 mg/day` QID (`PMID:20724522`).
  3. **Antimitotic / Cytotoxic Liabilities:** On-target `4.0 nM` Aurora A inhibition induces mitotic spindle defects, chromosome misalignment, mitotic arrest/slippage in normal proliferative skin and tumor tissues (`PMID:21148750`), and **Grade 2 oral mucositis** (`PMID:20724522`), posing unacceptable aneuploidy/mutagenicity and tissue-toxicity risks for non-oncology aging indications.

---

### 7. CAS & Commercial Availability
- **CAS Numbers:** `869363-13-3` (free acid), `1203588-98-0` (salt/related form); PubChem `CID:11712649`.
- **Availability:** Discontinued investigational oncology drug; available **only as a preclinical research reagent** (no clinical approval, no OTC or dietary supplement status).