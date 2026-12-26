<!-- task_key=red_team_audit:rock2_CHEMBL1213165 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: DOLUTEGRAVIR SODIUM (`CHEMBL1213165`) vs. ROCK2

**Verdict:** `NEEDS_COUNTER_SCREEN`  
**Prior Verdict Challenged:** `UNCERTAIN_NEEDS_DATA` (reason cited `md_verdict is null`; MD is now complete as `STABLE_BINDER`, `md_rmsd_mean_A = 1.665 Å`).  
**Recommendation on Compute:** **Halt further GPU MD compute.** The bottleneck is no longer conformational stability in silico; it is whether a non-hinge-binding HIV-1 integrase inhibitor (`IC50 = 2.7 nM`) actually inhibits ROCK2 at physiologically reachable unbound concentrations (`<= ~96 nM`).

---

## 1. Challenge to `prior_verdict` & Structural Skepticism
- **Updated MD Status:** Prior audit flagged `md_verdict is null`. Current data shows `md_verdict = STABLE_BINDER` (`mean RMSD = 1.665 Å`) alongside `-9.872 kcal/mol` consensus docking and low scaffold similarity (`Tanimoto = 0.1895`).
- **Critical Structural Red Flag (Absent Hinge Contacts):** Standard ATP-competitive ROCK2 inhibitors rely on canonical hydrogen bonding to the kinase hinge region. The prior audit explicitly noted **hinge contacts are absent**. Dolutegravir's core is a carbamoyl-pyridone Mg²⁺-chelating triad engineered for the two-metal active site of HIV-1 integrase (`CHEMBL3471`, `IC50 = 2.7 nM`), which also drives divalent metal ion chelation in the GI tract (`PMID: 26552713`). Without hinge anchoring, a `1.665 Å` MD-stable pose in ROCK2 risks being a non-productive pocket fit or metal/electrostatic artifact with micromolar (rather than nanomolar) functional potency.

## 2. PubMed Novelty & ChEMBL Target Overlap
- **PubMed Novelty:** **Confirmed novel** (`0` overlapping papers in pre-fetched `pubmed_novelty`). Literature co-mentioning dolutegravir and ROCK inhibitors (e.g., Y-27632) reflects routine stem-cell/brain-organoid culture media protocols used to assess antiretroviral neurodevelopmental effects—not dolutegravir inhibiting ROCK1/ROCK2.
- **ChEMBL Activity Profile (`39` nM records):** All curated bioactivities are against HIV-1 integrase (`CHEMBL3471`: `IC50 = 2.7 nM`, `pChEMBL = 8.57`), HIV-1 antiviral assays (`CHEMBL378`: `EC50 = 0.51–38.0 nM`, `EC90 = 152.0 nM`), or human PK `Cmax` (`CHEMBL372`: `550.81–19409.6 nM`). No human kinome or ROCK2 assay data exist.

## 3. Oral Bioavailability, Metabolism & Clinical PK vs. Affinity Realism
- **Oral Absorption & Formulation:** Per FDA labeling for Tivicay (dolutegravir), absolute human oral bioavailability (`%F`) has not been established, though absorption is rapid (`Tmax = 2–3 h` fasted) and increased `46%–67%` (`Cmax`) by food. Free-acid vs. sodium-salt dispersion differences exist (`PMID: 37383518`), and polyvalent cations reduce permeation (`PMID: 26552713`), but systemic exposure is already well achieved with standard oral tablets—**phytosome/liposomal delivery is not required** to reach micromolar total plasma levels.
- **First-Pass Metabolism:** Cleared primarily via **UGT1A1** glucuronidation with a minor **CYP3A** contribution.
- **Unbound `Cmax` Ceiling vs. ROCK2 Affinity:**
  - At the standard **50 mg QD** adult dose, steady-state geometric mean total `Cmax` is **`3.67 µg/mL`** (`~8.3–8.75 µM`, consistent with mid-range ChEMBL `CHEMBL372` human `Cmax` values of `3505–7368 nM`; `4.15 µg/mL` at 50 mg BID).
  - **Plasma protein binding (PPB) is `>= 98.9%` to `99.3%`** (unbound fraction `~0.2%–1.1%` in healthy subjects, `~0.5%` in HIV-1 patients).
  - Consequently, **peak unbound plasma `Cmax` at 50 mg QD is capped at `~45–96 nM`**.
  - **Realism Gap:** While `45–96 nM` unbound easily saturates HIV-1 integrase (`IC50 = 2.7 nM`), it leaves zero margin if ROCK2 `IC50` is `>= 100 nM` (highly probable given absent hinge contacts).

## 4. Regimen & Clinical Safety Classification
- **Classification:** **`INTERMITTENT_PULSE_ONLY` (conditional on counter-screen) / NOT suitable as a `CHRONIC_DAILY_CANDIDATE` for aging repurposing in its current Rx form.**
- **Cardiac / Renal / CNS Profile:**
  - **hERG / QTc:** Clean; no clinically meaningful hERG inhibition or QTc prolongation.
  - **BBB / CNS:** Crosses the blood-brain barrier into CSF; linked to neuropsychiatric AEs (insomnia, headache, anxiety/depression).
  - **Renal:** Benign `10%–15%` non-progressive serum creatinine increase via **OCT2/MATE1** tubular transport inhibition (not true GFR loss).
- **Serious Warnings & Primary Pharmacology Liabilities:**
  - **No FDA Boxed Warning** for single-entity Tivicay (unlike abacavir-containing combinations).
  - **Hypersensitivity (FDA Section 5.1) & Hepatotoxicity/DILI (FDA Section 5.2):** Rare severe hypersensitivity with organ dysfunction, elevated transaminases, hepatitis, and acute liver failure reported (heightened risk with HBV/HCV co-infection).
  - **Primary Target Liability (`2.7 nM` INSTI):** Chronic or intermittent administration of a potent first-line HIV-1 integrase inhibitor to HIV-unscreened populations risks selecting **INSTI-resistant HIV-1** in undiagnosed carriers, alongside metabolic weight gain and embryo-fetal considerations. Even if ROCK2 activity is confirmed, medicinal chemistry analoging to **ablate HIV-1 integrase binding** while introducing hinge H-bonds would be necessary for chronic geroprotective use.

## 5. Lab & OTC Access
- **CAS & Chemistry:** `1051375-19-9` (`CID: 46216142`, `MW = 441.4 g/mol`, `3` rotatable bonds).
- **Access:** **Not OTC** — strictly a **prescription-only (`Rx`) antiretroviral** (brand Tivicay; generic versions exist globally, including via Medicines Patent Pool licensing). Readily available from commercial chemical vendors as a research standard for in vitro testing.

## 6. Decisive Counter-Screen Plan (Before Any Further Compute)
1. **Biochemical ROCK2 Kinase Assay (radiometric/TR-FRET, ±ATP at Km and 1 mM ATP):** Test dolutegravir sodium (`CAS 1051375-19-9`) up to `10 µM` alongside positive control Y-27632. **Hard Go/No-Go Gate:** `IC50 <= 50–100 nM` (dictated by `~45–96 nM` human unbound `Cmax`). If `IC50 > 200 nM`, immediately drop from repurposing.
2. **Kinome & Metal-Chelation Control:** If `IC50 <= 100 nM`, test sensitivity to Mg²⁺ concentration and profile ROCK1/AGC-family selectivity to verify non-artifactual inhibition.