# Primary Audit Dossier: Paliperidone (`BROAD_03242`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging/geroprotective regimens).
- **Rationale:** Paliperidone (`CHEMBL1621`, `CAS 144598-75-4`, `CID 115237`) is a launched atypical antipsychotic carrying an **FDA Boxed Warning (`black_box_warning = 1`) for increased mortality in elderly patients with dementia-related psychosis**, alongside nanomolar primary CNS receptor blockade (`D2 Ki = 1.6 nM`, `5-HT2A IC50 = 5.2 nM`), dose-dependent QTc prolongation / hERG channel inhibition (`IC50 = 1000–1300 nM` in ChEMBL; `0.53–0.57 uM` in patch-clamp assays), and unstable molecular dynamics binding (`MARGINAL_BINDER`, `RMSD = 3.912 A`) against NLRP3 (`UniProt Q96P20`).

---

## 2. Compound Identity, Structure & Commercial Availability
- **Name / ID:** Paliperidone (9-hydroxyrisperidone) | `BROAD_03242` | `CHEMBL1621` (max phase `4.0`)
- **CAS Number & PubChem:** `144598-75-4` | PubChem `CID 115237`
- **Physicochemical Properties:** MW `426.5 g/mol`, XLogP `2.2`, rotatable bonds `4`, QED `0.6903`
- **SMILES:** `Cc1nc2n(c(=O)c1CCN1CCC(c3noc4cc(F)ccc34)CC1)CCC[C@@H]2O`
- **Commercial / Regulatory Status:** Prescription-only (`Rx`) second-generation antipsychotic marketed as extended-release oral tablets (Invega, `1.5–12 mg/day`) and long-acting palmitate depot injections (`CHEMBL2107360`). **Not available OTC.** Extensive human clinical trial history exists for psychiatric indications (e.g., `NCT00796471`, `NCT00473434`, `NCT00791232`, `NCT01577186`).

---

## 3. Target Engagement, Computational Docking/MD & PubMed Novelty
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3; `CHEMBL1741208`, `UniProt Q96P20`).
- **In Silico Docking & MD:**
  - Consensus docking score: `-9.702 kcal/mol` (`conf1 = -9.591 kcal/mol`, `conf2 = -9.813 kcal/mol`), max Tanimoto `0.2376` to known NLRP3 ligands, `11` contacts (`2` polar) across `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, MET408_A, PRO352_A, THR439_A, TYR443_A, TYR632_A`.
  - **MD Stability Failure:** Classified as **`MARGINAL_BINDER`** with high mean ligand RMSD (`3.912 A`) and interaction energy `-49.35 kcal/mol`, indicating poor dynamic pose retention.
- **PubMed Novelty Check:**
  - **Indirect Pathway Precedent Only:** `PMID:33290967` (Caso et al., 2021) showed that paliperidone attenuated chronic restraint stress-induced expression of inflammasome proteins (`NLRP3`, `NALP1`, `AIM2`, caspase-1, and IL-1beta) in rat frontal cortex.
  - **Gap:** No direct biochemical `IC50`/`Ki` or biophysical binding evidence exists for paliperidone on human NLRP3 (`Q96P20`); observed anti-inflammasome effects in vivo are likely downstream of monoaminergic receptor modulation.

---

## 4. ChEMBL Pharmacology & Off-Target Liability Profile
Paliperidone exhibits picomolar-to-nanomolar affinity for central monoamine receptors and sub-micromolar-to-low-micromolar cardiac ion channel blockade:
- **Primary Therapeutic Targets (MoA):**
  - Dopamine D2 receptor (`CHEMBL217`): `Ki = 1.6 nM` (`pChEMBL = 8.80`), `IC50 = 8.28 nM` (Antagonist)
  - Serotonin 5-HT2A receptor (`CHEMBL224`): `IC50 = 5.2 nM` (`pChEMBL = 8.28`) (Antagonist)
- **Additional Monoamine Off-Targets:**
  - Dopamine D3 (`CHEMBL234`): `Ki = 7.5 nM`
  - Dopamine D1B/D5 (`CHEMBL1850`): `Ki = 29.0 nM`
  - Dopamine D4 (`CHEMBL219`): `Ki = 38.0 nM`
  - Dopamine D1A (`CHEMBL2056`): `Ki = 554.0 nM`
- **Cardiac Ion Channel Off-Targets:**
  - **hERG / KCNH2 (`CHEMBL240`):** `IC50 = 1000.0–1300.0 nM` (`pChEMBL = 5.89–6.00`) in ChEMBL assays; literature patch-clamp reports `IC50 = 0.53–0.57 uM` (`530–570 nM`).
  - NaV1.5 (`CHEMBL1980`): `IC50 = 25118.86 nM`; KCND3 (`CHEMBL1964`): `IC50 = 63095.73 nM`.

---

## 5. Human Oral PK vs. Predicted Affinity
- **Oral Bioavailability (`%F`):** `28%` (FDA Invega ER label; incomplete lower-GI absorption, primarily renal clearance as unchanged drug).
- **Plasma Protein Binding:** `74%` bound (`fu = 0.26`; mainly alpha-1-acid glycoprotein and albumin).
- **Clinical Exposure (`Cmax`):** Linear dose-proportional PK (`3–12 mg/day` OROS ER; `Tmax ~ 24 h`; steady state in `4–5 days`; high-fat meal increases `Cmax` by `60%`). At the maximum recommended `12 mg/day` oral dose (fed), mean steady-state `Cmax,ss ≈ 45 ng/mL` (`105.5 nM` total; **unbound `Cmax,u ≈ 27.4 nM`**). At `6 mg/day`, expected `Cmax,ss ≈ 22.5 ng/mL` (**unbound `Cmax,u ≈ 13.7 nM`**).
- **Therapeutic Window Failure:** Unbound clinical `Cmax,u` (`13.7–27.4 nM`) already saturates D2 (`Ki = 1.6 nM`) and 5-HT2A (`IC50 = 5.2 nM`) by `8–17x`, causing severe CNS antipsychotic pharmacology far below any speculative NLRP3 engagement (and MD shows `MARGINAL_BINDER` instability at `3.912 A` RMSD).

---

## 6. Clinical Safety Assessment
- **FDA Boxed Warning (`black_box_warning = 1`):** Increased risk of death (cardiovascular/sudden death and infections) in **elderly patients with dementia-related psychosis**. Directly contraindicates aging/geroprotective repurposing.
- **Cardiac / Electrophysiology:** Dose-dependent QTc interval prolongation via hERG blockade (`IC50 = 0.53–1.3 uM`); contraindicated with Class IA/III antiarrhythmics or congenital long QT syndrome due to *Torsades de Pointes* risk.
- **Systemic & CNS Toxicities:** Extrapyramidal symptoms (EPS), tardive dyskinesia, hyperprolactinemia (`PMID:41572773`), neuroleptic malignant syndrome, metabolic dysregulation, and orthostatic hypotension.
- **Conclusion:** Unacceptable clinical safety risk for chronic or intermittent pulse geroprotection, compounded by potent D2/5-HT2A off-target pharmacology and marginal MD stability at NLRP3.