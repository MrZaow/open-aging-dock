<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL102452 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL102452` (`CHEMBL102452` -> target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL102452`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `44335336`; InChIKey: `GRJGKRWJSKONHR-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `335.45` Da | ALogP `3.42` | TPSA `62.28` A^2 | HBD `1` | HBA `4` | RotB `6`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.8218` | PAINS: `None (0 alerts)` | BRENK: `Aliphatic_long_chain`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.765` kcal/mol, Max Tanimoto `0.2687`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL697085` [B] | Target: Histamine H3 receptor (`CHEMBL4124`, Rattus norvegicus) | Ki = 128.82 nM (pChEMBL 6.89) | PMID:12372505 — Binding affinity at rat cortical Histamine 3 receptor
- `CHEMBL697082` [B] | Target: Histamine H1 receptor (`CHEMBL231`, Homo sapiens) | Ki = 3548.13 nM (pChEMBL 5.45) | PMID:12372505 — Binding affinity at human cortical Histamine 1 receptor
- `CHEMBL697083` [B] | Target: Histamine H2 receptor (`CHEMBL1941`, Homo sapiens) | Ki = 33884.42 nM (pChEMBL 4.47) | PMID:12372505 — Binding affinity at human cortical Histamine 2 receptor
- `CHEMBL697084` [B] | Target: Histamine H3 receptor (`CHEMBL264`, Homo sapiens) | Ki = 199.53 nM (pChEMBL 6.70) | PMID:12372505 — Binding affinity at human cloned Histamine 3 receptor
- **PubChem BioAssay Summary (CID `44335336`):** `4` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:12372505` (2002): Aminoalkoxybiphenylnitriles as histamine-3 receptor ligands.

### 4. PK / Safety Conclusion
CHEMBL102452 has 0 human clinical trials, FDA records, or Cmax/fu/%F data. ChEMBL/PubChem document potent sub-micromolar off-target affinity at human H3 (Ki 199.53 nM) and rat H3 (Ki 128.82 nM, PMID:12372505) plus an RDKit BRENK Aliphatic_long_chain alert, creating CNS arousal/cholinergic off-target risk.