# Tier 1 Primary Audit: Adoprazine (BROAD_00216) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** *(neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is viable)*
- **Compound Identity:** Adoprazine (`SLV313`, `SLV-313`, `CHEMBL221692`, PubChem CID `9887537`, CAS `222551-17-9`, UNII `7SNB18Q89D`; MW `405.5 g/mol`, XLogP `3.7`, 4 rotatable bonds, QED `0.6565`).
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / *HPGD*, `CHEMBL1293255`, UniProt `P15428`).

Although adoprazine achieves a strong consensus docking score (`-10.328 kcal/mol`; Conf1 `-10.586`, Conf2 `-10.069`), stable MD binding (`STABLE_BINDER`, mean RMSD `2.261 Å`, interaction energy `-54.96 kcal/mol`, 18 contacts / 3 polar with `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD302_A`), and represents a novel scaffold (`max_tanimoto = 0.1795`) with zero prior literature linking it to 15-PGDH, it is **disqualified on clinical safety, off-target CNS polypharmacology, and terminated human development**.

---

## 2. Literature & Target Novelty (PubMed / Europe PMC & ChEMBL)
- **Novelty Check:** A structured Europe PMC search (`("adoprazine" OR "SLV313" OR "SLV-313") AND ("15-PGDH" OR "HPGD" OR "15-hydroxyprostaglandin" OR "aging" OR "senescence" OR "sarcopenia")`) returned **0 hits** out of 47 total adoprazine/SLV313 records.
- **ChEMBL Target Gap:** `CHEMBL221692` has **0 recorded bioactivity assays** against `CHEMBL1293255` (UniProt `P15428`). No biochemical `IC50` or `Ki` against 15-PGDH has been measured.

---

## 3. Known Pharmacology & Off-Target Liability (ChEMBL & Literature)
Adoprazine is a discontinued investigational atypical antipsychotic originally developed by Solvay Pharmaceuticals and Wyeth/Pfizer (`PMID:16710314`, `PMID:17880057`, `PMID:24164194`). ChEMBL (`CHEMBL221692`) documents potent sub-nanomolar to low-nanomolar human monoaminergic polypharmacology:
- **5-HT1A receptor (`CHEMBL214`):** `Ki = 0.7943 nM` (pChEMBL `9.10`), agonist `EC50 = 5.888 nM` (`pEC50 = 9.0`, full agonist in `PMID:16710314`)
- **Dopamine D2 receptor (`CHEMBL217`):** `Ki = 3.981 nM` (pChEMBL `8.40`), full antagonist (`pA2 = 9.3`, `PMID:16710314`)
- **Dopamine D3 receptor (`CHEMBL234`):** `Ki = 3.981 nM` (pChEMBL `8.40`), full antagonist (`pA2 = 8.9`, `PMID:16710314`)
- **Dopamine D4 receptor (`CHEMBL219`):** `Ki = 10.0 nM` (pChEMBL `8.00`)
- **5-HT2B receptor (`CHEMBL1833`):** `Ki = 12.59 nM` (pChEMBL `7.90`) — high-risk liability if agonist/chronic engagement occurs (valvulopathy risk)
- **5-HT7 receptor (`CHEMBL3155`):** `Ki = 63.1 nM` (pChEMBL `7.20`)
- **5-HT2A receptor (`CHEMBL224`):** `Ki = 251.19 nM` (pChEMBL `6.60`)
- **Cytotoxicity / Repurposing Screens:** Human Caco-2 `CC50 = 75,900 nM` (`75.9 uM`); SARS-CoV-2 cytopathic `IC50 = 18,590 nM` (`18.59 uM`, selectivity index `4.0`, `CHEMBL4303835`/`CHEMBL614058`).

For systemic 15-PGDH inhibition (a peripheral regenerative/geroscience target), **0.8–4.0 nM CNS D2/D3 antagonism and 5-HT1A agonism** constitute an insurmountable therapeutic-window barrier, introducing extrapyramidal symptoms (EPS), sedation, hypotension/orthostatic falls, autonomic hypothermia (`PMID:16710314`), and neuroendocrine disruption in older adults.

---

## 4. Human Pharmacokinetics, Clinical Trials & Safety Gaps
- **Clinical Trial Terminations:** ClinicalTrials.gov lists two Wyeth/Pfizer Phase 1 multiple-ascending-dose studies of oral sustained-release tablets (`SLV-313 SR`, once daily for 14 days in healthy subjects / schizophrenia): **`NCT00581243`** (`n = 32`, Jan–May 2008) and **`NCT00620568`** (Feb–Mar 2008). **Both trials were `TERMINATED`** before reaching Phase 2 efficacy readouts, despite ChEMBL listing `max_phase = 2.0`.
- **Discontinuation Reason:** `PMID:24164194` explicitly reports that adoprazine was discontinued due to **non-optimal pharmacokinetic properties or insufficient therapeutic efficacy**.
- **PK & Bioavailability (`%F`, `Cmax`):** Quantitative human oral bioavailability (`%F`), unbound plasma `Cmax`, half-life, and MTD dose levels remain **unpublished/proprietary**, preventing any quantitative `Cmax,u / IC50` comparison against 15-PGDH. In rats, oral/systemic behavioral `ED50` spans `0.32–1.7 mg/kg` (`CHEMBL376`), confirming potent central receptor occupancy at low exposure.
- **Safety Data Gaps:** No public human hERG `IC50`, QT prolongation, or clinical DILI datasets are available due to early trial termination.

---

## 5. CAS Verification & Commercial Availability
- **CAS `222551-17-9`** is verified in PubChem (`CID 9887537`).
- Adoprazine is **not an approved drug or OTC product**; it is available strictly as a preclinical/research chemical reagent (e.g., MedChemExpress).