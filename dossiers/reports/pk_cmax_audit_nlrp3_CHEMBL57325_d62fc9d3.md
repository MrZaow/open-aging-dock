<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL57325 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `nlrp3_CHEMBL57325` (`CHEMBL57325` -> target `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL57325`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `5331103`; InChIKey: `XAOYZCFECWOXGY-BOPFTXTBSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `355.4` Da | ALogP `3.46` | TPSA `73.99` A^2 | HBD `3` | HBA `2` | RotB `2`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.616` | PAINS: `None (0 alerts)` | BRENK: `Michael_acceptor_1`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.744` kcal/mol, Max Tanimoto `0.169`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL660704` [B] | Target: Cyclin-dependent kinase 2 (`CHEMBL301`, Homo sapiens) | IC50 = 5700.0 nM (pChEMBL 5.24) | PMID:12749903 — Inhibitory activity against Cyclin-dependent kinase 2
- **PubChem BioAssay Summary (CID `5331103`):** `3` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:12749903` (2003): Novel pyrrolyllactone and pyrrolyllactam indolinones as potent cyclin-dependent kinase 2 inhibitors.

### 4. PK / Safety Conclusion
CHEMBL57325 has 0 human trials, FDA records, or Cmax/fu/%F data. RDKit triggers a BRENK Michael_acceptor_1 reactive covalent alert on a sunitinib-like pyrrolyllactam indolinone scaffold with human CDK2 inhibition (IC50 5700.0 nM, PMID:12749903), presenting hinge-kinase promiscuity and covalent reactivity hazards.