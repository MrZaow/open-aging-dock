# Primary Audit: Nanatinostat (`CHEMBL1801250`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/ROCK2 repurposing)*

---

## 1. Compound Identity, Structure & Commercial Status
- **Name / Synonyms:** Nanatinostat (`CHR-3996`, `VRx-3996`)
- **Identifiers:** `CHEMBL1801250` | PubChem `CID: 49857317` | CAS: `1256448-47-1`
- **Physicochemical Properties:** MW `394.4 g/mol`, `XLogP = 1`, Rotatable bonds `5`, `QED = 0.4452`
- **SMILES:** `O=C(NO)c1cnc(N2C[C@@H]3[C@H](C2)[C@H]3NCc2ccc3cc(F)ccc3n2)nc1`
- **Commercial / OTC Availability:** Unapproved investigational oncology small molecule. Available strictly as a research-grade chemical (CAS `1256448-47-1`); **not OTC** and **not FDA/EMA-approved**. Three of four registered clinical trials (`NCT05011058`, `NCT06302140`, `NCT05166577`) were **TERMINATED** due to Sponsor Decision; only `NCT03397706` (`COMPLETED`) finished.

---

## 2. Target & Docking Assessment (Novelty vs. Structural Plausibility)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **Docking Metrics:** Consensus `-9.993 kcal/mol` (`conf1: -9.985`, `conf2: -10.001`), `12` contacts (`3` polar) engaging `ALA119_A, ALA231_A, ASP232_A, ILE98_A, LEU221_A, LYS121_A, MET169_A, MET172_A, PHE384_A, TYR171_A`; `max_tanimoto = 0.2326` vs. known ROCK2 ligands.
- **PubMed Novelty:** **Novel (0 PubMed hits)** for `(nanatinostat OR CHR-3996 OR VRx-3996) AND (ROCK2 OR ROCK)` (out of 16 total PubMed records for nanatinostat, including `PMID: 21080647`, `PMID: 22553374`, `PMID: 37530631`, `PMID: 42364907`, `PMID: 42747587`).
- **Mechanistic Caveat:** Nanatinostat contains an N-hydroxypyrimidine-5-carboxamide (hydroxamic acid) Zn²⁺-chelating warhead optimized for class I HDAC active sites rather than kinase hinge recognition; no experimental ROCK2 biochemical/cellular binding data exist in ChEMBL.

---

## 3. ChEMBL Pharmacology & Off-Target Cytotoxicity (`CHEMBL1800056` / `PMID: 21080647`)
Nanatinostat is an ultrapotent **Class I-selective HDAC inhibitor** with broad nanomolar cytotoxicity across human tumor cell lines:
- **Primary On-Target Potency:**
  - `HDAC1` (`CHEMBL325`): `IC50 = 3.0 nM` (`pChEMBL = 8.52`)
  - `HDAC2` (`CHEMBL1937`): `IC50 = 4.0 nM` (`pChEMBL = 8.40`)
  - `HDAC3` (`CHEMBL1829`): `IC50 = 7.0 nM` (`pChEMBL = 8.15`)
  - `Histone deacetylase` (`CHEMBL2093865`): `IC50 = 8.0 nM`, `Ki = 4.8 nM` (`pChEMBL = 8.32`)
  - Selectivity over Class II: `HDAC5` (`CHEMBL2563`) `IC50 = 200.0 nM`; `HDAC6` (`CHEMBL1865`) `IC50 = 2100.0 nM` (`2.1 uM`).
- **Cellular Antiproliferative / Cytotoxicity (`GI50`):** Potent growth inhibition across hematologic and solid tumor lines, including `HuT78` (`CHEMBL613978`, `31.0 nM`), `MOLT-4` (`CHEMBL614177`, `31.0 nM`), `DU-145` (`CHEMBL613508`, `48.0 nM`), `U-937` (`CHEMBL612794`, `52.0 nM`), `HCT-116` (`CHEMBL394`, `72.0 nM`), `LoVo` (`CHEMBL614721`, `140.0 nM`), `PC-3` (`CHEMBL390`, `160.0 nM`), `A2780` (`CHEMBL614004`, `210.0 nM`), `HepG2` (`CHEMBL395`, `230.0 nM`), `A549` (`CHEMBL392`, `250.0 nM`), `MIA PaCa-2` (`CHEMBL614725`, `280.0 nM`), and `MG-63` (`CHEMBL614347`, `750.0 nM`).
- **CYP450 Profile:** Weak inhibition of `CYP3A4` (`CHEMBL340`, `IC50 = 10,000 nM` / `10 uM`), `CYP2D6` (`CHEMBL289`, `IC50 = 50,000 nM` / `50 uM`), and `CYP2C19` (`CHEMBL3622`, `IC50 = 50,000 nM` / `50 uM`).

---

## 4. Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Preclinical PK (`CHEMBL1800056`):** Moderate oral bioavailability in rat (`CHEMBL376`, `F = 27.0%`, `T1/2 = 5.2 hr`, `CL = 134.0 mL/min/kg`) and dog (`CHEMBL373`, `F = 40.0%`, `T1/2 = 0.9 hr`, `CL = 70.0 mL/min/kg`); low aqueous solubility (`1.0–3.0 ug/mL`).
- **Human PK (`PMID: 22553374`):** Human absolute oral `%F` and unbound plasma protein binding fraction (`fu`) are **not reported** in published Phase 1 data (the dedicated `[14C]` mass-balance / relative bioavailability study `NCT06302140` was terminated). Oral once-daily dosing (5–160 mg) showed dose-proportional AUC; at the monotherapy RP2D of **40 mg/day**, total plasma `Cmax = 259 ng/mL` (**~657 nM** total at MW `394.4 g/mol`).
- **Target Exposure Mismatch:** PBMC histone H3 acetylation (direct HDAC1–3 engagement) is already detectable at **10 mg/day** and maximal at **40 mg/day** (`PMID: 22553374`). Because HDAC1–3 `IC50` values are `3–7 nM`, any systemic dose achieving putative ROCK2 occupancy (unvalidated, docking-only) would heavily saturate Class I HDACs and trigger cytotoxic/epigenetic toxicity.

---

## 5. Clinical Safety & Rejection Rationale
- **Monotherapy Toxicities (`PMID: 22553374`, N=39):** Dose-limiting toxicities (DLTs) included **atrial fibrillation at the 40 mg RP2D**, **fatigue and plasma creatinine elevation (80 and 120 mg)**, and **thrombocytopenia (160 mg)**.
- **Combination Phase 1b/2 Toxicities (`PMID: 37530631` / `NCT03397706`, N=55, 20 mg QD 4 days/week + valganciclovir):** High rates of **Grade 3/4 myelosuppression**—neutropenia (`29%`), thrombocytopenia (`20%`), and anemia (`20%`)—plus nausea (`38%` all grades).
- **Conclusion:** Despite PubMed novelty for ROCK2 (`0` hits) and strong docking (`-9.993 kcal/mol`), nanatinostat is an unapproved, cytotoxic nanomolar Class I HDAC1–3 inhibitor (`IC50 = 3–7 nM`, `GI50 = 31–280 nM`) with human cardiac arrhythmia (atrial fibrillation DLT at RP2D), renal creatinine elevation, and severe cytopenia liabilities. It is **rejected for clinical safety** (`REJECTED_CLINICAL_SAFETY`) as a geroprotective or ROCK2 repurposing candidate.