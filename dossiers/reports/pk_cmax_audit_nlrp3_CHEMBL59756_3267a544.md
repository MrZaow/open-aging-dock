<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL59756 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `nlrp3_CHEMBL59756` (`CHEMBL59756` -> target `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL59756`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `14783942`; InChIKey: `WFLAEKBUUZZTRA-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `394.43` Da | ALogP `3.36` | TPSA `75.19` A^2 | HBD `1` | HBA `5` | RotB `3`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.6915` | PAINS: `None (0 alerts)` | BRENK: `beta-keto/anhydride`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.754` kcal/mol, Max Tanimoto `0.2267`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL760771` [B] | Target: Cyclooxygenase (`CHEMBL2095157`, Rattus norvegicus) | IC50 = 5000.0 nM (pChEMBL 5.30) | PMID:2113951 — In vitro inhibition of Prostaglandin G/H synthase pathway in rat basophilic leukemia (RBL-1) cells
- `CHEMBL619928` [B] | Target: Polyunsaturated fatty acid 5-lipoxygenase (`CHEMBL312`, Rattus norvegicus) | IC50 = 17000.0 nM (pChEMBL 4.77) | PMID:2113951 — In vitro inhibition of 5-lipoxygenase pathway in rat basophilic leukemia (RBL-1) cells
- **PubChem BioAssay Summary (CID `14783942`):** `3` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:2113951` (1990): 1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides and congeners, dual cyclooxygenase/5-lipoxygenase inhibitors with antiinflammatory activity.

### 4. PK / Safety Conclusion
CHEMBL59756 has 0 human trials, FDA records, or Cmax/fu/%F data. RDKit detects a BRENK beta-keto/anhydride reactive/instability alert, and ChEMBL documents rat RBL-1 cyclooxygenase (IC50 5000.0 nM) and 5-lipoxygenase (IC50 17000.0 nM) off-target inhibition (PMID:2113951), blocking safe chronic exposure.