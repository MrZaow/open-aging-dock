<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL28577 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL28577 (CHEMBL28577)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 91931668 (synonyms: CHEMBL28577, BDBM50099883, Sodium; (E)-2-amino-5-(2,4-difluoro-phenyl)-5-naphthalen-2-yl-pent-4-enoate); EuropePMC (`"CHEMBL28577" OR "DLLMZUUUVDJRNI-RQZCQDPDSA-M" OR "BDBM50099883"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical 5,5-diaryl-2-amino-4-pentenoate with 0 clinical trials and 0 human PK data; blocked (`PK_SAFETY_BLOCK`) by sub-micromolar CNS GlyT2 neurotransmitter transporter inhibition.

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=352.36 Da, ALogP=3.02, TPSA=66.15 A^2, HBD=1, HBA=3, RotB=5, FormalCharge=-1, Ro5_violations=0, QED=0.7676
- **Formula / InChIKey:** `C21H16F2NO2-` | `DLLMZUUUVDJRNI-RQZCQDPDSA-M`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Zwitterionic amino-acid scaffold (`MW=352.36`, `ALogP=3.02`, `TPSA=66.15 A^2`, `FormalCharge=-1` in input SMILES, `QED=0.7676`, `0` PAINS/Brenk/ChEMBL alerts) with amino-acid transporter/CNS interaction potential.

#### 3. Verified ChEMBL Bioactivities & Literature
- Sodium- and chloride-dependent glycine transporter 2 (`CHEMBL3195`, Rattus norvegicus): IC50 = 770.0 nM, pChEMBL=6.11 [`CHEMBL680372`; `CHEMBL1134076`, PMID:11378357] — In vitro glycine reuptake inhibitory activity against glycine transporter type-2 (GlyT-2) transporter cells after incubation at 30 degrees for 30 min in presence of 50 nM [3H]glycine.
- Sodium- and chloride-dependent glycine transporter 1 (`CHEMBL4556`, Rattus norvegicus): IC50 > 10000.0 nM [`CHEMBL680371`; `CHEMBL1134076`, PMID:11378357] — In vitro glycine reuptake inhibitory activity against glycine transporter type-1 isoform C (GlyT-1c) transporter cells after incubation at 30 degrees for 30 min in presence of 50 nM [3H]glycine.
- **Synthesis & Risk Summary:** Source paper `CHEMBL1134076` (`PMID:11378357`, *Bioorg Med Chem Lett* 2001) demonstrates potent selective inhibition of rat glycine transporter type-2 (`CHEMBL3195`, `IC50 = 770.0 nM`, `pChEMBL = 6.11`; `GlyT1c` `IC50 > 10000.0 nM`), posing inhibitory glycinergic neurotransmission / motor-CNS off-target risks.