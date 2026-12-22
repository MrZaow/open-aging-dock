# Tier 1 Primary Audit: CC-401 (`BROAD_00944`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Verdict
* **Overall Verdict**: `REJECTED_CLINICAL_SAFETY`
* **Regimen Fit Classification**: **`REJECTED_CLINICAL_SAFETY`** *(evaluated against `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`; neither chronic nor pulsed systemic dosing is supportable)*
* **Key Rationale**: Although CC-401 (`CHEMBL1614713`, PubChem `CID 10430360`) is computationally novel against 15-PGDH (`CHEMBL1293255`, UniProt `P15428`) with strong docking (`-10.215 kcal/mol`) and MD stability (`0.905 Å`, `-42.25 kcal/mol`), it is a **discontinued Phase 1 leukemia kinase inhibitor** whose sole clinical trial (`NCT00126893`) was **`TERMINATED`**, lacks published human PK/safety (`%F`, `Cmax`, hERG, DILI), and exhibits potent low-nanomolar multi-kinase off-target activity (`DYRK1A` `Kd = 3.312 nM`, `CLK1` `Kd = 5.966 nM`, `JAK` `Ki = 20.0 nM`, `JNK1` `Ki = 25.0 nM`).

---

## 2. Compound Identity, CAS & Commercial Availability
* **Primary Name / IDs**: CC-401 | `BROAD_00944` | `CHEMBL1614713` | PubChem `CID 10430360`
* **CAS Numbers**: `395104-30-0` (free base) and `862832-38-0` (salt form)
* **Physicochemical Properties**: MW `388.5 g/mol`, `XLogP = 3.8`, `RotatableBondCount = 6`, `QED = 0.5237`
* **SMILES**: `c1cc(OCCN2CCCCC2)cc(-c2n[nH]c3ccc(-c4nnc[nH]4)cc23)c1`
* **Commercial / OTC Status**: **Not FDA-approved and not available OTC or as a prescription medicine.** Developed by Celgene and discontinued after Phase 1 (`NCT00126893`); currently supplied strictly as a **research-use-only** tool compound (e.g., Cayman Chemical, Sigma-Aldrich, MedChemExpress).

---

## 3. Target Novelty & In Silico Binding Profile (`15-PGDH`)
* **PubMed Novelty (`15-PGDH` / `HPGD`)**: **Novel** (`0` PubMed hits linking CC-401 to `15-PGDH` / `HPGD` / `P15428`).
* **Docking & Contact Geometry**:
  * Consensus score: **`-10.215 kcal/mol`** (`conf1`: `-10.647 kcal/mol`, `conf2`: `-9.782 kcal/mol`).
  * Chemical novelty vs. known 15-PGDH ligands: `max_tanimoto = 0.2289`.
  * Contacts: `15` total (`2` polar) across `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `MET143_A`, `MET213_A`, `PHE185_A`, and cofactor `NAD302_A`.
* **Molecular Dynamics**: `STABLE_BINDER` with mean ligand RMSD `0.905 Å` and interaction energy `-42.25 kcal/mol`.

---

## 4. ChEMBL Pharmacology & Off-Target Polypharmacology (`CHEMBL1614713`)
CC-401 is an ATP-competitive pan-JNK1/2/3 inhibitor (`PMID:17202416`, `PMID:32038782`) with potent nanomolar polypharmacology across unrelated signaling and endocrine-regulating kinases in ChEMBL:
* **DYRK1A (`CHEMBL2292`)**: `Kd = 3.312 nM`, `IC50 = 50.4 nM` *(drives pleiotropic pancreatic β-cell replication via DYRK1A/B inhibition; `PMID:29514186`)*
* **CLK1 (`CHEMBL4224`)**: `Kd = 5.966 nM` *(mRNA splicing kinase)*
* **Janus Kinase / JAK (`CHEMBL2363062`)**: `Ki = 20.0 nM` *(immunosuppression / hematologic cytopenia risk)*
* **MAPK8 / JNK1 (`CHEMBL2276`)**: `Ki = 25.0 nM` *(primary annotated target)*
* **PRKD2 (`CHEMBL4900`)**: `Kd = 56.0 nM`
* **MAPK9 / JNK2 (`CHEMBL4179`)**: `IC50 = 1000.0 nM` in ChEMBL; literature `Ki = 25–50 nM` across JNK1/2/3 (`CHEMBL2637` for JNK3)
* **Additional Kinase Hits**: `BMP2K` (`CHEMBL4522`, `Kd = 1467.0 nM`), `AAK1` (`CHEMBL3830`, `Kd = 2608.0 nM`)

At any systemic exposure sufficient to engage 15-PGDH, CC-401 will maximally inhibit `DYRK1A`, `CLK1`, `JAK`, `JNK1–3`, and `PRKD2`, creating severe pathway-level confounding and toxicity.

---

## 5. Human Pharmacokinetics, Oral Bioavailability & Exposure Gap
* **Human Clinical PK (`%F`, `Cmax`, `fu`, `t1/2`)**: **Undisclosed / unavailable.** ClinicalTrials.gov `NCT00126893` (*Optimal Biologic Dose of CC-401 in High-Risk Myeloid Leukemia*, Phase 1, `n = 36`, non-randomized single-group) was **`TERMINATED`** without published human PK, oral `%F`, optimal biologic dose, or unbound plasma `Cmax` data. ChEMBL records `oral: false` in its curated drug metadata.
* **Preclinical PK (Mouse/Rat)**: Oral bioavailability in mice is reported at `~40%`, with `30 mg/kg` PO achieving total `Cmax ~2.1 ug/mL` (`~5.4 uM`) at `0.25–1 h`, plasma `t1/2 ~2.0–2.5 h`, and kidney-to-plasma ratio `~1.8` (studied in renal fibrosis/ischemia models; `PMID:19188913`, `PMID:20368303`). Without human unbound `Cmax` or human MTD, target engagement at human-tolerated doses cannot be verified.

---

## 6. Clinical Safety & Regimen Assessment
* **Clinical Trial Failure**: Only registered human study (`NCT00126893`, Phase 1 AML) is **`TERMINATED`** (`whyStopped` not publicly specified). ChEMBL `max_phase: 2.0` reflects historical pipeline annotation, with `0` Phase 2 trials on ClinicalTrials.gov. Celgene discontinued CC-401 (and successor pan-JNK inhibitor CC-930 was subsequently terminated for safety/toxicity margins).
* **Toxicity & Missing Safety Data**:
  * **Endocrine / Mitogenic Liability**: Confirmed `DYRK1A/B` inhibition at `3.312 nM` (`Kd`) promoting β-cell proliferation (`PMID:29514186`).
  * **Immunosuppressive / Oncology Sensitization Liability**: Pan-JNK (`25 nM`) and JAK (`20 nM`) inhibition (`PMID:26023085`, `CHEMBL2363062`).
  * **Uncharacterized Human Organ/Cardiac Safety**: No published human `hERG`, `DILI`, or chronic toxicology datasets exist due to early clinical termination.
* **Regimen Fit Decision**: **`REJECTED_CLINICAL_SAFETY`** — Unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging repurposing because it is an unapproved, discontinued Phase 1 oncology compound with `3.3–56 nM` multi-kinase off-target liabilities (`DYRK1A`, `CLK1`, `JAK`, `JNK1`, `PRKD2`) and no human safety/PK package.