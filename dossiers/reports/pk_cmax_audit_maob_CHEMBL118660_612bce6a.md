<!-- task_key=pk_cmax_audit:maob_CHEMBL118660 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL118660` (Target: MAO-B)

## 1. Compound Identity & Development Status
- **Candidate ID:** `CHEMBL118660` (PubChem CID `2981363`; BindingDB `BDBM50052935`)
- **Chemical Name:** `2-chloro-N-[4-(3,4-dihydro-1(2H)-quinolinylcarbonyl)phenyl]benzamide`
- **Canonical SMILES:** `O=C(Nc1ccc(C(=O)N2CCCc3ccccc32)cc1)c1ccccc1Cl`
- **InChIKey:** `YNDPBCATUFBWKN-UHFFFAOYSA-N`
- **Molecular Formula / MW:** `C23H19ClN2O2` / `390.87 g/mol` (PubChem `390.9`)
- **Development Phase:** `Catalog` / Preclinical (`max_phase: null`, `first_approval: null`, `dosed_ingredient: false`, `oral: false` in ChEMBL)
- **Literature Provenance:** Ogawa et al., *J Med Chem* 1996, 39(18):3547–3555 (PMID `8784453`, DOI `10.1021/jm960133o`, ChEMBL document `CHEMBL1129629`), describing nonpeptide vasopressin V2/V1a receptor antagonists. Note that clinical testing in that paper was initiated for a separate benzazepine alkylamino derivative (`31b`), not this tetrahydroquinoline catalog analog.

---

## 2. Human Dosing & Pharmacokinetic Parameters
- **Oral / Clinical Dosing Regimen:** **None established.** Not an approved drug, OTC product, or clinical-stage investigational agent. No FDA or EMA label exists.
- **Oral Bioavailability (`%F`):** **Unknown / No human data.** In PMID `8784453`, oral activity in the series was linked to benzazepine analogs bearing a basic alkylamino group; `CHEMBL118660` lacks that solubilizing amine (`HBD = 1`, `HBA = 2`, neutral bis-amide) and is flagged `oral: false` in ChEMBL.
- **Plasma Protein Binding (`fu`) & Half-Life (`t1/2`):** **Unknown / No human or published PK data** (0 hits in PubMed/EuropePMC PK searches for `CHEMBL118660` or InChIKey `YNDPBCATUFBWKN-UHFFFAOYSA-N`). Given high lipophilicity (`XLogP = 4.8`, ChEMBL `ALogP = 5.19`, 1 Lipinski Ro5 violation), high nonspecific plasma protein binding (low `fu`) is expected.
- **Human Peak Plasma `Cmax` (Total & Unbound):** **Not available / 0 human PK records.**
- **BBB Penetration:** **Unmeasured.** Physicochemical properties (`MW = 390.87`, `PSA = 49.41 Å²`, `HBD = 1`, `RotBonds = 3`) fall within ranges compatible with passive membrane/BBB permeability, but in the absence of any experimental `Kp,uu`, brain exposure, or systemic PK data, CNS unbound exposure cannot be confirmed.

---

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **ChEMBL Bioactivity Against Target (`MAO-B`):** **No experimental activity reported** for `CHEMBL118660` against human or rodent Monoamine oxidase B (`MAO-B`). The docking consensus score (`-12.29 kcal/mol`) is purely computational.
- **Known Off-Target Activities (ChEMBL):** Only two bioactivity records exist, both in *Rattus norvegicus* radioligand displacement assays from `CHEMBL1129629` (PMID `8784453`):
  - **Vasopressin V2 receptor (`CHEMBL3766`, rat kidney, assay `CHEMBL818806`):** `IC50 = 420.0 nM` (`pChEMBL = 6.38`)
  - **Vasopressin V1a receptor (`CHEMBL2868`, rat liver, assay `CHEMBL820170`):** `IC50 = 1600.0 nM` (`pChEMBL = 5.80`)
- **Unbound `Cmax` vs. Potency:** Because human `Cmax` (total and unbound) is completely uncharacterized, systemic or brain unbound concentrations cannot be shown to approach any plausible nanomolar/sub-micromolar MAO-B IC50. Moreover, any hypothetical systemic exposure sufficient to engage a sub-micromolar target would carry a high risk of off-target vasopressin V2 (`IC50 = 420 nM`) aquaretic/diuretic and V1a (`IC50 = 1600 nM`) hemodynamic effects.
- **ClinicalTrials.gov Aging / Age-Related Trials:** **0 trials found** (`clinical_trials_count: 0`; no NCT IDs exist for `CHEMBL118660`).

---

## 4. Audit Verdict: `PK_LOW_EXPOSURE`
`CHEMBL118660` is an unapproved, non-clinical 1996 screening/catalog compound (`max_phase: null`) with **zero human dosing, zero `%F`, zero `Cmax` (total or unbound), zero clinical trials, and zero experimental MAO-B bioactivity**. With no human PK path or established systemic/CNS exposure and clear preclinical off-target V2/V1a receptor binding (`420 nM` / `1600 nM`), it fails clinical PK reachability under `PK_LOW_EXPOSURE`.