# Primary Scientific Audit: Axamozide (`CHEMBL436052`) vs. MAO-B (`CHEMBL2039`)

## 1. Executive Summary & Verdict
* **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
* **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens without experimental de-risking; see Section 5)*
* **Compound Identity:** **Axamozide** (research code **HR 723** as HCl salt; `CHEMBL436052`; PubChem `CID 170359`; CAS `85076-06-8`; UNII `MCG9O55T6K`; `C21H22ClN3O3`; MW `399.88` g/mol; QED `0.7323`; XLogP `4.7`, ChEMBL ALogP `3.46`, PSA `59.49` Å², 0 Ro5 violations).
* **Target:** Human Monoamine oxidase B (MAO-B; `CHEMBL2039`; UniProt `P27338`).

Axamozide is a discontinued/unmarketed Phase 2 benzodioxan-piperidinyl-benzimidazolone neuroleptic (`PMID:2883318`). While in silico docking predicts strong binding to the MAO-B substrate/FAD cavity (`-11.684 kcal/mol`) with high structural novelty (`max_tanimoto = 0.1781`), **zero experimental MAO-B activity data, zero human pharmacokinetic (`%F`, `Cmax`) data, and zero clinical safety/hERG datasets exist in public repositories**. Critically, its only confirmed biochemical target is potent **dopamine D2 receptor antagonism (`Ki = 30.0 nM`)**, creating an immediate pharmacological conflict and CNS/cardiac safety liability for geroprotective repurposing.

---

## 2. Target Novelty & In Silico Binding Assessment
* **PubMed / Literature Novelty:** **High (untested on MAO-B).** Pre-fetched PubMed novelty (`n = 0`) and EuropePMC queries (`0` hits for `"axamozide"` or `"85076-06-8"`; only `PMID:2883318` for `"HR 723"`) confirm no published link between axamozide and MAO-B (`CHEMBL2039`, UniProt `P27338`).
* **Docking & Active-Site Interactions:**
  * Consensus score: **`-11.684 kcal/mol`** (`conf1 = -11.869 kcal/mol`, `conf2 = -11.499 kcal/mol`).
  * Structural novelty vs. known MAO-B ligands: **`max_tanimoto = 0.1781`**.
  * Pocket contacts (`10` total, `2` polar): `FAD600_A`, `CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`—spanning both the FAD cofactor region and the MAO-B hydrophobic entrance/substrate cavity (`ILE199` gating residue).
  * **MD Status:** Not yet performed (`md_verdict: null`).

---

## 3. ChEMBL Pharmacology & Off-Target Conflict
* **Verified Primary Pharmacology (`CHEMBL1123926` / `PMID:2883318`):**
  * **D(2) dopamine receptor (`CHEMBL3998`; bovine caudate `[3H]spiroperidol` displacement, PubChem `AID 62195`, UniProt `P20288`):** **`Ki = 30.0 nM`** (`pchembl_value = 7.52`).
  * **In vivo neuroleptic potency (mouse `CHEMBL375`, apomorphine-induced climbing):** **`ED50 = 0.09 mg/kg` PO** (range `0.02–0.42 mg/kg`) and **`ED50 = 0.21 mg/kg` IP** (range `0.11–0.41 mg/kg`).
  * **Rat catalepsy (`CHEMBL376`):** **`ED50 > 40.0 mg/kg`** (catalepsy/antiapomorphine ratio `> 444`).
  * Secondary literature/chemical annotations also describe 5-HT2 antagonism and calcium-channel modulation typical of benzodioxan-substituted neuroleptics.
* **Mechanistic Conflict with MAO-B:** MAO-B inhibition is pursued in aging/neurodegeneration to preserve synaptic dopamine and reduce oxidative deamination (`H2O2`) stress. Concurrent **`30.0 nM` D2 receptor blockade** functionally opposes dopaminergic signaling and is likely to dominate in vivo CNS pharmacodynamics at any micromolar or sub-micromolar exposure required to inhibit MAO-B (unless axamozide proves to be a sub-nanomolar MAO-B inhibitor, which is unproven).

---

## 4. Human Pharmacokinetics, Dose & Exposure Gap
* **Oral Bioavailability (`%F`) & First-Pass Metabolism:** **Unknown in humans.** ChEMBL route flags are unannotated (`oral: false`, `parenteral: false`, `topical: false`), and PubMed/EuropePMC contain zero human PK or hepatic clearance/first-pass studies. Preclinical mouse comparison (`ED50 0.09 mg/kg` PO vs. `0.21 mg/kg` IP in `PMID:2883318`) suggests oral CNS absorption in rodents, but human `%F` cannot be extrapolated.
* **Unbound Plasma `Cmax` vs. Predicted Affinity:** **Unknown.** No human clinical dose, plasma `Cmax`, plasma protein binding, or brain-to-plasma ratio is reported (`clinical_trials_count = 0`; `pubmed_pk_safety = []`). Consequently, target engagement margins against MAO-B (`IC50`/`Ki` unknown) vs. D2 (`Ki = 30.0 nM`) cannot be quantified.

---

## 5. Clinical Safety, Regulatory & Commercial Availability
* **Regulatory & Trial Status:** Listed in ChEMBL (`CHEMBL436052`) as `max_phase = 2.0`, `withdrawn_flag = false`, `black_box_warning = 0`, with no curated `drug_indication` or `mechanism` records and **`0` registered trials on ClinicalTrials.gov**.
* **CAS & Commercial/OTC Availability:** Verified CAS **`85076-06-8`** (WHO INN: Axamozide). **Not approved and not available OTC**; solely distributed as a research/reference chemical.
* **Safety Gaps & Structural Alerts:** No published hERG IC50, DILI, carcinogenicity, or reproductive/endocrine toxicity datasets exist in open literature. However, two major safety barriers preclude chronic or pulse aging use without profiling:
  1. **Dopaminergic Neuroleptic Liability (`Ki = 30.0 nM` D2):** Risk of sedation, extrapyramidal motor symptoms, cognitive blunting, and hyperprolactinemia (endocrine toxicity) in older adults.
  2. **Scaffold hERG / Cardiac Risk Alert:** The basic piperidine + chlorobenzimidazolone neuroleptic pharmacophore shares structural features with QT-prolonging antipsychotics (e.g., pimozide/droperidol), requiring direct hERG patch-clamp profiling.
* **Regimen Fit Classification (`CHRONIC_DAILY_CANDIDATE` vs. `INTERMITTENT_PULSE_ONLY` vs. `REJECTED_CLINICAL_SAFETY`):** **`REJECTED_CLINICAL_SAFETY`** under current evidence—unsuitable for either chronic daily or intermittent pulse geroprotective dosing given potent D2 neuroleptic antagonism (`Ki = 30.0 nM`), uncharacterized human PK/safety/hERG profile, and non-marketed status.

---

## 6. Next Experimental Gates (Required to Resolve `UNCERTAIN_NEEDS_DATA`)
1. Run molecular dynamics (MD) simulation on the MAO-B (`P27338`) docked pose to verify binding stability near `FAD600_A` and `ILE199_A`.
2. Measure biochemical human MAO-B and MAO-A `IC50`/`Ki` to test whether potency exceeds the `30.0 nM` D2 off-target affinity.
3. Perform hERG `IC50`, hepatocyte/HepG2 cytotoxicity, and human microsome/hepatocyte intrinsic clearance assays before any further repurposing consideration.