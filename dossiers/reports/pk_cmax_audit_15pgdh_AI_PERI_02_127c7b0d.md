<!-- task_key=pk_cmax_audit:15pgdh_AI_PERI_02 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_AI_PERI_02 (AI_PERI_02)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `AI De Novo`

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 0 (not indexed); EuropePMC name/ID query hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** De novo AI-designed carboxamide analog of `AI_PERI_01` with 0 experimental PK data, blocked due to reactive/pharmacophore structural alerts and high similarity to a potent sub-micromolar NMDA NR2B antagonist (`PK_SAFETY_BLOCK`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=373.46 Da, ALogP=2.36, TPSA=87.90 A^2, HBD=2, HBA=4, RotB=4, Ro5_violations=0, QED=0.6874, PAINS=0, Brenk=1 (triple_bond)
- **Formula / InChIKey:** `C22H23N5O` | `NDMYXQODYIZVNQ-UHFFFAOYSA-N`
- **Safety / Structural Alerts:** RDKit Brenk = 1 (`triple_bond` from the N-propargyl / heteroarylalkynyl moiety attached to a basic tertiary piperidine amine). This motif represents a classic propargylamine MAO mechanism-based inactivator pharmacophore plus a basic 4-benzylpiperidine scaffold carrying CNS NR2B and hERG risks.

#### 3. Verified ChEMBL Analog Bioactivities
- **Exact ChEMBL match:** None (0 activities).
- **ChEMBL >=70% similarity:** `CHEMBL115761` (**74.58% Tanimoto**; ChEMBL Dundee `triple bond` alert). In ChEMBL (`CHEMBL1133639`, `PMID:10978188`), `CHEMBL115761` selectively blocks cloned NR1A/2B NMDA receptors with **IC50 = 420.0 nM** (vs >100,000 nM at NR1A/2A and NR1A/2C), confirming high off-target neurotoxicity risk for this chemotype.