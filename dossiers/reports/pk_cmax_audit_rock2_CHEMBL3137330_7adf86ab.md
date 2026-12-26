<!-- task_key=pk_cmax_audit:rock2_CHEMBL3137330 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics & Repurposing Audit: CABOTEGRAVIR SODIUM (`CHEMBL3137330`) vs. ROCK2

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Compound & Regimen Overview
* **Identifiers:** Cabotegravir sodium (`CHEMBL3137330`, PubChem CID `46215800`, CAS `1051375-13-3`, salt MW `427.3 g/mol`; free acid MW `405.35 g/mol`).
* **Approved Clinical Dosing:** Approved as an HIV-1 integrase strand transfer inhibitor (INSTI). Oral **Vocabria** is dosed at **30 mg once daily (QD)** (typically as a 1-month oral lead-in or bridging therapy before/between long-acting intramuscular cabotegravir injections).
* **Oral Bioavailability (`%F`):** **Not established** in humans per FDA prescribing information. Absorption is rapid (`Tmax ≈ 3 h`), and a high-fat meal increases `AUC` and `Cmax` by only ~14% (not clinically significant). Cabotegravir sodium has poor aqueous solubility, motivating alternative formulation research such as hydrogel-forming microarray patches (`PMID: 35738464`).

### 2. Human Plasma PK, Unbound Exposure & BBB Penetration
* **Steady-State Oral Exposure (30 mg QD):** Geometric mean total `Cmax` = **`8.1 µg/mL`** (`8,100 ng/mL` ≈ **`20.0 µM`** based on free acid MW `405.35 g/mol`), `Ctrough` = **`4.7 µg/mL`** (`11.6 µM`), `AUCτ` = **`146 µg·h/mL`**, and mean terminal half-life `t1/2` = **`41 hours`**.
* **Plasma Protein Binding (`fu`) & Unbound `Cmax,u`:** Cabotegravir is extensively bound to plasma proteins (**`>99%`** in FDA labeling, `fu < 0.01`; **`>99.8%`** in clinical PK/CSF literature, `fu ≤ 0.002`).
  * At `fu ≤ 0.002`: **Unbound `Cmax,u` ≤ `40.0 nM`** (`0.040 µM`).
  * At conservative FDA upper bound (`fu < 0.01`): **Unbound `Cmax,u` < `200 nM`** (`0.20 µM`).
* **BBB / CSF Penetration:** In HIV-infected adults receiving long-acting injectable cabotegravir (`PMID: 31873746`), the median total **CSF-to-plasma ratio is `0.003` (0.3%; range `0.002–0.004`)**, yielding total CSF concentrations of **`11–13 ng/mL` (`~27–32 nM`)**, consistent with passive equilibration of the unbound plasma fraction (`~0.2–0.3%`).

### 3. Target Potency vs. Unbound Exposure & ClinicalTrials.gov Check
* **ROCK2 Potency Gap:** ChEMBL contains **`0` measured nM activity records** for cabotegravir against human ROCK2, and `md_verdict` is `null`. While the consensus docking score of **`-10.018 kcal/mol`** corresponds to an idealized thermodynamic `Kd` of `~45–87 nM` (`298–310 K`), unvalidated off-target docking scores for non-kinase scaffolds (HIV INSTI) typically overestimate biochemical potency by 1–3 orders of magnitude (realistic `IC50 ≥ 1–10 µM`). Even against the idealized `~45–87 nM` estimate, unbound plasma `Cmax,u ≤ 40 nM` (and CSF `~27–32 nM`) fails to achieve a meaningful pharmacological margin (`Cmax,u / IC50 < 1`).
* **Clinical Trials & Safety Context:** No ClinicalTrials.gov studies evaluate cabotegravir for ROCK2, aging, or longevity; sampled trials (`NCT06033547`, `NCT02799264`, `NCT02076178`, `NCT02478463`, `NCT01648257`) all examine HIV PK/formulations/safety. Key label liabilities include **hepatotoxicity** (liver chemistry monitoring recommended), **serious hypersensitivity reactions**, and an **HIV-1 drug-resistance boxed warning** for PrEP (`Apretude`) in undiagnosed HIV infection.

### 4. Conclusion
Because extreme plasma protein binding (`>99.8%`, `fu ≤ 0.002`) restricts unbound systemic `Cmax` to **`≤ 40 nM`** (and CSF to `~27–32 nM`) with unestablished oral `%F` and zero confirmed ROCK2 biochemical activity, cabotegravir sodium receives **`PK_LOW_EXPOSURE`**. Biochemical `ROCK2` `IC50` screening (`< 10 nM` required) would be needed before any repurposing consideration.