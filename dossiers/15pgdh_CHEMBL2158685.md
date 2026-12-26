## Tier 1 Primary Audit: ABC-294640 (Opaganib, `CHEMBL2158685`) vs. 15-PGDH (`CHEMBL1293255`)

### 1. Structural & Computational Profile
- **Compound**: ABC-294640 (Opaganib / Yeliva; `CHEMBL2158685`; PubChem `CID: 15604015`; CAS `915385-81-8`; MW `380.9 Da`, `XLogP = 4.7`, `RotatableBondCount = 4`, `QED = 0.82`).
- **Binding & Dynamics**: Strong consensus docking affinity (`-10.456 kcal/mol`; `conf1 = -10.705`, `conf2 = -10.206 kcal/mol`) with a structurally novel adamantane-pyridylmethylamide scaffold (`max_tanimoto = 0.1733` vs. known 15-PGDH ligands). Forms 16 contacts (1 polar) within the NAD+-adjacent catalytic pocket (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`) and remains a `STABLE_BINDER` in MD (`mean RMSD = 1.243 Å`, interaction energy `-39.53 kcal/mol`).

### 2. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty**: PubMed search for `(ABC294640 OR Opaganib) AND (15-PGDH OR HPGD OR hydroxyprostaglandin)` returned **0 hits**, and ChEMBL has **0** bioactivity records linking `CHEMBL2158685` to 15-PGDH (`CHEMBL1293255`). This target hypothesis is completely novel.
- **Known Polypharmacology (ChEMBL & Literature)**:
  - **Sphingosine kinase 2 (`CHEMBL3023`)**: Primary annotated target; competitive inhibitor with `Ki = 9,800–10,000 nM` (`9.8–10.0 µM`, `pChEMBL = 5.00–5.01`; `IC50 = 60,000 nM`, `PMID:20061445`).
  - **Sphingosine kinase 1 (`CHEMBL4394`)**: Inactive (`IC50 > 100,000 nM`).
  - **Cellular / Viral / Other Targets**: Non-protein cellular potency `3,755.3–14,950.2 nM` (`CHEMBL3879801`); SARS-CoV-2 (`CHEMBL4303835`) `IC50 > 20,000 nM`. Functionally inhibits **dihydroceramide desaturase (DES1)** and **glucosylceramide synthase (GCS)** alongside SK2 (`PMID:35855741`, `PMID:42256552`), depleting S1P, accumulating ceramides/dihydroceramides, and suppressing pERK, pAKT, and NF-κB signaling (`PMID:21307639`, `PMID:42256552`).

### 3. Oral Bioavailability, PK & Dose Realism
- **Absorption & Biodistribution**: Preclinically demonstrates good oral bioavailability, a mouse plasma clearance half-life of `4.5 h` (`PMID:20061445`), and broad tissue distribution across liver, small intestine, kidney, and brain (`PMID:42857691`).
- **Clinical Exposure vs. Predicted Affinity**: In the Phase I solid-tumor trial (`PMID:28420720`), oral dosing from 250 mg QD to 750 mg BID showed dose-proportional increases in `Cmax` and AUC, establishing **500 mg BID** as the recommended Phase II dose (RP2D), consistent with Phase I multiple myeloma (`NCT02757326`, `PMID:36460794`) and Phase II mCRPC (`NCT04207255`, `PMID:41981710`) regimens. However, high lipophilicity (`XLogP = 4.7`) and substantial human plasma protein binding (~92–95%) restrict the free (unbound) plasma fraction (`fu ≈ 0.05–0.08`). Because no experimental 15-PGDH `IC50`/`Ki` exists yet, it is unverified whether clinical unbound `Cmax` at 500 mg BID selectively engages 15-PGDH below the micromolar threshold where pro-apoptotic SK2/DES1/GCS inhibition (`~3.8–15 µM`) dominates.

### 4. Clinical Safety & Regimen Classification
- **Clinical Trial Experience**: Evaluated across ~500 patients in Phase 1–2/3 oncology and COVID-19 trials (`NCT04435106`, `NCT04414618`, `NCT03377179`, `NCT04207255`, `NCT02757326`; `NCT02939807` withdrawn) with no FDA black-box warning or major hepatotoxicity signal (and attenuated hepatic steatosis in HFD mice at 100 mg/kg/day, `PMID:42857691`).
- **Safety Liabilities**: Dose-limiting GI toxicity (Grade 3 nausea/vomiting) at 750 mg BID (`PMID:28420720`), neutropenia (`PMID:36460794`), Grade 3 anemia (18%), hypertension (8%), and musculoskeletal AEs (8%) (`PMID:41981710`), plus in vitro disruption of endothelial cell barrier integrity (`PMID:26822263`) and ceramide-driven apoptosis in proliferating cells (`PMID:21307639`, `PMID:42256552`).
- **Regimen Fit Classification**: **`INTERMITTENT_PULSE_ONLY`** — unsuitable as a `CHRONIC_DAILY_CANDIDATE` for healthy-aging prophylaxis due to pro-apoptotic sphingolipid perturbation, hematologic/GI toxicities, and endothelial barrier liability; however, lacks black-box/severe DILI/cardiac toxicity that would mandate `REJECTED_CLINICAL_SAFETY`.

### 5. Lab & OTC Access
- **CAS**: `915385-81-8` (available commercially as a research reagent from chemical suppliers).
- **Clinical/OTC Status**: Proprietary Phase 2/3 investigational drug (RedHill Biopharma, Opaganib / Yeliva); **not** OTC and **not** a low-cost generic.

### 6. Verdict Rationale
`UNCERTAIN_NEEDS_DATA`: 15-PGDH inhibition is completely novel (`0` PubMed/ChEMBL links) with strong docking (`-10.456 kcal/mol`) and MD stability (`1.243 Å` RMSD), plus oral human Phase 2 PK (500 mg BID). Yet without an experimental recombinant 15-PGDH `IC50`/`Ki` proving sub-micromolar potency well below its `9.8 µM` SK2/DES1/GCS pro-apoptotic window and high plasma protein binding, translational viability for tissue-regenerative aging remains unproven.