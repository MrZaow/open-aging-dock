<!-- task_key=red_team_audit:hsd11b1_BROAD_04290 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

# Red-Team Clinical & PK Audit: Tecovirimat (`BROAD_04290`) vs. 11β-HSD1 (`HSD11B1`)

## 1. Executive Critique of Prior Audit & Compute Allocation
- **Prior State:** `UNCERTAIN_NEEDS_DATA` | Docking: `-10.94 kcal/mol` | MD: `STABLE_BINDER` (mean RMSD `1.407 Å`).
- **Audit Assessment:** **Halt further GPU MD compute.** MD already indicates a stable pose for this rigid tricyclic imide (`MW 376.3 g/mol`, `XLogP 2.6`, `RotatableBondCount = 1`, PubChem CID `16124688`), but tecovirimat (`CHEMBL1257073`) is a potent viral orthopoxvirus VP37/OPG057 inhibitor (`EC50` 50–480 nM in ChEMBL; ~2.66 nM reported for OPG057) with **zero experimental evidence of human 11β-HSD1 binding**. More MD cannot substitute for a wet-lab IC50 + 11β-HSD2 selectivity counter-screen.

## 2. PubMed & ChEMBL Novelty Verification
- **PubMed Novelty:** Verified **0 prior publications** linking tecovirimat (`ST-246`, `TPOXX`) to human `HSD11B1` / `11β-HSD1` inhibition (`pubmed_novelty: []`). Pre-fetched PubMed hits (`PMID 42848952`, `PMID 42906372`, `PMID 42886687`, `PMID 42537781`, `PMID 42863368`) exclusively cover orthopoxvirus/mpox antiviral efficacy and computational viral targets (Note: poxviruses encode distinct 3β-HSD virulence genes such as *A44L*, unrelated to human 11β-HSD1).
- **ChEMBL Bioactivity (`CHEMBL1257073`):** 535 total activity records, including 116 `Homo sapiens` / HFF records—exclusively HFF cytotoxicity (`CC50 = 100,000 nM`, `CHEMBL614071`) and human PK/tolerability (`CHEMBL372`), with **no human HSD11B1 or HSD11B2 assay data**.

## 3. Oral Bioavailability, Metabolism & Clinical PK vs. Affinity Realism
- **Absorption & Formulation:** Non-human primate oral bioavailability is ~50%, and human absorption is **strictly food-dependent**—FDA labeling (TPOXX) requires administration within 30 minutes after a moderate-to-high-fat meal.
- **Metabolism:** Cleared primarily via hydrolysis and **UGT1A1 / UGT1A4** glucuronidation (`CL/F ≈ 31 L/hr`, `Vz/F ≈ 1,030–1,356 L`, `t1/2 ≈ 20 hr`).
- **Clinical Exposure vs. Target Window:** At the FDA-approved **600 mg BID (fed)** regimen:
  - Adults `40–120 kg`: steady-state total `Cmax = 2,106 ng/mL` (`≈ 5,597 nM`, CV 33%), `Ctrough = 587 ng/mL` (`≈ 1,560 nM`).
  - Adults `>120 kg` (`NCT04392739`): total `Cmax = 1,300 ng/mL` (`≈ 3,455 nM`, CV 29%), `Ctrough = 585 ng/mL` (`≈ 1,555 nM`).
  - **Plasma Protein Binding:** `77%–82%` (`fu ≈ 0.18–0.23`), yielding **unbound steady-state `Cmax ≈ 1.01–1.29 µM`** (`622–795 nM` in `>120 kg`) and **unbound `Ctrough ≈ 281–359 nM`**.
  - **Realism Check:** Unlike poorly absorbed natural products, tecovirimat achieves low-micromolar unbound human plasma exposure at clinical doses—viable **only if** experimental human HSD11B1 `IC50` is `< 500 nM`.

## 4. Safety, Regimen Fit & Counter-Screen Requirements
- **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`** (investigational; **not** a `CHRONIC_DAILY_CANDIDATE` without dedicated chronic safety data).
- **Clinical Trial & Safety Profile:**
  - Standard antiviral course is 14 days; **28-day oral safety/PK** (600 mg BID) completed in Phase 3 (`NCT04971109`, `NCT02474589`, `NCT04392739`; `NCT06156566` terminated).
  - **Cardiac / Cytotoxicity:** No clinically significant QT prolongation / hERG signal in human safety studies; HFF `CC50 = 100,000 nM`.
  - **Key Liabilities:** (1) Outbreak/post-marketing case reports of **hepatocellular injury** (elevated AST/ALT/LDH); (2) **DDI risks** as a weak **CYP3A4 inducer** and weak **CYP2C19 / CYP2C8 inhibitor**; (3) **BBB penetration** confirmed in animal brain/CSF (beneficial for CNS 11β-HSD1 if intended, but high-dose dog convulsions were noted at large exposure multiples); (4) common headache (>10%) and nausea; (5) **no human safety data beyond 28 days**.
- **Required Counter-Screens Before Further Investment:**
  1. **Human 11β-HSD1 (`HSD11B1`) biochemical `IC50`** (cortisone → cortisol assay) to verify potency `< 500 nM` relative to unbound `Cmax` (~1.0–1.3 µM).
  2. **Human 11β-HSD2 (`HSD11B2`) counter-screen** to exclude off-target cortisol-inactivation blockade (risk of apparent mineralocorticoid excess, hypertension, hypokalemia).

## 5. CAS & Commercial / OTC Access
- **CAS Numbers:** `869572-92-9` (tecovirimat), `816458-31-8`.
- **Lab Access:** Commercially available as a research chemical (e.g., Sigma-Aldrich `SML3863`, MedChemExpress).
- **Clinical / OTC Status:** **Not OTC and no commercial generic.** TPOXX (SIGA Technologies) is prescription-only and tightly controlled via government stockpiles (e.g., U.S. SNS / CDC EA-IND), limiting practical human repurposing outside formal clinical trials.