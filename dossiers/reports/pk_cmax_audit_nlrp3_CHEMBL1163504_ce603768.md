<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL1163504 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL1163504` (`CHEMBL1163504`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL1163504`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Cellular cytotoxicity and a reactive Michael acceptor alert block chronic non-oncology NLRP3 dosing. `CHEMBL1163504` is an indirubin-5-carboxamide derivative (`PMID:20488718`) synthesized to improve aqueous solubility (> 2,000.0 ug/mL in `CHEMBL1168341`) while retaining antitumor cytotoxicity (`CHEMBL1168342`, antiproliferative IC50 = 6,000.0 nM against human LXFL 529L cells). RDKit flags a Brenk `Michael_acceptor_1` alert on the planar bis-oxindole core, consistent with promiscuous kinase/cytotoxic oncology liability; 0 human PK/Cmax/fu/%F data exist.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 46906628 | **InChIKey**: `KLIHSZJGYZREBH-MRCUWXFGSA-N`
- **MW**: 431.5 Da | **ALogP**: 1.64 | **TPSA**: 93.78 A^2
- **HBD / HBA / RotB**: 3 / 6 / 4
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6376
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = Michael_acceptor_1

### 3. Verified ChEMBL Bioactivities & ADMET Records (2 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL1168341` | No relevant target | N/A | Solubility | > 2000.0 ug.mL-1 | N/A | Solubility in water by spectrophotometry |
| `CHEMBL1168342` | NON-PROTEIN TARGET | N/A | IC50 | = 6000.0 nM | 5.22 | Antiproliferative activity against human LXFL 529L cells after 3 days by sulforhodamine B assay |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1165969`** (PMID:20488718, DOI: `10.1016/j.bmc.2010.04.066`, Bioorg Med Chem 2010): Synthesis and cytotoxicity of novel indirubin-5-carboxamides.
  - *EuropePMC Abstract (`PMID:20488718`)*: Indirubins have been reported to act as potent inhibitors of protein kinases relevant to tumorigenesis and of tumor cell growth, but their development to antitumor drugs suffer from their poor water solubility. We synthesized a novel class of indirubin derivatives, indirubin-5-carboxamides, carrying amide substituents with basic centers. Quaternization or protonation of these alkylamino substituents provided indirubins with significantly improved solubility without loss of bioactivity.