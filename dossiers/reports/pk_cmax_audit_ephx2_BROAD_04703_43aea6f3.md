<!-- task_key=pk_cmax_audit:ephx2_BROAD_04703 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Xaliproden -> EPHX2 / sEH (`ephx2_BROAD_04703`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Dosing, and Human Exposure
- **Clinical Dosing & Discontinuation**: Discontinued Phase 3 oral `5-HT1A` agonist (`SR57746A`, `CHEMBL1512580`, `OpenFDA 404`) tested at **`1 mg` or `2 mg` orally once daily** in ALS (`n=2,077` combined, PMID:15204012), Alzheimer's disease (`NCT00104013`, `NCT00103649`), and oxaliplatin neurotoxicity (`NCT00272051`, `NCT00305188`, `NCT00603577` terminated), discontinued by Sanofi-Aventis for lack of Phase 3 efficacy (PMID:19814656, PMID:19616185).
- **%F, Cmax, Protein Binding, & BBB**: Quantitative human `%F`, plasma `Cmax`, CSF concentrations, and plasma protein binding `%` have not been published in retrieved EuropePMC/PubMed records. Poorly water-soluble (`PMID:39430310`) and highly lipophilic (**`ALogP 6.19`, `PSA 3.24 Å²`, `MW 381.44`**), predicting extensive protein binding and sub- to low-nanomolar unbound exposure at `1–2 mg/day`, despite CNS `5-HT1A` occupancy (`ID50 = 3.3–3.5 mg/kg` p.o. in mice, PMID:19508400).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1512580`)**: `max_phase=3.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `first_approval=null`, `QED 0.52`.
- **Targets vs. EPHX2 (sEH)**: Potent **5-HT1A receptor (`CHEMBL214`)** agonist (`h5-HT1A Ki = 1.0 nM`, `pEC50 = 7.24–7.39`, PMID:19508400). **Zero** experimental `EPHX2` (`CHEMBL2409`) bioactivity in ChEMBL (`7` total records; `0` sEH hits); only computational docking `-11.309 kcal/mol` (`STABLE_BINDER`, `1.916 Å`).
- **Safety Notes**: Serotonergic adverse effects limit dosing above `1–2 mg/day` (PMID:15204012), and preclinical TGF-β1 induction exacerbated radiation-induced intestinal/cardiac fibrosis (PMID:23936211).

## 3. ClinicalTrials.gov & Audit Conclusion
- `5` Phase 3 trials (`0` aging-coded; `NCT00104013` AD). Without published human `Cmax/%F/fu`, and with `1–2 mg/day` oral dosing capped by `1 nM` `5-HT1A` pharmacology and poor aqueous solubility (`ALogP 6.19`), unbound systemic/tissue exposure cannot credibly engage unvalidated `EPHX2` (`PK_LOW_EXPOSURE`).