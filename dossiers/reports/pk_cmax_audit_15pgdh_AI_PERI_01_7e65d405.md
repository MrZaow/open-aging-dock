<!-- task_key=pk_cmax_audit:15pgdh_AI_PERI_01 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_AI_PERI_01 (AI_PERI_01)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `AI De Novo`

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 0 (not indexed); EuropePMC query ("AI_PERI_01") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** De novo AI-designed molecule with 0 experimental PK data, blocked on reactive/pharmacophore alerts and high structural similarity to a potent sub-micromolar NR2B NMDA receptor antagonist (`PK_SAFETY_BLOCK`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=374.44 Da, ALogP=2.96, TPSA=82.11 A^2, HBD=2, HBA=4, RotB=4, Ro5_violations=0, QED=0.6863, PAINS=0, Brenk=1 (triple_bond)
- **Formula / InChIKey:** `C22H22N4O2` | `TXAVDIYABHPAPJ-UHFFFAOYSA-N`
- **Safety / Structural Alerts:** RDKit Brenk = 1 (`triple_bond` from the N-propargyl / heteroarylalkynyl moiety attached to a basic tertiary piperidine nitrogen). This combines a mechanism-based propargylamine MAO-inactivator motif with a basic 4-benzylpiperidine NR2B/hERG pharmacophore.

#### 3. Verified ChEMBL Analog Bioactivities
- **Exact ChEMBL match:** None (0 activities).
- **ChEMBL >=70% similarity:** `CHEMBL115761` (**78.95% Tanimoto**; ChEMBL Dundee `triple bond` alert). In ChEMBL (`CHEMBL1133639`, `PMID:10978188`), `CHEMBL115761` inhibits cloned NR1A/2B NMDA receptors with **IC50 = 420.0 nM** (vs >100,000 nM at NR1A/2A and NR1A/2C), establishing a potent off-target safety block for this scaffold.