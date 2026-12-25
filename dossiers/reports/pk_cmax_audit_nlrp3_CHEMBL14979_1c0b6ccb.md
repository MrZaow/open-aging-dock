<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL14979 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL14979` (`CHEMBL14979`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL14979`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Potent broad-spectrum antibacterial activity on a 1-(2,4-difluorophenyl)-6-fluoroquinolone scaffold blocks chronic non-infectious NLRP3 dosing. In ChEMBL (`PMID:8576916`, `PMID:10737746`), `CHEMBL14979` inhibits *Staphylococcus aureus* (MIC = 0.8 ug/mL, `CHEMBL807339`), *Mycolicibacterium fortuitum* (MIC = 2.0 ug/mL, `CHEMBL748677`), *Escherichia coli* (MIC = 3.1 ug/mL, `CHEMBL679318`/`CHEMBL678474`), and *M. smegmatis* (MIC = 4.0 ug/mL, `CHEMBL752176`). Chronic exposure to an active fluoroquinolone causes microbiome disruption, AMR selection, and severe fluoroquinolone class toxicities; 0 human PK/Cmax/fu/%F exist.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 465925 | **InChIKey**: `PZXGPIODQUWHNC-UHFFFAOYSA-N`
- **MW**: 459.47 Da | **ALogP**: 3.88 | **TPSA**: 65.78 A^2
- **HBD / HBA / RotB**: 1 / 4 / 5
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6274
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (8 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL679318` | Escherichia coli | Escherichia coli | MIC | = 3.1 ug.mL-1 | N/A | Minimum inhibitory concentration against Escherichia coli |
| `CHEMBL678474` | Escherichia coli | Escherichia coli | MIC | = 3.1 ug.mL-1 | N/A | Anti-bacterial activity was tested against Gram-negative EC-1 bacterium |
| `CHEMBL771949` | Pseudomonas aeruginosa | Pseudomonas aeruginosa | MIC | > 3.1 ug.mL-1 | N/A | Anti-bacterial activity tested against Gram-negative PA-7 bacterium |
| `CHEMBL807339` | Staphylococcus aureus | Staphylococcus aureus | MIC | = 0.8 ug.mL-1 | N/A | Anti-bacterial activity was tested against Gram-positive SA-13 bacterium |
| `CHEMBL807780` | Streptococcus pyogenes | Streptococcus pyogenes | MIC | > 3.1 ug.mL-1 | N/A | Anti-bacterial activity tested against Gram-positive SP1-1 bacterium |
| `CHEMBL748677` | Mycolicibacterium fortuitum | Mycolicibacterium fortuitum | MIC | = 2.0 ug.mL-1 | N/A | Anti-bacterial activity tested against Mycobacterium fortuitum (ATCG 6841) |
| `CHEMBL752176` | Mycolicibacterium smegmatis | Mycolicibacterium smegmatis | MIC | = 4.0 ug.mL-1 | N/A | Anti-bacterial activity tested against Mycobacterium smegmatis (ATCG 19420) |
| `CHEMBL631421` | No relevant target | N/A | CLogP | = 6.12 | N/A | Calculated partition coefficient (clogP) |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1129477`** (PMID:8576916, DOI: `10.1021/jm9507082`, J Med Chem 1996): Structure-activity relationships of the quinolone antibacterials against mycobacteria: effect of structural changes at N-1 and C-7.
  - *EuropePMC Abstract (`PMID:8576916`)*: The re-emergence of tuberculosis infections which are resistant to conventional drug therapy has demonstrated the need for alternative chemotherapy against Mycobacterium tuberculosis. As part of a study to optimize the quinolone antibacterials against M. tuberculosis, we have prepared a series of N-1- and C-7-substituted quinolones to examine specific structure-activity relationships between modifications of the quinolone at these two positions and activity against mycobacteria. The compounds, synthesized by literature procedures, were evalu...
- **`CHEMBL1132978`** (PMID:10737746, DOI: `10.1021/jm980448z`, J Med Chem 2000): Artificial neural network applied to prediction of fluorquinolone antibacterial activity by topological methods.
  - *EuropePMC Abstract (`PMID:10737746`)*: A new topological method that makes it possible to predict the properties of molecules on the basis of their chemical structures is applied in the present study to quinolone antimicrobial agents. This method uses neural networks in which training algorithms are used as well as different concepts and methods of artificial intelligence with a suitable set of topological descriptors. This makes it possible to determine the minimal inhibitory concentration (MIC) of quinolones. Analysis of the results shows that the experimental and calculated va...