## Executive Summary & Regimen Classification
- **Candidate:** AB-836 (`CHEMBL5314907`, PubChem `CID:152274851`, `CAS 2445597-31-7`)
- **Target:** Monoamine oxidase B / MAO-B (`CHEMBL2039`, `UniProt: P27338` / `AOFB_HUMAN`)
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens).
- **Rationale:** Although AB-836 shows strong computational docking to MAO-B (`-11.76 kcal/mol`) and high structural novelty (`max_tanimoto = 0.2055`), its Phase 1a/1b clinical trial (`NCT04775797`) was **terminated for safety** due to treatment-emergent **alanine aminotransferase (ALT) elevations** in both chronic HBV patients and healthy volunteers dosed beyond 20 days (`PMID:39326502`, `PMID:39231272`).

---

## 1. Computational Binding & Target Novelty
- **Docking & Contact Profile:** Consensus affinity is `-11.76 kcal/mol` (`conf1: -11.667 kcal/mol`, `conf2: -11.853 kcal/mol`) with `13` contacts and `5` polar interactions engaging canonical MAO-B cavity/gating residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `PRO102_A`, `TYR326_A`). Molecular dynamics (`md_verdict`) has not been performed.
- **Physicochemical Profile:** `MW = 400.4 g/mol`, `XLogP = 2`, `QED = 0.6954`, `3` rotatable bonds (`CID:152274851`).
- **PubMed Target Novelty:** `0` PubMed records associate AB-836 (`CHEMBL5314907`) with `UniProt: P27338` (MAO-B), neurodegeneration, or aging.

---

## 2. Known Pharmacology & Off-Target Status
- **Primary Mechanism:** AB-836 is an oral isoquinolinone-based hepatitis B virus (HBV) capsid assembly modulator (CAM) developed by Arbutus Biopharma (`PMID:39231272`).
- **Antiviral Potency (`PMID:39326502`):** Inhibits HBV replication in HepDE19 cells (`EC50 = 0.010 µM` / `10 nM`), cccDNA formation (`EC50 = 0.18 µM` / `180 nM`), and HBsAg production (`EC50 = 0.20 µM` / `200 nM`) in HepG2-NTCP cells.
- **ChEMBL Pharmacology Gap:** The ChEMBL API returned HTTP 500/timeout during lookup, and no experimental MAO-B `IC50`/`Ki` or hERG/off-target binding panel data for `CHEMBL5314907` are published in `PMID:39326502` or `PMID:39231272`.

---

## 3. Human PK, Oral Bioavailability & Exposure vs. Affinity
- **Oral Bioavailability (`%F`) & Tissue Distribution:** Preclinical oral bioavailability ranged from `30%` to `100%` across rodent and non-rodent models with low IV clearance and **high liver-to-plasma accumulation** (intended for hepatic HBV targeting, creating unfavorable hepatic burden relative to CNS MAO-B exposure).
- **Clinical Dosing (`NCT04775797`, `PMID:39326502`):** 28-day once-daily oral dosing at `50 mg`, `100 mg`, and `200 mg` in chronic HBV patients yielded mean serum HBV DNA declines of `2.57`, `3.04`, and `3.55 log10 IU/mL`, respectively.
- **Unbound `Cmax` vs. Target Affinity:** Exact human plasma protein binding (`fu`), human unbound plasma `Cmax`, and CNS/brain penetration metrics remain proprietary/unpublished, preventing quantitative verification of free brain concentration relative to predicted MAO-B affinity.

---

## 4. Clinical Safety & Commercial Availability
- **Hepatotoxicity / Trial Termination (`NCT04775797`):** ClinicalTrials.gov records `NCT04775797` (N = 110) as **`TERMINATED`** (`whyStopped: "Safety"`). Arbutus Biopharma discontinued AB-836 in November 2022 after observing Grade 3/4 ALT elevations in HBV patients and persistent low-grade ALT elevations in extended (>20-day) healthy volunteer cohorts (`PMID:39326502`, `PMID:39231272`). High hepatic partitioning combined with transaminase elevation in healthy subjects represents a clear DILI liability incompatible with chronic or intermittent geroprotective repurposing.
- **CAS & Availability:** Verified `CAS 2445597-31-7` (`CID:152274851`). Not FDA/EMA-approved and not available OTC; sold strictly as a research chemical reagent (e.g., MedChemExpress, Sigma-Aldrich, ProbeChem).