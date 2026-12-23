<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL102650 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL102650 (Target: 15pgdh)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL102650`):** `max_phase = None`, `pref_name = None`, PubChem CID `44333760` (Synonyms: CHEMBL102650, SCHEMBL19203481, BDBM50132252, 2-Biphenyl-4-yl-N-[4-(5-methyl-2,4-dioxo-3,4-dihydro-2H-pyrimidin-1-yl)-but-2-enyl]-acetamide).
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Labels:** 0 labels found.
- **EuropePMC:** 0 direct hits for `CHEMBL102650`.
- **Human PK Parameters:** 0 reported human PK studies, `Cmax = N/A`, `fu = N/A`, `%F = N/A`.

### 2. RDKit Physicochemical & Structural Alert Profile
- **InChIKey:** `NNHYUNNGFXOCDC-WAYWQWQTSA-N`
- **Descriptors:** MW = `389.46` Da, ALogP = `2.427`, TPSA = `83.96` A^2, HBD = `2`, HBA = `3`, RotB = `7`, Ro5 violations = `0`, QED = `0.6089`.
- **Structural Alerts:** PAINS = `0`; BRENK = `1 (isolated_alkene)`.

### 3. ChEMBL Bioactivities (3 records)
- Thymidine kinase, cytosolic (Homo sapiens): IC50 = 4100.0 nM, pChEMBL 5.39 [CHEMBL1144975 / PMID:12941326] — Inhibitory concentration on phosphorylation of [methyl-3H]-dTh by human Thymidine Kinase 2
- Thymidine kinase, cytosolic (Homo sapiens): IC50 = 119000.0 nM [CHEMBL1144975 / PMID:12941326] — Inhibitory concentration on phosphorylation of [methyl-3H]-dTh by HSV-1 Thymidine Kinase
- Thymidine kinase, cytosolic (Homo sapiens): IC50 > 500000.0 nM [CHEMBL1144975 / PMID:12941326] — Inhibitory concentration on phosphorylation of [methyl-3H]-dTh by human Thymidine Kinase 1

### 4. Exposure & Safety Assessment
RDKit BRENK structural alert (isolated_alkene) coupled with selective inhibition of human mitochondrial thymidine kinase 2 (TK2 IC50 = 4100.0 nM, pChEMBL 5.39 vs TK1 > 500000.0 nM, PMID:12941326) flags a mitochondrial off-target and reactive-alkene safety block.