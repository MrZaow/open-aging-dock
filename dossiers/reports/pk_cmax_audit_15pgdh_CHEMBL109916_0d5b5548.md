<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL109916 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL109916 (CHEMBL109916)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 44339449 (synonyms: CHEMBL109916, 1-(4-fluorobenzyl)-4-[3-(trifluoromethyl)phenyl]-4-piperidinol, BDBM50132646, 1-(4-Fluoro-benzyl)-4-(3-trifluoromethyl-phenyl)-piperidin-4-ol); EuropePMC (`"CHEMBL109916" OR "DUUJPLJVPGJYKB-UHFFFAOYSA-N" OR "BDBM50132646"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical 4-phenylpiperidin-4-ol with 0 clinical trials and 0 human PK data; blocked (`PK_SAFETY_BLOCK`) by potent sub-micromolar human Nociceptin (`OPRL1`) receptor off-target affinity and high CNS partitioning.

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=353.36 Da, ALogP=4.33, TPSA=23.47 A^2, HBD=1, HBA=2, RotB=3, FormalCharge=0, Ro5_violations=0, QED=0.8306
- **Formula / InChIKey:** `C19H19F4NO` | `DUUJPLJVPGJYKB-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Lipophilic basic amine (`ALogP=4.33`, `TPSA=23.47 A^2`, `HBD=1`, `HBA=2`, `MW=353.36`, `QED=0.8306`) predicts high BBB permeability and carries classical basic 4-phenylpiperidine hERG/CNS off-target risk (`0` PAINS/Brenk).

#### 3. Verified ChEMBL Bioactivities & Literature
- Nociceptin receptor (`CHEMBL2014`, Homo sapiens): Inhibition = 80.0 % [`CHEMBL750184`; `CHEMBL1136236`, PMID:12951102] — Inhibitory activity against human orphanin FQ receptor expressed in recombinant HEK 293 cells
- Nociceptin receptor (`CHEMBL2014`, Homo sapiens): Ki = 692.0 nM, pChEMBL=6.16 [`CHEMBL750189`; `CHEMBL1136236`, PMID:12951102] — Binding affinity against human orphanin FQ receptor expressed in recombinant HEK 293 cells
- **Synthesis & Risk Summary:** Source paper `CHEMBL1136236` (`PMID:12951102`, *Bioorg Med Chem Lett* 2003) reports potent binding to the human Nociceptin (orphanin FQ) receptor (`CHEMBL2014`, `Ki = 692.0 nM`, `pChEMBL = 6.16`, `80.0%` inhibition), precluding safe peripheral 15-PGDH repurposing without eliminating opioid/ORL1 and potential hERG activity.