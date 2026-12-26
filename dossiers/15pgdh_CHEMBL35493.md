## Executive Summary & Verdict

- **Candidate:** Adozelesin (`CHEMBL35493`, U-73,975, PubChem CID `6917987`, CAS `110314-48-2`)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH, `CHEMBL1293255`)
- **Audit Verdict:** **`REJECTED_CLINICAL_SAFETY`**
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)*

Although Adozelesin shows favorable *in silico* binding against 15-PGDH (`-10.464 kcal/mol` consensus docking; `STABLE_BINDER` in MD with `1.708 Å` mean RMSD and `-44.51 kcal/mol` interaction energy) and structural novelty (`max_tanimoto = 0.1622`), it is an **ultra-potent, irreversible DNA minor-groove alkylating cytotoxin** (CC-1065 cyclopropylpyrroloindole [CPI] analogue) whose clinical development was discontinued in Phase 2 due to dose-limiting myelosuppression and a narrow therapeutic index.

---

## 1. PubMed Novelty & ChEMBL Pharmacology

- **15-PGDH Novelty:** PubMed queries (`pubmed_novelty = []`) confirm **zero published experimental or clinical evidence** linking Adozelesin to 15-PGDH (`CHEMBL1293255` / *HPGD*). Any literature co-occurrence is restricted to broad patent enumerations listing anticancer payloads alongside tumor-microenvironment biomarkers.
- **ChEMBL Bioactivity & Structural Profile:** Pre-fetched ChEMBL data show `0` nM bioactivity records for `CHEMBL35493` in the curated target dataset, `max_phase = 2.0`, `first_approval = None`, `oral = False`, and `parenteral = False` (historically IV-only). Physicochemical properties indicate poor oral drug-likeness: MW `502.53 Da`, ALogP `5.30` (PubChem XLogP `4.4`), PSA `111.20 Å²`, HBD `3`, HBA `4`, rotatable bonds `3`, `2` Lipinski Ro5 violations, and `QED = 0.311`, plus an MLSMR structural alert (`alert_id: 1029`, Ketone) alongside its reactive spiro-cyclopropylcyclohexadienone alkylating warhead.
- **Known Mechanism & Off-Target Liability:** Adozelesin is a synthetic CPI analogue of the antitumor antibiotic CC-1065 (`PMID:8033298`, `PMID:1516047`) that binds A/T-rich sequences in the **DNA minor groove** and covalently alkylates N3 of adenine, halting DNA replication with picomolar-to-nanomolar cytotoxic potency (`PMID:9300573`, `PMID:8186423`). A recent *in silico* screen also proposed PSMB8 binding in AML (`PMID:38954355`), but its primary biological activity is non-selective genotoxic DNA alkylation.

---

## 2. Computational Binding Profile vs. Drug-Likeness

- **Docking & MD Summary:** Consensus score `-10.464 kcal/mol` (`conf1: -10.857`, `conf2: -10.072 kcal/mol`) with `14` contacts (`2` polar) involving `ALA140_A, GLN148_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A`, and stable MD retention (`1.708 Å` RMSD, `-44.51 kcal/mol`).
- **Translational Disconnect:** The electrophilic CPI cyclopropane moiety poses an unacceptable covalent off-target and nucleic-acid alkylation hazard that outweighs non-covalent active-site docking scores.

---

## 3. Human Oral Bioavailability (%F), PK & Exposure vs. Predicted Affinity

- **Route & Oral Bioavailability (`%F`):** Adozelesin was **never developed for oral administration** in humans (`oral: False` in ChEMBL); all clinical studies used **intravenous (IV) infusion** (short 10-minute or 24-hour continuous infusion) (`PMID:8186423`, `PMID:8824350`, `PMID:9300573`). Human oral `%F` is uncharacterized and non-viable given its reactive alkylating warhead, MW > 500, and high lipophilicity (ALogP `5.30`).
- **Clinical Dosing & Plasma $C_{\max}$:**
  - *Intermittent IV schedule (q3–6w, 10-min infusion):* MTD `180–188 µg/m²`, recommended Phase 2 dose `150 µg/m²` (~`0.25–0.3 mg` total adult dose) (`PMID:8186423`, `PMID:9300573`).
  - *Daily × 5 IV schedule (q3w):* MTD `30 µg/m²/day`, recommended Phase 2 dose `25 µg/m²/day` (`PMID:8824350`).
  - At these microgram-scale IV doses, systemic circulating concentrations remain at trace sub-nanomolar (`< 1 nM`) levels—and even those trace exposures induce severe hematologic toxicity, precluding safe attainment of sustained unbound target-engaging plasma concentrations for chronic 15-PGDH inhibition.

---

## 4. Clinical Safety, Regulatory & Commercial Availability

- **Dose-Limiting & Severe Toxicities:**
  - **Myelosuppression (DLT):** Severe thrombocytopenia and leukopenia/neutropenia (cumulative on multi-day schedules) (`PMID:8186423`, `PMID:8824350`, `PMID:9300573`).
  - **Non-hematologic toxicities:** Fatigue (~36%), infusion-site reactions (~24%), nausea/vomiting (~20%), and hypersensitivity (~16%).
  - **Genotoxicity / Carcinogenicity Risk:** Direct covalent DNA minor-groove alkylation confers inherent clastogenic, mutagenic, and secondary malignancy risk, wholly incompatible with geroscience/tissue-regeneration repurposing.
- **CAS & Commercial/OTC Availability:** CAS `110314-48-2` is verified (`PubChem CID: 6917987`). Adozelesin was **discontinued after Phase 2** oncology trials (e.g., metastatic breast cancer) due to marginal efficacy and myelosuppression; it has no regulatory approval (`first_approval: None`, `clinical_trials_count: 0` on ClinicalTrials.gov) and is **not available OTC or as an approved prescription medicine** (available only as a restricted cytotoxic research chemical).