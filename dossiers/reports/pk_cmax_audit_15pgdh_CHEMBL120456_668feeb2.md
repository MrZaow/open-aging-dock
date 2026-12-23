<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120456 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL120456 (Target: 15pgdh)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL120456`):** `max_phase = None`, `pref_name = None`, PubChem CID `9952559` (Synonyms: CHEMBL120456, BDBM50107545, 3-[4-Methoxy-3-(4-trifluoromethyl-benzylcarbamoyl)-phenyl]-2-methyl-propionic acid).
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Labels:** 0 labels found.
- **EuropePMC:** 0 direct hits for `CHEMBL120456`.
- **Human PK Parameters:** 0 reported human PK studies, `Cmax = N/A`, `fu = N/A`, `%F = N/A`.

### 2. RDKit Physicochemical & Structural Alert Profile
- **InChIKey:** `NTINKAOSIRSUBX-UHFFFAOYSA-N`
- **Descriptors:** MW = `395.38` Da, ALogP = `3.907`, TPSA = `75.63` A^2, HBD = `2`, HBA = `3`, RotB = `7`, Ro5 violations = `0`, QED = `0.7455`.
- **Structural Alerts:** PAINS = `0`; BRENK = `0`.

### 3. ChEMBL Bioactivities (5 records)
- Peroxisome proliferator-activated receptor alpha (Homo sapiens): EC50 = 240.0 nM, pChEMBL 6.62 [CHEMBL1145047 / PMID:12904063] — In vitro effective concentration for agonist activity on human Peroxisome proliferator activated receptor alpha-Gal4 chimeric receptor in transfected KRP-297 cells
- Peroxisome proliferator-activated receptor gamma (Homo sapiens): IA  None unitless [CHEMBL1145047 / PMID:12904063] — In vitro effective concentration for agonist activity on human Peroxisome proliferator activated receptor gamma-Gal4 chimeric receptor in transfected CHO-K1 cells at 10 uM
- Peroxisome proliferator-activated receptor delta (Homo sapiens): EC50 = 2800.0 nM, pChEMBL 5.55 [CHEMBL1145047 / PMID:12904063] — Agonist activity on Gal4 chimeric human Peroxisome proliferator activated receptor delta expressed in CHO-K1 cells
- Peroxisome proliferator-activated receptor alpha (Homo sapiens): EC50 = 240.0 nM, pChEMBL 6.62 [CHEMBL1135098 / PMID:11738577] — Transactivation of human Peroxisome proliferator activated receptor alpha expressed in CHO-K1 cells
- Peroxisome proliferator-activated receptor gamma (Homo sapiens): EC50  None nM [CHEMBL1135098 / PMID:11738577] — Inhibition of transcriptional activation of human Peroxisome proliferator activated receptor gamma in CHO-K1 cells;ia means inactive at 10 uM

### 4. Exposure & Safety Assessment
Potent human PPARalpha activation (EC50 = 240.0 nM, pChEMBL 6.62 across two studies: PMID:12904063, PMID:11738577) plus weak PPARdelta agonism (EC50 = 2800.0 nM, pChEMBL 5.55) creates an endocrine/metabolic nuclear-receptor off-target block.