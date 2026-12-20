<!-- task_key=pk_cmax_audit:cd38_BROAD_04703 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Xaliproden -> CD38 (`cd38_BROAD_04703`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Dosing, and Human Exposure
- **Clinical Dosing & Discontinuation**: Investigational oral `5-HT1A` agonist (`SR57746A`, `CHEMBL1512580`, `OpenFDA 404`) administered at **`1 mg` or `2 mg` orally once daily** in Phase 3 trials for ALS (Study 1 `n=867`, Study 2 `n=1,210`, PMID:15204012), Alzheimer's disease (`NCT00104013` `n=1,455`, `NCT00103649`), and oxaliplatin neuropathy (`NCT00272051` `n=620`, `NCT00305188`, `NCT00603577` terminated). Sanofi-Aventis **discontinued development after Phase 3 efficacy failures** (PMID:19814656, PMID:19616185).
- **%F, Cmax, Protein Binding, & Solubility**: Quantitative human `%F`, plasma `Cmax`, and plasma protein binding `%` are **absent from published EuropePMC/PubMed abstracts**. Xaliproden exhibits poor aqueous solubility (`PMID:39430310`) and extreme lipophilicity (**`ALogP 6.19`, `PSA 3.24 Å²`, `MW 381.44`**, `1` Ro5 violation), implying very high plasma protein binding and sub-nanomolar to low-nanomolar unbound exposure at `1–2 mg/day` oral dosing.
- **BBB Penetration**: Brain-penetrant CNS agonist (`ID50 = 3.3–3.5 mg/kg` p.o. cortical/hippocampal `[3H]WAY100635` displacement in mice, PMID:19508400), with dose-dependent human serotonergic side effects at `1–2 mg/day` (PMID:15204012), though human CSF levels are unquantified.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1512580`)**: `max_phase=3.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `first_approval=null`, `QED 0.52`.
- **Targets vs. CD38**: High-affinity **5-HT1A receptor (`CHEMBL214`)** agonist (`h5-HT1A pKi = 9.00` [`Ki = 1.0 nM`]; `pEC50 = 7.24–7.39` [`41–58 nM`], PMID:19508400); neurotrophic NGF effects occur at `10 nM–1 µM` in vitro (PMID:10369466, PMID:10602316). **Zero** experimental `CD38` (`CHEMBL4660`) bioactivity in ChEMBL (`7` total records); docking `-11.116 kcal/mol` (`MARGINAL_BINDER`, `3.726 Å`).
- **Safety Notes**: Dose-limiting serotonergic adverse effects at `2 mg/day` (PMID:15204012); preclinical oral dosing enhanced radiation-induced intestinal/cardiac injury via TGF-β1 induction (PMID:23936211).

## 3. ClinicalTrials.gov & Audit Conclusion
- `5` Phase 3 trials (`0` aging-indexed, `NCT00104013` in AD), all discontinued/completed without approval. Low `1–2 mg/day` clinical dosing, missing human PK, `ALogP 6.19` poor solubility, `1 nM` 5-HT1A saturation, and zero `CD38` experimental activity enforce `PK_LOW_EXPOSURE`.