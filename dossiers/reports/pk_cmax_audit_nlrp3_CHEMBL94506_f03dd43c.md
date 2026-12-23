<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL94506 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `nlrp3_CHEMBL94506` (`CHEMBL94506` -> target `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL94506`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `14969597`; InChIKey: `KJHSDGIRRSQGCB-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `340.37` Da | ALogP `4.6` | TPSA `34.89` A^2 | HBD `0` | HBA `2` | RotB `2`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.6831` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.686` kcal/mol, Max Tanimoto `0.2105`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL812284` [B] | Target: DNA topoisomerase II (`CHEMBL2094255`, Homo sapiens) | EC50 = 16000.0 nM (pChEMBL 4.80) | PMID:8410993 — Tested for inhibition of topoisomerase II isolated from HeLa cells by DNA-cleavage assay
- **PubChem BioAssay Summary (CID `14969597`):** `2` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:8410993` (1993): Mammalian topoisomerase II inhibitory activity of 1-cyclopropyl-6,8- difluoro-1,4-dihydro-7-(2,6-dimethyl-4-pyridinyl)-4-oxo-3-quinolinecarb oxylic acid and related derivatives.

### 4. PK / Safety Conclusion
CHEMBL94506 has 0 human trials, FDA records, or Cmax/fu/%F data. ChEMBL and PubChem (AID 211292) report mammalian DNA topoisomerase II DNA-cleavage activity in HeLa cells (EC50 16000.0 nM; PMID:8410993 notes EC50 7.6 uM for lead 1), representing a direct clastogenic/genotoxicity safety block.