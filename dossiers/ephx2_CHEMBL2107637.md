## Tier 1 Primary Audit: Ecenofloxacin (`CHEMBL2107637`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Overall Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)*

---

### 1. Target & Computational Binding Profile
- **Target:** Human soluble epoxide hydrolase (`EPHX2`, `CHEMBL2409`, `UniProt:P34913`), a bifunctional enzyme whose C-terminal epoxide hydrolase domain relies on the catalytic triad (`Asp335`, `Asp496`, `His524`) and epoxide-positioning hydrogen-bond donors (`Tyr383`, `Tyr466`).
- **Docking & Structural Novelty:** Ecenofloxacin scored **-11.109 kcal/mol** consensus (`conf1`: -11.239 kcal/mol; `conf2`: -10.979 kcal/mol) with low structural similarity to known sEH ligands (`max_tanimoto = 0.1724`) and favorable physicochemical properties (`QED = 0.8511`; `MW = 372.40 Da`; `ALogP = 1.74` / `XLogP = 0`; `PSA = 101.45 Å²`; `HBD = 2`, `HBA = 6`, `0` Lipinski violations).
- **Binding-Site Contacts:** Predicted pose forms 11 total contacts (3 polar) engaging key catalytic/active-site residues (`ASP335_A`, `ASP496_A`, `TYR383_A`, `TYR466_A`, `TRP525_A`, `PHE267_A`, `PRO268_A`, `LEU408_A`, `LEU417_A`, `PHE497_A`). Molecular dynamics validation has not yet been performed (`md_verdict: null`).

---

### 2. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty:** Literature searches across PubMed/EuropePMC returned **0 co-citations** linking `Ecenofloxacin` or `CFC-222` to `EPHX2` or `soluble epoxide hydrolase` (note: NCBI E-utilities returned HTTP 500 during pre-fetch/check, confirmed via EuropePMC exact-phrase query).
- **ChEMBL Bioactivity & Off-Targets:** `CHEMBL2107637` (`max_phase = 2.0`, `withdrawn_flag = false`, `black_box_warning = 0` in ChEMBL metadata) has **0 `nM` bioactivity records** and **0 curated mechanism records** in ChEMBL.
- **Known Mechanism of Action:** Despite sparse ChEMBL annotation, peer-reviewed literature establishes ecenofloxacin (`CFC-222`, developed by Cheil Jedang) as a synthetic broad-spectrum **fluoroquinolone / naphthyridone antibiotic** inhibiting bacterial **DNA gyrase** and **topoisomerase IV** (`PMID:9333049`, `PMID:9533464`, `PMID:8549317`). It exhibits potent antimicrobial activity (`MIC90 = 0.2 µg/mL` vs. *S. pneumoniae* and *S. aureus*, `0.1 µg/mL` vs. *E. coli* in `PMID:9333049`; `MIC90 = 0.5 mg/L` vs. penicillin-resistant *S. pneumoniae* in `PMID:9818754`).

---

### 3. Human Oral Bioavailability, PK & Cmax vs. Affinity
- **Human PK Data Gap:** Animal pharmacokinetics were reported in 1995 (`PMID:8549348`), and mouse infection models demonstrated oral systemic efficacy (`PMID:9333049`, `PMID:9533464`). Early Phase 1 single-ascending-dose reports (25–400 mg oral) indicated rapid absorption and an ~14–19 h serum half-life, but **quantitative human oral bioavailability (`%F`), plasma protein binding, and unbound human `Cmax`** were never published in open peer-reviewed literature prior to program discontinuation (ChEMBL also records `oral: false`).
- **Exposure-Potency Comparison:** Because neither experimental `IC50`/`Ki` against `EPHX2` (predicted low-nanomolar from -11.109 kcal/mol docking, unverified) nor validated human unbound `Cmax` is available, therapeutic target coverage at tolerable human doses remains unestablished.

---

### 4. Clinical Safety, Regulatory Warnings & Commercial Availability
- **Class-Wide Fluoroquinolone Toxicity:** As a systemic fluoroquinolone antibacterial, ecenofloxacin carries severe class-associated toxicological liabilities recognized by FDA and EMA regulators: **tendinitis and tendon rupture, irreversible peripheral neuropathy, CNS adverse effects, QT prolongation/arrhythmia (hERG channel liability), dysglycemia, hepatotoxicity (DILI), and phototoxicity**.
- **Antimicrobial Resistance & Microbiome Disruption:** Chronic daily or repeated intermittent pulse administration of a potent broad-spectrum fluoroquinolone (`MIC90 = 0.2–0.5 mg/L`, `PMID:9333049`, `PMID:9818754`) for non-infectious aging prophylaxis is clinically unacceptable due to gut microbiome ablation and selection of multidrug-resistant pathogens.
- **CAS & Commercial/OTC Status:** PubChem (`CID:178066`) lists CAS numbers **`162301-05-5`** (free base) and **`186827-03-2`**. Clinical development reached Phase 2 (late 1990s) and was **discontinued** (`clinical_trials_count = 0` on ClinicalTrials.gov). Ecenofloxacin is **not FDA/EMA-approved** and has **no commercial or OTC availability**.

---

### 5. Conclusion
Although ecenofloxacin displays novel computational docking to the `EPHX2` (`UniProt:P34913`) catalytic pocket (`-11.109 kcal/mol`, `max_tanimoto = 0.1724`), its status as a **discontinued broad-spectrum fluoroquinolone antibiotic** with severe systemic class toxicities (tendinopathy, neuropathy, QT/CNS risks, microbiome disruption) and missing human `%F`/`Cmax` data precludes both chronic daily and intermittent pulse repurposing (`REJECTED_CLINICAL_SAFETY`).