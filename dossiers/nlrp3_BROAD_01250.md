# OpenAgingLab Tier 1 Primary Audit: Crenolanib (`BROAD_01250`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/inflammaging repurposing)*

## 2. Compound Identity & Commercial / Regulatory Status
- **Name / Codes:** Crenolanib (`CP-868,596`, `BROAD_01250`; free base `CHEMBL2105728`, Max Phase 3; besylate salt `CHEMBL2146086`)
- **Identifiers:** CAS `670220-88-9` | PubChem CID `10366136` | MW `443.5` g/mol | XLogP `3.7` (ChEMBL LogD7.4 `1.99`, aqueous solubility `5100.0 nM`) | QED `0.5038`
- **Regulatory & Commercial Availability:** **Not FDA-approved** and **not available OTC** or via standard commercial prescription. Crenolanib remains an investigational oncology tyrosine kinase inhibitor (TKI) restricted to clinical trials (e.g., `NCT02847429` Phase 3 GIST [status: UNKNOWN], `NCT02270788`, `NCT00949624`) and single-patient compassionate use (`NCT03620318`), plus research reagent suppliers.

## 3. Target Novelty & In Silico Binding Assessment (NLRP3)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`).
- **Computational Profile:** Consensus docking `-9.919 kcal/mol` (`conf1`: `-9.843 kcal/mol`; `conf2`: `-9.996 kcal/mol`), `11` contacts (`3` polar) with `ALA227_A, ALA228_A, ARG578_A, GLU629_A, ILE411_A, LEU628_A, MET408_A, PHE575_A, THR439_A, TYR443_A`. MD simulation classified it as `STABLE_BINDER` (mean RMSD `1.787 Å`, interaction energy `-37.39 kcal/mol`). Max Tanimoto similarity to known NLRP3 ligands is `0.16`, indicating a novel scaffold relative to canonical NLRP3 inhibitors.
- **PubMed Novelty:** **No experimental validation against NLRP3.** Pre-fetched PubMed novelty search returned `0` hits; an expanded PubMed query for `crenolanib` and `(NLRP3 OR inflammasome)` yielded only `PMID:41126112` (2025), a pleural mesothelioma study where IL-18/inflammasome readout was tested for cephalomannine while crenolanib (`15 mg/kg`) showed no survival benefit. ChEMBL records `0` bioactivities for crenolanib on `CHEMBL1741208`.

## 4. ChEMBL Pharmacology & Off-Target Kinome Burden
Crenolanib is an ultra-potent Type I pan-FLT3 and PDGFRα/β inhibitor with substantial off-target kinase polypharmacology that precludes selective NLRP3 modulation:
- **Primary Oncology Targets:**
  - `FLT3` (`CHEMBL1974`): `IC50 = 0.06 nM` (also `3.0–4.0 nM`), `Kd = 0.15 nM`
  - `PDGFRα` (`CHEMBL2007`): `IC50 = 10.0 nM`
  - `PDGFRβ` (`CHEMBL1913`): `Kd = 106.0 nM`
- **Potent Off-Targets (`Kd < 1 µM` in ChEMBL):** `SIK3` (`CHEMBL6149`, `Kd = 2.0 nM`), `UMP-CMP kinase` (`CHEMBL5681`, `Kd = 3.0 nM`), `OLA1` (`CHEMBL4105704`, `Kd = 7.0 nM`), `SUCLA2`/`SUCLG2` (`CHEMBL4105973`, `Kd = 7.0 nM`), `NTRK1`/TrkA (`CHEMBL2815`, `Kd = 8.0 nM`), `ETFB` (`CHEMBL4105744`, `Kd = 12.0 nM`), `STK26` (`CHEMBL5941`, `Kd = 13.0 nM`), `SIK2` (`CHEMBL5699`, `Kd = 16.0 nM`), `MARK4` (`CHEMBL5754`, `Kd = 25.0 nM`), `MAP2K5` (`CHEMBL4948`, `Kd = 41.0 nM`), `TNIK` (`CHEMBL4527`, `Kd = 107.0 nM`), `CDK2` (`CHEMBL301`, `Kd = 128.0 nM`), `CAMKK2` (`CHEMBL5284`, `Kd = 135.0 nM`), `IRAK4` (`CHEMBL3778`, `Kd = 778.0 nM`), and `RET` (`CHEMBL2041`, `Kd = 810.0 nM`).
- **Cytotoxicity:** Potent antiproliferative potency in `MV4-11` (`CHEMBL613835`, `IC50 = 1.5 nM`) and `MOLM-13` (`CHEMBL3706572`, `IC50 = 4.9 nM`) cells.

