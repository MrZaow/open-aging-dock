<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL114984 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `nlrp3_CHEMBL114984` (`CHEMBL114984` -> target `nlrp3`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL114984`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `44342504`; InChIKey: `MYIGLGUZQFHOHW-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `350.39` Da | ALogP `3.24` | TPSA `52.9` A^2 | HBD `1` | HBA `3` | RotB `1`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.8584` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.729` kcal/mol, Max Tanimoto `0.1458`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL844356` [F] | Target: Rattus norvegicus (`CHEMBL376`, Rattus norvegicus) | HDL-C change = 21.0 % | PMID:11212105 — Average percentage HDLC change in 6 cholesterol cholic acid-fed male rats (versus control) after treatment for 8 days at a dose of 100 mg/kg/day
- **PubChem BioAssay Summary (CID `44342504`):** `1` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:11212105` (2001): Design and synthesis of tricyclic derivatives as high density lipoprotein cholesterol enhancers.

### 4. PK / Safety Conclusion
CHEMBL114984 has 0 human clinical trials, FDA records, or Cmax/fu/%F data. ChEMBL contains only a high-dose rat phenotypic endpoint (+21.0% HDL-C at 100 mg/kg for 8 days, PMID:11212105) without molecular target or PK parameters. RDKit shows 0 Ro5 violations and 0 PAINS/BRENK alerts.