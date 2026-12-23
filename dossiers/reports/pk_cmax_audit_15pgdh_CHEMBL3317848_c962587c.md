<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3317848 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL3317848` (`CHEMBL3317848` -> target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL3317848`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `17234824`; InChIKey: `QCBLSHAEIUIFAE-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `330.39` Da | ALogP `4.5` | TPSA `58.2` A^2 | HBD `2` | HBA `2` | RotB `4`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.7398` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.761` kcal/mol, Max Tanimoto `0.2833`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL3367859` [B] | Target: Potassium channel subfamily K member 3 (`CHEMBL2321613`, Homo sapiens) | Inhibition = 56.2 % | PMID:25017033 — Inhibition of TASK-1 (unknown origin) expressed in CHO cells at 3 uM by thallium flux assay
- `CHEMBL3367860` [B] | Target: Potassium channel subfamily K member 3 (`CHEMBL2321613`, Homo sapiens) | IC50 > 3000.0 nM | PMID:25017033 — Inhibition of TASK-1 (unknown origin) expressed in CHO cells by thallium flux assay
- `CHEMBL3367861` [B] | Target: Potassium channel subfamily K member 9 (`CHEMBL2321614`, Homo sapiens) | IC50 > 30000.0 nM | PMID:25017033 — Inhibition of TASK-3 (unknown origin) expressed in CHO cells by thallium flux assay
- **PubChem BioAssay Counter-Screens (CID `17234824`):** `16` total rows; `Inactive` in hERG FluxOR assays (`AID 540323`, `AID 652194`, n=2) and `Inactive` across 11 additional KCNK9/TASK-1/Kir2.1/KCNQ2 FluxOR/electrophysiology screens.
- **EuropePMC:** `PMID:25017033` (2014): Potent and selective inhibitors of the TASK-1 potassium channel through chemical optimization of a bis-amide scaffold.

### 4. PK / Safety Conclusion
CHEMBL3317848 has 0 human trials, FDA entries, or Cmax/fu/%F data. ChEMBL shows weak TASK-1 inhibition (56.2% at 3 uM; IC50 >3000.0 nM) and >30000.0 nM on TASK-3 (PMID:25017033). PubChem confirms Inactive status across hERG (AID 540323, 652194), Kir2.1, and KCNQ2 FluxOR screens, with 0 PAINS/BRENK alerts.