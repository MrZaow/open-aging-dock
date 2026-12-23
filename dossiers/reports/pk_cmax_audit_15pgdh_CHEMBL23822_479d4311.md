<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL23822 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL23822` (`CHEMBL23822` -> target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL23822`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `10045010`; InChIKey: `JVGLPNAFXMQTND-QHCPKHFHSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `375.47` Da | ALogP `4.25` | TPSA `55.4` A^2 | HBD `1` | HBA `3` | RotB `6`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.6556` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.742` kcal/mol, Max Tanimoto `0.1818`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL880850` [B] | Target: Substance-P receptor (`CHEMBL249`, Homo sapiens) | IC50 = 153.0 nM (pChEMBL 6.82) | PMID:7513763 — Binding affinity towards cloned neurokinin 1 receptor, based on the displacement of [125I]-labeled substance P
- `CHEMBL750305` [B] | Target: Substance-K receptor (`CHEMBL2327`, Homo sapiens) | IC50 > 5000.0 nM | PMID:7513763 — Binding affinity to the NK2 receptor assayed by displacement of [125I]-Neurokinin A
- `CHEMBL747336` [B] | Target: Neuromedin-K receptor (`CHEMBL4429`, Homo sapiens) | IC50 > 5000.0 nM | PMID:7513763 — Affinity to NK3 receptors assayed by displacement of [125I]-Bolton-Hunter labeled eledoisin radioligand
- **PubChem BioAssay Summary (CID `10045010`):** `3` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:7513763` (1994): Identification of L-tryptophan derivatives with potent and selective antagonist activity at the NK1 receptor.

### 4. PK / Safety Conclusion
CHEMBL23822 has 0 human clinical trials, FDA records, or Cmax/fu/%F data. ChEMBL documents potent sub-micromolar human Substance-P (NK1) receptor antagonism (IC50 153.0 nM; >30x over NK2/NK3, PMID:7513763), and the 3,5-dimethylbenzyl ester is susceptible to rapid plasma esterase cleavage.