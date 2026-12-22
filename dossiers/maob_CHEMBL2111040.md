# Tier 1 Primary Audit: NEFLUMOZIDE (`CHEMBL2111040`) vs. Monoamine Oxidase B (`CHEMBL2039`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for chronic daily or intermittent anti-aging dosing without de-risking CNS dopamine D2 blockade and hERG liability, and lacking human PK/efficacy data)*
- **Compound Identity:** **Neflumozide** (`CHEMBL2111040`; HCl salt `CHEMBL2107167`; DrugBank `DB21052`; PubChem CID `55463`; CAS `86636-93-3`; UNII `P3WHG5IM2W`; developmental codes `HRP-913`, `P-793913`, `P79-3913`; USAN 1986).
- **Target:** **Monoamine oxidase B (MAO-B)** (`CHEMBL2039`, UniProt `P27338`).

---

## 2. Docking & Target Novelty (PubMed / EuropePMC)
- **Target Validation in Aging:** MAO-B (`P27338`) is an established driver of oxidative stress, astrogliosis, and neurotoxic reactive astrocyte pathology in brain aging, Alzheimer's disease, and Parkinson's disease (`PMID:42219971`, `PMID:42609050`, `PMID:42614481`).
- **In Silico Docking Profile:** Neflumozide exhibits strong predicted binding to MAO-B (`consensus_kcal`: **-11.783 kcal/mol**; `conf1_kcal`: -11.349 kcal/mol; `conf2_kcal`: -12.217 kcal/mol), forming 15 contacts (4 polar) across key substrate/inhibitor cavity and entrance residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `PRO102_A`).
- **Structural & Literature Novelty:** High scaffold novelty relative to known MAO-B inhibitors (`max_tanimoto`: **0.2133**; `QED`: 0.5579). Note that NCBI E-utilities returned HTTP 500/429 during lookup, so literature coverage was verified via EuropePMC: **0 publications** link `"neflumozide"`, `"HRP-913"`, `"P-793913"`, or `"86636-93-3"` to MAO-B or aging. The sole EuropePMC hit for `"neflumozide"` (`PMID:35056151`, 2022) is an *in silico* molecular topology/DrugBank repurposing screen for ALS. Direct biochemical MAO-B `IC50` or `Ki` has never been reported.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **ChEMBL Bioactivity Coverage:** Both `CHEMBL2111040` and `CHEMBL2107167` have **0 quantitative bioactivity (`nM` / `uM`) records**, **0 curated mechanism-of-action entries**, and **0 `drug_indication` records** in ChEMBL.
- **Known Mechanism & Off-Targets:** Historical preclinical literature (e.g., Fielding et al., *Drug Development Research*, 1983) characterizes Neflumozide (`HRP-913`) as a benzisoxazole/benzimidazolinone atypical-type antipsychotic acting primarily as a potent postsynaptic **dopamine D2 and serotonin 5-HT2A receptor antagonist** (structurally related to benperidol and risperidone), rather than a monoamine oxidase inhibitor. Because neither MAO-B `IC50`/`Ki` nor quantitative D2/5-HT2A `Ki` values are curated in ChEMBL, selectivity between MAO-B and primary CNS neuroleptic receptors is completely unknown.

---

## 4. Physicochemical Properties, Human Oral Bioavailability & PK Margin
- **Physicochemical Profile:** Formula `C22H23FN4O2`, MW `394.45` g/mol, `XLogP` `3.6` (ChEMBL `ALogP` `3.88`), `PSA` `67.06` A^2, `HBD` `1`, `HBA` `5`, `RotatableBondCount` `5`, `0` Lipinski Ro5 violations—properties favorable for passive oral absorption and blood-brain barrier penetration.
- **Oral %F, First-Pass Metabolism & Human Cmax:** Although preclinical animal assays reported oral activity at `mg/kg` doses, **human oral bioavailability (%F), gut-liver first-pass clearance, clinical dosing, plasma protein binding, and unbound plasma `Cmax` are completely absent** from public PK compendia (`clinical_trials_count: 0` on ClinicalTrials.gov; ChEMBL `oral: False`, `first_approval: None`). Consequently, the safety/exposure margin between realistic human unbound `Cmax` and any putative nM-range MAO-B affinity cannot be calculated.

---

## 5. Clinical Safety, Toxicity & Availability
- **Clinical Development Status:** Annotated as `max_phase: 2.0` in ChEMBL (USAN assigned in `1986`), but **0 clinical trials** exist in ClinicalTrials.gov, with `first_approval: None` and `availability_type: None`.
- **Safety Liabilities:** While ChEMBL lists `black_box_warning: 0` and `withdrawn_flag: False` (reflecting non-approval rather than benign safety), quantitative **hERG `IC50`**, DILI, carcinogenicity, and human Phase 1/2 tolerability datasets are missing. Crucially, potent central **dopamine D2 antagonism** carries well-established clinical liabilities—extrapyramidal symptoms (EPS), catalepsy, sedation, hyperprolactinemia, and motor impairment observed in preclinical screening—alongside potential class-related QT prolongation/hERG risk shared by substituted piperidine/benzisoxazole antipsychotics.
- **CAS & Commercial/OTC Availability:** CAS **`86636-93-3`** is verified (`PubChem CID 55463`). Neflumozide is **not commercially marketed or available OTC/Rx**; it is restricted to specialty chemical vendors as a laboratory research compound.

---

## 6. Recommended Next Steps (If Pursued)
1. Measure biochemical human MAO-B (`P27338`) and MAO-A `IC50`/`Ki` alongside a counter-screen panel (`D2`, `5-HT2A`, `hERG` patch-clamp `IC50`).
2. Only advance if MAO-B potency (`IC50` < 100 nM) exceeds D2 and hERG affinity by >100-fold and hepatocyte stability/Caco-2 permeability support a viable human unbound `Cmax` margin.