# Primary Audit: SPIROXATRINE (`CHEMBL300555`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** `REJECTED_CLINICAL_SAFETY`
- **Candidate:** **Spiroxatrine** (R5188; `CHEMBL300555`; PubChem CID `5268`; CAS `1054-88-2`), a spiperone-related triazaspirodecanone neuroleptic and GPCR tool compound.
- **Target:** Human **Rho-associated protein kinase 2 (ROCK2)** (`CHEMBL2973`, UniProt `O75116`).
- **Core Rationale:** Although spiroxatrine scores `-10.279 kcal/mol` in silico against ROCK2 (`QED = 0.8866`, `max_tanimoto = 0.2754`), it has **zero biochemical validation against ROCK2** and exhibits **sub-nanomolar to low-nanomolar polypharmacology** at dopamine D2 (`Ki = 0.22–6.71 nM`), serotonin 5-HT1A (`Ki = 1.9–2.51 nM`), and alpha-2C adrenergic (`Ki = 8.55 nM`) receptors, alongside alpha-1 blockade (`Ki = 138.7–446.0 nM`) and hERG (`CHEMBL240`, `7.94 µM`) liability. Furthermore, human oral bioavailability (`%F`) and unbound plasma `Cmax` are unpublished, and no approved drug product or modern clinical trial exists (`clinical_trials_count = 0`). Severe CNS extrapyramidal/cataleptic, orthostatic hypotensive, and cardiac liabilities preclude both chronic daily and intermittent pulse geroprotective dosing.

---

## 2. Docking & Structural Profile
| Metric | Value |
| :--- | :--- |
| Consensus Docking Score | `-10.279 kcal/mol` (`conf1: -10.361`, `conf2: -10.196`) |
| Max Tanimoto to Known Actives | `0.2754` |
| Contacts / Polar Contacts | `13` total / `2` polar |
| Contacting Residues (ROCK2) | `ALA102_A`, `ALA119_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLY101_A`, `GLY99_A`, `LEU123_A`, `LEU221_A`, `LYS121_A` |
| Physicochemical (ChEMBL/PubChem) | MW `379.46` (`C22H25N3O3`), ALogP `2.25` (XLogP `3.1`), PSA `54.04 Å²`, HBD `1`, HBA `5`, RotBonds `3`, QED `0.8866` |

---

## 3. PubMed Novelty vs. ROCK2 & Aging
- **Literature Search:** PubMed returns `128` total records for `spiroxatrine` (mostly 5-HT1A and alpha-2 adrenergic pharmacology/radioligand studies, e.g., `PMID:32002826`, `PMID:27318322`).
- **ROCK2 / Aging Overlap:** Querying `spiroxatrine AND (ROCK2 OR rho kinase OR aging OR senescence)` yields only **1** irrelevant hit (`PMID:1352548`, Lecci et al., 1992, examining 5-HT1A modulation of micturition reflexes in anesthetized rats).
- **Assessment:** Novelty against ROCK2/aging is formally high, but chemically unsubstantiated: spiroxatrine lacks a canonical kinase hinge-binding pharmacophore and has no reported ROCK1/ROCK2 inhibitory assay data in ChEMBL (`CHEMBL2973` absent from its `120+` activity records).

---

## 4. ChEMBL Pharmacology & Off-Target Liability Window
Spiroxatrine is a potent monoaminergic GPCR antagonist whose primary affinities lie **orders of magnitude below** any plausible off-target kinase concentration:

| Target (`ChEMBL ID`) | Assay Type | Potency / Affinity | Clinical Liability |
| :--- | :--- | :--- | :--- |
| D(2) dopamine receptor (`CHEMBL339`) | `Ki` | `0.22 nM` (`pChEMBL 9.66`), `1.45 nM` | Neuroleptic catalepsy / EPS, tardive dyskinesia, hyperprolactinemia |
| Human D(2) (`CHEMBL217`) / D(3) (`CHEMBL234`) / D(4) (`CHEMBL219`) | `Ki` | `6.711 nM` (`100.2%` inhib) / `7.739 nM` / `19.36 nM` | Severe CNS dopamine blockade |
| 5-HT1A (`CHEMBL273` / `CHEMBL214`) | `Ki` / `Kd` | `1.9 nM` (`pChEMBL 8.72`) / `2.512 nM` (`56.64 nM` human `Ki`) | Serotonergic/behavioral modulation |
| Alpha-2C (`CHEMBL1916`) / Alpha-2B (`CHEMBL1942`) adrenergic | `Ki` | `8.553 nM` (`103.5%` inhib) / `10.67 nM` | Sympathetic / vascular dysregulation |
| 5-HT7 (`CHEMBL3155`) | `Ki` | `66.12 nM` (`98.5%` inhib) | CNS / circadian / thermoregulatory effects |
| Alpha-1D (`CHEMBL223`) / 1B (`CHEMBL232`) / 1A (`CHEMBL229`) | `Ki` | `138.7 nM` / `319.4 nM` / `446.0 nM` | Orthostatic hypotension, syncope & falls in elderly |
| 5-HT2 (`CHEMBL2093870`) / 5-HT2A (`CHEMBL224`) / 5-HT2B (`CHEMBL1833`) | `Ki` / `%Inhib` | `113.0 nM` / `702.1 nM` / `89.8%` inhib | Off-target serotonergic toxicity |
| KCNH2 / hERG (`CHEMBL240`) | qHTS Potency | `7943.3 nM` (`7.94 µM`) | QT prolongation / arrhythmia risk at µM exposure |
| Prelamin-A/C (`CHEMBL1293235`) / BLM (`CHEMBL1293237`) | qHTS Potency | `35.48 µM` / `28.18 µM` | Non-specific weak qHTS hits |

---

## 5. Human PK, Bioavailability & Commercial/Regulatory Status
- **Clinical Development:** Tagged `max_phase: 2.0` in ChEMBL (`oral: false`, `parenteral: false`, `topical: false`, `drug_indications: []`, `mechanisms: []`), with `0` registered trials on ClinicalTrials.gov. Spiroxatrine (R5188) was never approved and was relegated to preclinical receptor/radioligand research.
- **Human PK (`%F` / `Cmax`):** **No published human oral bioavailability (`%F`) or unbound plasma `Cmax` data** exist. Consequently, an unbound `Cmax / Ki(ROCK2)` therapeutic window cannot be established—and any systemic exposure sufficient to engage a putative µM/high-nM ROCK2 site would saturate D2 (`0.22–6.7 nM`), 5-HT1A (`1.9 nM`), alpha-2C (`8.55 nM`), and alpha-1 (`139–446 nM`) receptors and encroach on hERG (`7.94 µM`).
- **CAS & Commercial Availability:** Verified CAS `1054-88-2` (PubChem CID `5268`). Available strictly as a **research chemical** (e.g., Cayman Chemical, MedKoo, Sigma-Aldrich), **not** as an OTC supplement or approved prescription medicine.

---

## 6. Final Audit Conclusion
**Reject (`REJECTED_CLINICAL_SAFETY`)**. Spiroxatrine combines unverified ROCK2 activity and absent human PK with overwhelming sub-nanomolar D2/5-HT1A/alpha-2C neuroleptic polypharmacology, alpha-1 hypotensive risk, and µM hERG liability—rendering it unsafe for either chronic daily or intermittent pulse aging trials.