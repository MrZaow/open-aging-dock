## Executive Summary

**Roxindole** (`CHEMBL431367`, `EMD 49980`, CAS `112192-04-8`, PubChem CID `219050`) is a discontinued Phase 2 clinical dopamine/serotonin modulator developed by Merck KGaA for schizophrenia, major depressive disorder, and Parkinson's disease. Although computational screening identifies roxindole as a structurally novel (`max_tanimoto = 0.1558`) and stable binder (`-10.36 kcal/mol`; MD RMSD `1.093 Å`) to **15-PGDH** (`CHEMBL1293255`, UniProt `P15428`) with zero prior literature linking it to 15-PGDH/prostaglandin catabolism, it exhibits **sub-nanomolar to low-nanomolar polypharmacology** at dopamine D2/D3/D4, 5-HT1A, and alpha1A-adrenergic receptors alongside **profound human pituitary endocrine disruption at 1 mg oral doses**. Combined with the absence of published human PK (`%F`, `Cmax`, `fu`), hERG/DILI toxicology, and experimental 15-PGDH inhibition data, roxindole is rated **`UNCERTAIN_NEEDS_DATA`** overall and **`REJECTED_CLINICAL_SAFETY`** for chronic daily anti-aging use.

---

## 1. Novelty & Computational Fit Against 15-PGDH (`CHEMBL1293255` / UniProt `P15428`)

