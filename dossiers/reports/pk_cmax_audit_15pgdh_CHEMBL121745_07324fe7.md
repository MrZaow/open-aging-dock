<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL121745 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL121745` (`CHEMBL121745` -> target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL121745`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `44348080`; InChIKey: `DQHZQQORLJPWBW-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `355.45` Da | ALogP `4.33` | TPSA `29.54` A^2 | HBD `0` | HBA `3` | RotB `7`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.6926` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.771` kcal/mol, Max Tanimoto `0.2105`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL653226` [F] | Target: Neuronal acetylcholine receptor; alpha3/beta4 (`CHEMBL1907594`, Homo sapiens) | IC50 = 5200.0 nM (pChEMBL 5.28) | PMID:15203153 — Effect on alpha3-beta4 neuronal nicotinic acetylcholine receptor-stimulated adrenal catecholamine secretion
- **PubChem BioAssay Summary (CID `44348080`):** `2` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:15203153` (2004): Structure activity studies of ring E analogues of methyllycaconitine. Part 2: Synthesis of antagonists to the alpha3beta4* nicotinic acetylcholine receptors through modifications to the ester.

### 4. PK / Safety Conclusion
No clinical trials, FDA labels/events, or human PK (Cmax, fu, %F) exist for CHEMBL121745. ChEMBL records only weak human alpha3/beta4 nAChR antagonism (IC50 5200.0 nM, PMID:15203153) with 0 PAINS/BRENK alerts, while the primary-alcohol benzoate ester poses rapid plasma esterase cleavage liability.