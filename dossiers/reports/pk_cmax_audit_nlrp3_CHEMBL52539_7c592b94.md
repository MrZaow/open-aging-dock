<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL52539 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `nlrp3_CHEMBL52539` (`CHEMBL52539` -> target `nlrp3`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL52539`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `44295518`; InChIKey: `YMYGEOPFJNSLOI-IJUSTZIGSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `436.57` Da | ALogP `4.6` | TPSA `41.57` A^2 | HBD `1` | HBA `3` | RotB `5`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.745` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.7` kcal/mol, Max Tanimoto `0.2209`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL752562` [B] | Target: Sodium channel alpha subunits; brain (Types I, II, III) (`CHEMBL2095171`, Rattus norvegicus) | IC50 = 5300.0 nM (pChEMBL 5.28) | PMID:10406642 — Binding of [3H]batrachotoxin (BTX) to rat brain sodium channel
- `CHEMBL749951` [B] | Target: Sodium channel alpha subunits; brain (Types I, II, III) (`CHEMBL2095171`, Rattus norvegicus) | IC50 > 300000.0 nM | PMID:10406642 — Binding of [3H]saxitoxin (STX) to rat brain sodium channel
- `CHEMBL883902` [F] | Target: Mus musculus (`CHEMBL375`, Mus musculus) | ED50 = 41.6 mg.kg-1 | PMID:10406642 — Anticonvulsant activity in mice by intraperitoneal administration measured at 30 mins before maximum electroshock seizure induction
- `CHEMBL722989` [F] | Target: Mus musculus (`CHEMBL375`, Mus musculus) | ED50 ND | PMID:10406642 — Anticonvulsant activity in mice by peroral administration measured at 60 mins before maximum electroshock seizure induction; ND-Not determined
- `CHEMBL721539` [F] | Target: Mus musculus (`CHEMBL375`, Mus musculus) | ED50 = 152.0 mg.kg-1 | PMID:10406642 — Psychomotor side-effect in mice by rotarod test by intraperitoneal administration at 60 mins
- `CHEMBL847987` [A] | Target: ADMET (`CHEMBL612558`, None) | TI = 4.0 | PMID:10406642 — Therapeutic index TI (ED50 rotorod/MES) of the compound
- **PubChem BioAssay Summary (CID `44295518`):** `10` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:10406642` (1999): Synthesis and preliminary biological evaluation of new alpha-amino amide anticonvulsants incorporating a dextromethorphan moiety.

### 4. PK / Safety Conclusion
CHEMBL52539 has 0 human trials, FDA records, or Cmax/fu/%F data. ChEMBL documents weak rat brain Na+ channel binding (IC50 5300.0 nM) and mouse ip anticonvulsant activity (ED50 41.6 mg/kg ip; rotarod ED50 152.0 mg/kg ip, TI 4.0; oral ED50 ND, PMID:10406642), with 0 PAINS/BRENK alerts.