## 5. Human PK, Oral Bioavailability & Exposure vs. Predicted Affinity
- **Oral Absorption & %F:** Orally bioavailable in humans (`PMID:19738123`, `PMID:35212779`), though absolute human `%F` is not established in published Phase I summaries. Exhibits greater-than-dose-proportional PK, high interpatient variability with food/film-coating, and significantly altered exposure with gastric acid reducers (`PMID:35212779`).
- **Clinical Doses, t1/2 & Cmax:** Adult solid-tumor MTD is `200 mg` QD (fasted) or `100 mg` BID with food (`PMID:19738123`); pediatric HGG/DIPG MTD is `170 mg/m²` QD (`PMID:34993482`); AML protocols use `100 mg` TID or `67 mg/m²` TID (`PMID:35344039`). Terminal `t1/2` is `12.3–18.5 hours`, with minimal/low plasma protein binding. At clinical doses, mean plasma `Cmax` reaches `~100–225 ng/mL` (`~225–507 nM` total, up to `~0.5–1.0 µM` on intensive regimens), exceeding the `16 ng/mL` (`~36 nM`) minimal efficacious concentration (`PMID:19738123`).
- **Exposure–Affinity Mismatch:** Even if the `-9.919 kcal/mol` docking score translated to low-to-mid nanomolar NLRP3 affinity (`~50–100 nM`, unverified), achieving that unbound concentration in humans (`>50–100 nM`) completely saturates `FLT3` (`IC50 = 0.06–4.0 nM`), `PDGFRα` (`IC50 = 10 nM`), `NTRK1` (`Kd = 8 nM`), and `SIK2/3` (`Kd = 2–16 nM`), leaving zero selectivity window for NLRP3 over cytotoxic kinase inhibition.

## 6. Clinical Safety Profile
- **Dose-Limiting & Oncology Toxicities:** First-in-human Phase I (`PMID:19738123`) reported DLTs of **elevated ALT and gamma-glutamyltransferase (GGT)**, **hematuria**, **insomnia**, and **nausea/vomiting**, with frequent GI AEs (nausea, vomiting, diarrhea). Subsequent AML and glioma trials report **myelosuppression (neutropenia, febrile neutropenia, anemia, thrombocytopenia)**, **transaminase/bilirubin elevations**, fatigue, and PDGFR-related **peripheral edema** (`PMID:34424108`, `PMID:36698434`, `PMID:38828446`, `PMID:40733131`).
- **Metabolic & Structural Alerts:** Recent HLM metabolic stability profiling (`PMID:41246990`, 2025) specifically highlights structural alarms associated with crenolanib metabolism. No hERG (`CHEMBL240`) IC50 is curated in ChEMBL.
- **Conclusion:** Despite clean in silico docking/MD metrics (`-9.919 kcal/mol`, `1.787 Å` RMSD) and novelty (`Tanimoto 0.16`), crenolanib is an unapproved, myelosuppressive, hepatotoxic picomolar FLT3/PDGFR TKI with broad kinase off-targets and zero experimental NLRP3 evidence. It is **rejected for clinical safety** (`REJECTED_CLINICAL_SAFETY`) as a geroprotective or anti-inflammaging candidate.