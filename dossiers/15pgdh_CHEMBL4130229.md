# Tier 1 Primary Audit: Vodobatinib (`CHEMBL4130229`) for 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing)*

---

## 1. Computational Hit & Structural Novelty
* **Candidate:** Vodobatinib (K0706; PubChem CID `89884852`; CAS `1388803-90-4`; MW `453.9` g/mol; XLogP `6`; 4 rotatable bonds; QED `0.3319`).
* **Predicted 15-PGDH (`CHEMBL1293255`) Binding:** Consensus docking score `-10.452 kcal/mol` (Conf1 `-10.688 kcal/mol`, Conf2 `-10.216 kcal/mol`) with `14` contacts (`1` polar) across `ASN95_A, GLN148_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, SER138_A`.
* **MD Stability:** `STABLE_BINDER` with mean RMSD `1.033 Å` and interaction energy `-43.14 kcal/mol`.
* **PubMed & Structural Novelty:** `0` PubMed hits linking vodobatinib to 15-PGDH (`HPGD`); `max_tanimoto = 0.2439` against known 15-PGDH inhibitors. All 15-PGDH activity remains purely computational with no experimental `IC50` or `Ki` reported.

---

## 2. ChEMBL Pharmacology & Off-Target Liability
Vodobatinib is a third-generation, ATP-competitive **BCR-ABL1 / c-Abl tyrosine kinase inhibitor** (`CHEMBL4130229`). ChEMBL lists 5 nanomolar potency records:
* **Bcr/Abl fusion protein (`CHEMBL2096618`):** `IC50 = 0.9 nM` (`pChEMBL = 9.05`).
* **BCR/ABL1 (`CHEMBL4523652`):** `IC50 = 165.0 nM` (`pChEMBL = 6.78`) and `1967.0 nM` (`pChEMBL = 5.71`).
* **Unchecked assays (`CHEMBL612545`):** `IC50 = 154.0 nM` (`pChEMBL = 6.81`) and `167.0 nM` (`pChEMBL = 6.78`).

Sub-nanomolar inhibition of physiological c-Abl/BCR-ABL1 (`0.9 nM`) represents a severe mechanistic on-target/off-target liability for non-oncology repurposing. Any systemic dose achieving unbound concentrations relevant for unvalidated 15-PGDH engagement would first saturate c-Abl signaling.

---

## 3. Pharmacokinetics, Oral Bioavailability & Exposure Margin
* **Formulation & Solubility:** Designed as an oral agent (evaluated across `6–384 mg/day`), vodobatinib has high lipophilicity (`XLogP = 6`) and poor intrinsic aqueous solubility in plain buffers, prompting nanoparticle formulation research (`PMID:41802502`).
* **Bioavailability (`%F`) & Human Unbound `Cmax`:** Preclinical ADME/tissue distribution (`PMID:42320588`) and rat dried blood spot PK (`PMID:40874409`) show moderate-to-good oral absorption in animals with blood-brain barrier penetration subject to P-gp efflux, but peer-reviewed human absolute `%F` and exact human unbound plasma `Cmax` values are not publicly reported due to terminated/closed clinical programs.
* **Plasma Protein Binding:** Extremely high in humans at **~99.86%** (unbound fraction $f_u \approx 0.14\%$; `99.96%` in rodents). Given $f_u \approx 0.0014$ and `IC50 = 0.9 nM` on Bcr/Abl (`CHEMBL2096618`), the therapeutic window above c-Abl toxicity for an unconfirmed 15-PGDH effect is effectively nonexistent.

---

## 4. Clinical Safety, Trial Status & Commercial Availability
* **Regulatory & Commercial Status:** CAS `1388803-90-4` is verified; vodobatinib is an **unapproved investigational drug** (not FDA/EMA-approved, **not available OTC**; chemical research vendors only).
* **Trial Terminations:**
  * **`NCT02629692`** (Phase 1/2 in resistant/intolerant Ph+ CML): **TERMINATED**.
  * **`NCT07517315`** (Expanded Access in Ph+ CML): `TEMPORARILY_NOT_AVAILABLE`.
  * **`NCT03655236` (PROSEEK)** (Phase 2 randomized double-blind placebo-controlled trial in early Parkinson's disease at `192 mg` and `384 mg` daily; `PMID:41634026`): **closed early** after interim analysis (442 patients at 40 weeks) showed failure to meet the primary MDS-UPDRS Part III endpoint and worsening motor scores relative to baseline. Also tested in dementia with Lewy bodies (`PMID:40939527`).
* **Toxicities & Tolerability:**
  * **Hematologic (CML):** Mechanism-based Grade 3/4 myelosuppression / cytopenias (thrombocytopenia, neutropenia, anemia).
  * **Chronic Non-Oncology Dosing (PROSEEK, `PMID:41634026`):** Overall AE rates were `87%` (high dose) and `77%` (low dose) vs `74%` (placebo); GI AEs occurred in `34.0%` vs `24.0%` placebo (diarrhea `11.0%` vs `4.2%`, nausea `10.5%` vs `6.0%`), driving **dose-dependent AE discontinuations of `31.8%` (high dose) and `15.2%` (low dose) vs `7.8%` (placebo)**.
  * **Cardiac / hERG:** Preclinical hERG inhibition is low (`~2.1%` at `1 µM`, `~9.7%` at `10 µM`) with no QTc prolongation in dog telemetry, so hERG is not the primary disqualifier—myelosuppression, GI intolerance, high discontinuation rate, and potent `0.9 nM` c-Abl inhibition are.

---

## 5. Conclusion
Despite novel computational docking (`-10.452 kcal/mol`, MD `1.033 Å`, `max_tanimoto = 0.2439`) to `15-PGDH`, vodobatinib is **rejected for clinical safety (`REJECTED_CLINICAL_SAFETY`)** as an unapproved, non-OTC third-generation BCR-ABL1 TKI (`IC50 = 0.9 nM`) carrying Grade 3/4 cytopenia risk, `31.8%` AE-driven discontinuation in Phase 2 non-oncology dosing (`PMID:41634026`), and terminated clinical trials (`NCT02629692`, `NCT03655236`).