# Tier 1 Primary Audit: E7449 (Stenoparib / 2X-121) vs. NLRP3

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (not suitable as `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` for aging/inflammaging prophylaxis).
- **Summary Rationale:** E7449 (`CHEMBL3644587`, stenoparib / 2X-121) is an investigational Phase 2 oncology cytotoxic/DNA-damage-response drug that inhibits PARP1/2 at ~1–2 nM and tankyrase 1/2 at ~50–115 nM. Beyond its severe on-target genotoxicity/DNA-repair blockade and anaphylaxis/grade ≥3 fatigue liabilities observed in `PMID:32523090`, molecular dynamics against `NLRP3` (`CHEMBL1741208`, `UniProt:Q96P20`) failed with `UNSTABLE_EJECTED` (mean RMSD 5.4 Å), indicating no viable therapeutic window or durable target engagement.

---

## 2. Compound Identity & Commercial / Regulatory Status
- **Name / Synonyms:** E7449, Stenoparib, 2X-121 (`BROAD_01553`)
- **Identifiers:** `CHEMBL3644587` | PubChem `CID:135565981` | **CAS:** `1140964-99-3`
- **Structure / Physicochemical Properties:** `C18H15N5O`, MW `317.35 g/mol`, XLogP `1.1` (ChEMBL ALogP `2.39`), PSA `73.38 Å²`, HBD `2`, HBA `5`, rotatable bonds `2`, `0` Lipinski Ro5 violations, QED `0.7582`.
- **Regulatory & Commercial Availability:** **Investigational Phase 2 oncology drug** (`NCT01618136` completed; `NCT02396433` withdrawn; `NCT03878849` recruiting in recurrent ovarian cancer). **Not FDA/EMA approved and NOT available OTC**; commercially available only as a laboratory research reagent (`CAS 1140964-99-3`).

---

## 3. Target Novelty & Computational Docking / MD Assessment
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, `UniProt:Q96P20`).
- **PubMed Novelty:** `0` PubMed hits linking E7449/stenoparib/2X-121 directly to NLRP3 or inflammasome inhibition (`pubmed_novelty: []`), making this a novel repurposing hypothesis computationally (`max_tanimoto: 0.1707`).
- **Docking vs. Molecular Dynamics:**
  - Static consensus docking scored `-9.82 kcal/mol` (Conf1 `-9.734 kcal/mol`, Conf2 `-9.906 kcal/mol`; `12` contacts, `4` polar interactions involving `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, MET408_A, MET661_A, PHE575_A, THR439_A, TYR443_A`), corresponding nominally to ~63 nM predicted affinity.
  - However, explicit MD simulation **failed** (`md_verdict: UNSTABLE_EJECTED`, `md_rmsd_mean_A: 5.4 Å`, `md_interaction_kcal: -26.01 kcal/mol`), demonstrating that E7449 does not remain stably bound in the NLRP3 pocket.

---

## 4. Known Pharmacology, Off-Targets & PK vs. Affinity
- **Primary Pharmacology & Off-Targets (`CHEMBL3644587`):**
  - **PARP1:** `IC50 ≈ 1.0–2.0 nM` (with PARP1 trapping onto DNA)
  - **PARP2:** `IC50 ≈ 1.0–1.2 nM`
  - **Tankyrase 1 (TNKS1 / PARP5a):** `IC50 ≈ 50–115 nM`
  - **Tankyrase 2 (TNKS2 / PARP5b):** `IC50 ≈ 50 nM` (suppresses canonical Wnt/β-catenin signaling via axin stabilization)
- **Human Oral Bioavailability, Dosing & Plasma Exposure:**
  - Formulated as an orally bioavailable hard gelatin capsule (`50–800 mg` QD in 28-day cycles in `PMID:32523090` / `NCT01618136`; later trials used `600–800 mg/day` BID). Absolute human oral `%F` is not published in `PMID:32523090`; food delays absorption (`Tmax` +2 h) and reduces `Cmax` by ~60% while increasing AUC by ~10%.
  - Steady-state total plasma `Cmax` at 400 mg BID ranges from ~`1.45 to 11.0 µg/mL` (~`4.6 to 34.7 µM` total). Even with substantial plasma protein binding, unbound systemic exposure (`uM`–sub-`uM` range) saturates `1–2 nM` PARP1/2 and `50–115 nM` TNKS1/2 long before reaching any hypothetical, MD-unconfirmed NLRP3 engagement.

---

## 5. Clinical Safety & Toxicology Assessment
- **Human Clinical Trial Safety (`PMID:32523090`, `NCT01618136`, n=41):**
  - Maximum tolerated dose (MTD) was **`600 mg` QD**.
  - Dose-limiting toxicities (DLTs) were **grade 3/4 fatigue** (n=4 at `800 mg`) and **anaphylaxis** (n=1 at `600 mg`).
  - Most frequent grade ≥3 treatment-related adverse event was **fatigue (17.1%, n=7)**, alongside nausea and low-grade lab abnormalities. While myelotoxicity and gut crypt toxicity are lower than first-generation selective PARP or tankyrase inhibitors, E7449 remains an oncology cytotoxic agent.
- **Mechanistic Barriers to Geroprotective Use:**
  - Chronic or pulsed inhibition of **PARP1/2 (`IC50 ~1–2 nM`)** with DNA-PARP trapping impairs base-excision DNA repair, creating unacceptable clastogenic, secondary-malignancy, and reproductive/teratogenic risks in non-oncology aging populations.
  - Concurrent **TNKS1/2 (`IC50 ~50–115 nM`)** blockade perturbs homeostatic Wnt/β-catenin stem-cell signaling.

---

## 6. Conclusion
E7449 (`CHEMBL3644587`, CAS `1140964-99-3`) is **rejected** (`REJECTED_CLINICAL_SAFETY`) for NLRP3-targeted anti-aging repurposing due to (1) failed MD pocket stability (`UNSTABLE_EJECTED`, RMSD `5.4 Å`), (2) potent `1–2 nM` PARP1/2 DNA-trapping and `50–115 nM` TNKS1/2 oncology off-target pharmacology, and (3) clinical toxicities including grade ≥3 fatigue (17.1%) and anaphylaxis (`PMID:32523090`).