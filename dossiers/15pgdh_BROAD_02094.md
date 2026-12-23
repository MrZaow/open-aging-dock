# Tier 1 Primary Audit: Halopemide (`BROAD_02094`) vs 15-PGDH (`CHEMBL1293255`)

## 1. Executive Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY` (as a direct clinical repurposing candidate; **scaffold-only chemical starting point**)
- **Regimen & Safety Fit:** **`REJECTED_CLINICAL_SAFETY`** — Although halopemide (`CHEMBL245621`, CAS `59831-65-1`, PubChem CID `65490`) is a structurally novel computational hit against 15-PGDH (UniProt `P15428`) with favorable in silico binding, direct human repurposing for aging indications is precluded by high-affinity dopamine D2 antagonism (`IC50 = 7.0 nM`), potent dual PLD1/PLD2 inhibition (`IC50 = 8–310 nM`), broad biogenic-amine GPCR/ion-channel promiscuity (~41/68 Panlabs off-targets at `10 uM`), butyrophenone-class hERG/QT risk, and a ChEMBL moderate hepatotoxicity signal (`27.0%`).

---

## 2. Computational Hit Profile & PubMed Novelty
- **In Silico Docking & MD (`15pgdh` / `CHEMBL1293255` / UniProt `P15428`):**
  - Consensus score: `-10.602 kcal/mol` (`conf1 = -10.93 kcal/mol`, `conf2 = -10.274 kcal/mol`)
  - MD simulation: `STABLE_BINDER` (mean RMSD `1.765 Å`, interaction energy `-50.49 kcal/mol`)
  - Binding pocket engagement: `16` contacts (`4` polar) spanning `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`, and `PHE185_A`
  - Novelty & drug-likeness: `max_tanimoto = 0.2278`, `QED = 0.6707`
- **PubMed Novelty Check:**
  - `0` publications linking halopemide to `15-PGDH`, `HPGD`, or prostaglandin dehydrogenase degradation (`pubmed_novelty = []`). This is a **novel** computational repurposing hypothesis, with **no experimental biochemical `IC50`/`Ki` yet measured** against human 15-PGDH (`P15428`).

---

## 3. Known Pharmacology & Off-Target Liability (`CHEMBL245621`)
Halopemide (R 34301, NSC 354856) is a discontinued Janssen Phase 2 butyrophenone-derived neuroleptic (`0` active/registered trials on ClinicalTrials.gov) later repurposed as a chemical biology probe for phospholipase D (`PMID:6398861`, `PMID:17317170`, `PMID:19064628`, `PMID:25210004`).
- **Primary CNS Target (`CHEMBL217`, Dopamine D2 receptor):** `IC50 = 7.0 nM` (`pIC50 ~ 7`), mediating antipsychotic/neuroleptic activity (`PMID:2984638`, `PMID:6398861`) and acute dyskinesias in primate models (`PMID:6798615`), with occasional clinical akathisia and potential endocrine/prolactin perturbation.
- **Phospholipase D (`CHEMBL2536` PLD1 / `CHEMBL2734` PLD2):** Potent dual inhibitor with ChEMBL `IC50` values of `8.0–220.0 nM` (PLD1, including `11.0 nM` on `CHEMBL3308939` and `21.0 nM`) and `280.0–6500.0 nM` (PLD2, commonly `300.0–310.0 nM`; `PMID:17317170`).
- **Broad Off-Target Promiscuity:** Literature profiling (Ricerca/Eurofins Panlabs 68-target panel at `10 uM`) flagged activity across ~41/68 biogenic amine GPCRs, transporters, and ion channels, driving medicinal chemistry campaigns to abandon the raw halopemide core in favor of cleaner scaffolds (`PMID:25210004`).
- **Safety Flags (hERG, Hepatotoxicity, Growth Perturbation):**
  - Basic lipophilic alkyl-amine butyrophenone architecture (`MW 416.9`, `XLogP 3.7`) carries recognized **hERG/QT prolongation class liability** (dedicated patch-clamp `IC50` not established in ChEMBL).
  - ChEMBL `CHEMBL3879801` annotates a **moderate hepatotoxicity** signal (`27.0%`, `1.0`), alongside growth-rate perturbations in U2OS (`CHEMBL615023`), HEK-293T (`CHEMBL3706568`), and fibroblasts (`CHEMBL5314315`), though historical psychiatric cohorts (`>100` patients) reported normal routine clinical biochemistry (`PMID:6398861`).

---

## 4. Oral Bioavailability, Human PK & Dose Realism
- **Human Clinical Exposure (`PMID:6398861`):** Oral psychiatric regimens of `10–20 mg` twice daily (`20–40 mg/day`) achieved total plasma concentrations of `100–360 ng/mL` (`~240–864 nM` total; `MW 416.9 g/mol`). CNS penetration peaks at `1–2 h` in rat brain with minimal parent drug remaining by `8 h` (`PMID:29759`).
- **Bioavailability (`%F`) & Unbound `Cmax` Gap:** Exact human oral `%F`, first-pass hepatic extraction/conjugation, and human plasma protein binding (`fu`) for halopemide are **not established** in ChEMBL (`oral = False`) or public DMPK records; closely related halopemide/PLD analogs show only ~18–25% oral `%F` and high hepatic clearance in rat models.
- **Exposure vs. Target Selectivity:** Even assuming `1–10%` unbound fraction (`~2.4–86 nM` free `Cmax`), plasma exposures sufficient to engage a hypothetical sub-micromolar 15-PGDH target will **saturate D2 receptors (`7.0 nM`) and PLD1 (`8–21 nM`)**, creating an insurmountable selectivity window problem for non-psychiatric aging therapy.

---

## 5. Commercial & Lab Access
- **CAS Number:** `59831-65-1` (verified via PubChem CID `65490`).
- **Availability:** **Not OTC** and **not an approved/generic medication** (discontinued Phase 2 investigational drug). Available solely as a research reagent from chemical suppliers (Sigma-Aldrich, Cayman Chemical, MedChemExpress) for biochemical assay validation (`IC50` against recombinant `P15428`) and scaffold-hopping optimization.