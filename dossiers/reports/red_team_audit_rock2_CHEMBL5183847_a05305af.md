<!-- task_key=red_team_audit:rock2_CHEMBL5183847 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: Ensitrelvir (`CHEMBL5183847`) vs. ROCK2

**Task Key:** `red_team_audit:rock2_CHEMBL5183847`  
**Prior Verdict:** `UNCERTAIN_NEEDS_DATA` (`consensus_kcal = -10.22`, `md_verdict = STABLE_BINDER`, `md_rmsd_mean_A = 1.53`)  
**Audit Verdict:** **`NEEDS_COUNTER_SCREEN`**  
**Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`** *(contingent on biochemical ROCK2 confirmation; unsuitable for chronic daily aging use)*

---

## 1. PubMed & ChEMBL Novelty Check
- **Novelty confirmed:** Targeted PubMed search for `(ensitrelvir[Title/Abstract] OR S-217622[Title/Abstract]) AND (ROCK2 OR ROCK1)` returned **0 publications** (`pubmed_novelty: []`).
- **ChEMBL activity profile (`CHEMBL5183847`):** All 39 nM activity records are restricted to coronavirus protease/antiviral assays—primarily SARS-CoV-2 Replicase polyprotein 1ab / 3CLpro (`CHEMBL4523582`, IC50 = `0.013 nM`, `10.0 nM`, `13.0 nM`), SARS-CoV-2 cellular assays (`CHEMBL4303835`, EC50 = `290–500 nM`, IC50 = `370 nM`), SARS-CoV (`CHEMBL4303836`, EC50 = `210 nM`), MERS-CoV (`CHEMBL4296578`, EC50 = `1400 nM`), and Vero C1008 cytotoxicity (`CHEMBL4303840`, CC50 > `100,000 nM`).
- **Red-team flag:** Zero experimental ROCK2 or human kinome data exist for ensitrelvir. Because it was specifically engineered as a non-covalent, non-peptidic viral cysteine protease (3CLpro) inhibitor, an in silico kinase ATP-pocket binding pose (`-10.22 kcal/mol`, RMSD `1.530 Å`) requires wet-lab confirmation before allocating additional GPU MD compute.

---

## 2. Oral Bioavailability, Metabolism & Clinical PK vs. Affinity Realism
- **Oral absorption & formulation:** While absolute human `%F` is not formally established in IV mass-balance studies, preclinical rat oral bioavailability is ~`85.5%` and human PK demonstrates rapid, extensive oral absorption (`Tmax` `2.5–3.25 h` fasted; delayed to `6–8 h` with food without meaningful AUC loss). Standard oral tablet delivery is sufficient—no phytosome, liposomal, or sublingual formulation is required.
- **Metabolism & half-life:** Primarily cleared hepatically by **CYP3A4/CYP3A5**, with unchanged parent drug accounting for `≥90%` of circulating plasma species. Terminal half-life (`t1/2`) is prolonged: `42.2–48.1 h` (single dose) and `48.7–58.9 h` (multiple dose).
- **Unbound plasma `Cmax,u` calculation (MW = `531.9 g/mol`, PubChem `CID 162533924`, `XLogP 2.5`):**
  - Standard 5-day clinical regimen (375 mg Day 1 loading dose, 125 mg Days 2–5): geometric mean total `Cmax` is `19.7–30.4 µg/mL` on Day 1 (`37.0–57.2 µM`) and `~24.8 µg/mL` (`46.6 µM`) at Day 5 steady state.
  - Human plasma protein binding (predominantly HSA) is high (`97.7%–98.7%`), yielding an unbound fraction `fu = 0.013–0.023`.
  - **Estimated steady-state `Cmax,u`:** `46.6 µM × (0.013 to 0.023)` ≈ **`0.61–1.07 µM` (`610–1,070 nM`)** (range `~0.48–1.32 µM` across Day 1/Day 5 cohorts).
- **PK/affinity realism:** Unlike poorly absorbed natural products, ensitrelvir achieves sub-micromolar to low-micromolar unbound human plasma exposure. However, to achieve meaningful ROCK2 engagement at clinical doses, an experimental **ROCK2 IC50 well below `1 µM` (ideally `≤100–300 nM`)** must be demonstrated.

---

## 3. Regimen & Clinical Safety Fit (Resolving Prior Audit Flags)
- **hERG / Cardiac safety (Resolved — Low Risk):** Regulatory filings (PMDA/EMA/FDA reviews) report in vitro hERG `IC50 > 100 µM` (>90× above `Cmax,u`), and clinical concentration-QTc analyses show **no clinically meaningful QTc prolongation** at therapeutic exposure.
- **Hepatotoxicity / DILI (Low acute direct risk; chronic unestablished):** Pooled 5-day trials (e.g., `NCT05305547`, `NCT05897541`; meta-analyses PMIDs `42371105`, `40742497`) show mostly mild-to-moderate AEs comparable to placebo without a primary direct DILI signal (`NCT05409911` evaluated hepatic impairment). However, multi-month chronic safety is not established (long-COVID `RESILIENCE` protocol PMID `41183079` is investigating extended use).
- **Critical DDI liability (Strong CYP3A + P-gp/BCRP inhibitor):** Ensitrelvir is a **strong CYP3A inhibitor** (and P-gp/BCRP inhibitor; e.g., DDI study `NCT06775730` / PMID `41915378`). Co-administration is contraindicated with strong CYP3A inducers (rifampin, carbamazepine, phenytoin, enzalutamide, St. John's wort) and narrow-therapeutic-index CYP3A substrates including **simvastatin**, **lomitapide** (severe hepatotoxicity risk), **colchicine**, **quinidine**, **triazolam**, and **ergot derivatives**. Combined with its `48.7–58.9 h` multi-dose `t1/2`, CYP3A inhibition persists post-dose.
- **Regimen verdict (`INTERMITTENT_PULSE_ONLY`):** Polypharmacy in older/aging populations makes **chronic daily** dosing clinically unsafe/impractical due to severe CYP3A DDI risk and missing chronic toxicity data. Only an intermittent pulse regimen could be considered if ROCK2 potency is verified.

---

## 4. Lab & OTC Access
- **CAS:** `2647530-73-0` (also `2796272-89-2` in PubChem).
- **Research vendors:** Widely available as an in vitro reagent/reference standard from **MedChemExpress (MCE)**, **Sigma-Aldrich**, **Cayman Chemical**, and **Selleckchem**.
- **OTC / Generic status:** **Not OTC and no cheap generic.** Proprietary prescription antiviral (Xocova/Zokovea, Shionogi; approved in Japan, Phase 3 global trials `NCT05305547`, `NCT05897541`).

---

## 5. Required Counter-Screens Before Further GPU Compute
1. **Biochemical ROCK2 IC50 & kinase selectivity panel** (including **ROCK1** and vasodilatory kinase off-targets to gauge hypotension risk): require `ROCK2 IC50 ≤ 300–500 nM` (below `Cmax,u ~ 0.61–1.07 µM`) before running additional MD.
2. **Primary-target confirmation:** Verify whether any observed cellular phenotype is confounded by off-target human cysteine protease or CYP3A effects.