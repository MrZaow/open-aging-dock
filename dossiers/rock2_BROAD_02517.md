# Tier 1 Primary Audit: Lifirafenib (`BROAD_02517`) vs. ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity repurposing).
- **Rationale:** Lifirafenib (`BGB-283`, `CHEMBL4209157`) is an investigational, ATP-competitive oncology multi-kinase inhibitor targeting RAF family kinases and EGFR (`IC50 = 23–53 nM` and `29 nM`, respectively) with broad off-target kinase inhibition (`VEGFR2 ~108 nM`, `FLT3`, `RET`, `ABL1`, `DDR1/2`), HepG2 cytotoxicity (`IC50 = 500 nM`, `CHEMBL395`), and severe human clinical toxicities including Grade 4 thrombocytopenia, Grade 3 transaminase (ALT) elevation, and 17.6% Grade ≥3 hypertension (`PMID:32182156`).

---

## 2. Target Docking & Literature Novelty
- **Aging Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, `UniProt: O75116`).
- **In Silico Docking Metrics:**
  - Consensus affinity: **`-11.117 kcal/mol`** (`conf1`: `-11.515 kcal/mol`, `conf2`: `-10.718 kcal/mol`)
  - Structural novelty & drug-likeness: `max_tanimoto = 0.3021`, `QED = 0.4175`
  - Binding interactions: `15` total contacts, `2` polar contacts across ATP-cleft residues (`ILE98_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, LYS121_A, MET169_A, ASP218_A, LEU221_A, ASP232_A`).
- **PubMed / ChEMBL Novelty:**
  - Pre-fetched `pubmed_novelty` returned `0` hits linking lifirafenib to ROCK2/aging.
  - EuropePMC search for `("lifirafenib" OR "BGB-283") AND "ROCK2"` returned only 1 broad melanoma review (`PMID:41492362`, 2026) with no experimental ROCK2 validation for lifirafenib.
  - ChEMBL (`CHEMBL4209157`) contains `17` curated activity records and **no reported activity against `CHEMBL2973` (ROCK2)**, indicating that direct ROCK2 repurposing is literature-novel but confounded by potent primary oncology targets.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **ChEMBL Identifiers:** `CHEMBL4209157` (Lifirafenib, Max Phase 2.0) and `CHEMBL4298146` (Lifirafenib maleate, Max Phase 1.0).
- **Primary Targets:**
  - `BRAF` (`CHEMBL5145`): `IC50 = 23.0 nM` (`CHEMBL4184146` / `PMID:28505447`) and `IC50 = 53.0 nM` (`CHEMBL5726780`, `CHEMBL5727546`); potent inhibition of `BRAF V600E` (`IC50 = 23 nM`) and wild-type A-RAF/B-RAF/C-RAF.
  - `EGFR`: Wild-type `IC50 = 29 nM`; `T790M/L858R` mutant `IC50 = 495 nM`.
- **Off-Target Kinases & Cytotoxicity:**
  - Multi-kinase profiling shows inhibition within 10-fold of `BRAF V600E` potency across **VEGFR2 (`IC50 ~108 nM`)**, `DDR1`, `DDR2`, `EPHA3`, `EPHA7`, `EPHB2`, `FLT3`, `ABL1`, `RET`, `MNK2`, and `ZAK`.
  - Cytotoxicity: `HepG2` (`CHEMBL395`) relative `IC50 = 500.0 nM` (`CHEMBL5303711`).

---

## 4. Human Oral Bioavailability, PK & Unbound Cmax Assessment
- **Clinical Dosing (`NCT02610361`, `PMID:32182156` / `PMC7325368`):**
  - Maximum Tolerated Dose (MTD): **`40 mg/day`** orally.
  - Recommended Phase 2 Dose (RP2D): **`30 mg/day`** orally in 21-day cycles.
- **Pharmacokinetics (`PMID:32182156` / `PMC7325368`):**
  - Orally bioavailable in humans with roughly dose-proportional systemic exposure across escalation (`5–60 mg/day`); exact human absolute oral `%F`, plasma protein binding (`%PPB`), and numerical unbound human `Cmax` (`nM`) are not disclosed in `PMC7325368` main text or ChEMBL (referring to proprietary supplements).
  - Exhibits substantial accumulation upon repeat daily dosing (`3.3- to 6.1-fold` for `Cmax` and `3.6- to 7.6-fold` for `AUC0-9` and `AUC0-24`) and a prolonged measurable terminal half-life (`15–59 hours` over 72h sampling; early reports ~110 h).
- **Exposure vs. Predicted Affinity:** Even if lifirafenib achieves low-nanomolar ROCK2 binding consistent with `-11.117 kcal/mol`, clinical exposures at `30–40 mg/day` actively engage `BRAF` (`23–53 nM`), `EGFR` (`29 nM`), and `VEGFR2` (`~108 nM`), leaving **no safe therapeutic window** for selective ROCK2 modulation in an aging indication.

---

## 5. Clinical Safety & Toxicology
- **Phase 1 Trial (`NCT02610361`, `n = 131`, `PMID:32182156` / `PMC7325368`):**
  - **Dose-Limiting Toxicities (DLTs):** Occurred in 6 of 31 evaluable patients (5 at `≥40 mg/day`), including **Grade 4 thrombocytopenia (`n = 5`)** (typically emerging within 2–3 weeks of initial dosing) and **Grade 3 increased ALT (`n = 1`, hepatotoxicity/DILI signal)**. Two expansion patients discontinued due to treatment-related Grade ≥3 thrombocytopenia.
  - **Most Common Grade ≥3 TEAEs (Overall Study):** **Hypertension (`n = 23; 17.6%`)**—consistent with `VEGFR2` inhibition—and **fatigue (`n = 13; 9.9%`)**. During escalation, Grade ≥3 treatment-related TEAEs included thrombocytopenia (`14.3%`), hypertension (`11.4%`), and fatigue (`11.4%`).
- **Clinical Trial Status:** Combination Phase 1 study with mirdametinib (`NCT03905148`) is **`TERMINATED`**.

---

## 6. CAS Verification & Commercial/OTC Availability
- **PubChem Compound:** `CID 89670174` (`MW = 478.4 g/mol`, `XLogP = 3.7`, `3` rotatable bonds).
- **Verified CAS Numbers:** `1446090-79-4` (free base) and `1446090-77-2` (salt/stereoisomer).
- **Availability:** Investigational Phase 1/2 oncology agent only; **not FDA/EMA-approved** and **not commercially available OTC**. Research-grade supply only.