- **Literature & Trial Novelty**: Zero publications in PubMed/EuropePMC and `0` registered trials on ClinicalTrials.gov connect roxindole to 15-PGDH (`HPGD`).
- **Structural Novelty**: `max_tanimoto = 0.1558` relative to known 15-PGDH ligands; drug-like physicochemical profile (`MW = 346.5 Da`, `XLogP = 4.6`, `6` rotatable bonds, `QED = 0.6176`).
- **Docking & Molecular Dynamics**:
  - Consensus docking score: **`-10.36 kcal/mol`** (`conf1 = -10.744 kcal/mol`, `conf2 = -9.976 kcal/mol`).
  - Binding pocket interactions: `17` total contacts (`2` polar) engaging `LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, and cofactor **`NAD302_A`**.
  - MD simulation: **`STABLE_BINDER`** (`md_rmsd_mean_A = 1.093 Å`, `md_interaction_kcal = -45.9 kcal/mol`).
  - **Gap**: No biochemical `IC50` or `Ki` against human 15-PGDH has been measured experimentally.

---

## 2. ChEMBL Pharmacology & Off-Target Profile

Roxindole is a potent, centrally penetrant monoaminergic ligand (`47` ChEMBL nM records) with sub-nanomolar off-target affinities that are orders of magnitude stronger than typical repurposed docking hits:

| Target (`ChEMBL ID`) | Potency / Affinity | Functional Role & Reference |
| :--- | :--- | :--- |
| D3 dopamine receptor (`CHEMBL234`) | `Ki = 0.4 nM` (`pChEMBL 9.40`); `pEC50 = 9.23` (~`0.59 nM`) | Partial agonist (`Emax = 30–33%`) (`PMID:10431754`, `PMID:12388667`) |
| D2 dopamine receptor (`CHEMBL217`, `CHEMBL339`) | `EC50 = 0.37 nM` (`pChEMBL 9.43`); `Ki = 0.88–14.0 nM`; `IC50 = 5.6–5.95 nM` | Weak partial agonist at hD2S (`Emax = 10.5–11%`), antagonist at hD2L (`pkappaB = 9.05`) (`PMID:10431754`, `PMID:12388667`) |
| 5-HT1A receptor (`CHEMBL273`, `CHEMBL214`) | `IC50 = 0.8 nM` (`pChEMBL 9.10`); `pKi = 9.42` (~`0.38 nM`) | High-affinity partial agonist (`Emax = 59.6%`) + 5-HT reuptake inhibitor (`PMID:10431754`, `PMID:7870927`) |
| D4 dopamine receptor (`CHEMBL219`) | `Ki = 24.0 nM` (`pChEMBL 7.62`); `pKi = 8.23` | Partial agonist (`Emax = 35.1%`) (`PMID:10431754`) |
| alpha1A-adrenoceptor | Potent antagonist (PI depletion assay) | Functional antagonism (`PMID:12388667`) |
| CYP3A4 (`CHEMBL340`) / CYP2C9 (`CHEMBL3397`) / CYP2C19 (`CHEMBL3622`) | Potency `3.98 uM` (`CYP3A4`), `12.59 uM` (`CYP2C9`), `19.95 uM` (`CYP2C19`) | Weak micromolar CYP liabilities |
| EHMT2 (`CHEMBL6032`) / MAPT (`CHEMBL1293224`) / ALOX15B (`CHEMBL2457`) | `2.82 uM` / `22.39 uM` / `25.12 uM` | Weak micromolar off-target hits |

**Selectivity Barrier**: Even if docking (`-10.36 kcal/mol`) translated to mid-nanomolar 15-PGDH inhibition, roxindole engages D2, D3, and 5-HT1A receptors at **`0.37–14 nM`**, leaving no apparent selectivity margin over potent CNS and pituitary targets.

---

## 3. Human Oral PK, Cmax & Exposure Comparison

- **Missing Quantitative PK**: Absolute human oral bioavailability (`%F`), plasma `Cmax`, `AUC`, terminal half-life (`t1/2`), and unbound fraction (`fu`) for roxindole are **not published** in peer-reviewed literature or public regulatory databases (proprietary Merck KGaA Phase 2 data).
- **Clinical Dosing & Inferred Oral Absorption**:
  - **1 mg single oral dose** in healthy males (`n = 6`, `PMID:7813599`) produced rapid central/pituitary pharmacodynamic engagement within 90–150 min, confirming oral absorption and CNS/pituitary exposure.
  - **Clinical trial regimens**: `3–9 mg/day` and up to `30 mg/day` orally in schizophrenia (`PMID:1684439`, `PMID:1353388`) and `15 mg/day` fixed oral dose in major depression (`PMID:7870927`).
- **PK vs. Affinity Assessment**: Because `1 mg` orally already drives maximal pituitary D2 receptor engagement (suppressing prolactin by ~79%), unbound plasma `Cmax` at tolerated clinical doses is likely in the low-nanomolar range. Whether unbound systemic exposure can inhibit 15-PGDH without triggering severe monoaminergic/endocrine effects cannot be established without measured `15-PGDH IC50` and human `Cmax`/`fu`.

---

## 4. Clinical Safety, Endocrine Toxicity & Commercial Status

- **CAS & Commercial Availability**: Verified **CAS `112192-04-8`** (`CHEMBL431367`, `EMD 49980`). Clinical development was **discontinued** after Phase 2/early open trials due to insufficient antipsychotic efficacy in acute schizophrenia (`PMID:1684439`, `PMID:7916543`) and commercial reprioritization. **Not FDA/EMA approved, not available OTC**; available only as a chemical research reagent.
- **Neurotoxicity & Acute Tolerability**: Unlike MPTP, roxindole is not a substrate for MAO, does not form neurotoxic pyridinium metabolites (`ROX+`), and caused no striatal dopamine depletion in mice up to `95.2 mg/kg` s.c. (`PMID:7937563`). Single `1 mg` doses did not alter blood pressure or heart rate (`PMID:7813599`), and open trials reported no extrapyramidal symptoms (`PMID:1684439`). However, higher doses (`4.5–30 mg/day`) caused **dizziness, hypersalivation, hypotonia, nausea/vomiting, and miction disturbance** (`PMID:1353388`), as well as symptom deterioration in 3/20 acute schizophrenia patients (`PMID:1684439`).
- **Endocrine Disruption Liability**: Subchronic dosing (28 days) in humans suppressed basal and TRH-stimulated prolactin to **`26.4%` and `22.8%` of baseline** (`PMID:7604150`), and a single **`1 mg`** dose dropped prolactin from `5.3 ± 1.4` to `1.1 ± 0.4 ug/L` while significantly elevating growth hormone (`p < 0.05`; `PMID:7813599`).
- **Missing Safety Package**: Public hERG `IC50`, DILI, and 2-year carcinogenicity data are unavailable.

---

## 5. Regimen Fit Classification & Next Steps

- **Regimen Classification**: **`REJECTED_CLINICAL_SAFETY`** for chronic daily anti-aging administration (`CHRONIC_DAILY_CANDIDATE` is ruled out by `0.37–14 nM` D2/D3/5-HT1A/alpha1A engagement, ~74–79% prolactin suppression, and GH elevation even at `1 mg`). **`INTERMITTENT_PULSE_ONLY`** would only be reconsidered if experimental 15-PGDH `IC50` proved sub-nanomolar (<`1 nM`) with an acceptable human PK/safety margin.
- **Required Validation Gates**: (1) Recombinant human 15-PGDH (`P15428`) enzymatic `IC50` assay; (2) hERG patch-clamp and hepatotoxicity screening; (3) human PK/plasma protein binding verification.