<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL122116 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL122116` (`CHEMBL122116`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL122116`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Sub-100 nM CNS dopamine D4 receptor antagonism and a Brenk coumarin structural alert block chronic NLRP3 dosing. `CHEMBL122116` binds cloned human D(4) dopamine receptor D4.2 (`CHEMBL671240`, Ki = 74.0 nM, pChEMBL = 7.13) in `PMID:10479303`, a CNS-targeted series with low TPSA (36.69 A^2) and ALogP = 3.42 favoring brain penetration (analog 22 altered striatal/hippocampal DOPA accumulation in rats). RDKit additionally flags the Brenk `cumarine` alert; 0 human PK/Cmax/fu/%F data exist.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 10688157 | **InChIKey**: `CNUXCSUXFTXJBN-UHFFFAOYSA-N`
- **MW**: 334.42 Da | **ALogP**: 3.42 | **TPSA**: 36.69 A^2
- **HBD / HBA / RotB**: 0 / 4 / 3
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6878
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = cumarine

### 3. Verified ChEMBL Bioactivities & ADMET Records (1 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL671240` | D(4) dopamine receptor | Homo sapiens | Ki | = 74.0 nM | 7.13 | Binding affinity using [3H]spiperone displacement from cloned human Dopamine receptor D4.2 expressed in CHO-K1 cells |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1132384`** (PMID:10479303, DOI: `10.1021/jm990266k`, J Med Chem 1999): Design, synthesis, and evaluation of chromen-2-ones as potent and selective human dopamine D4 antagonists.
  - *EuropePMC Abstract (`PMID:10479303`)*: The discovery of a series of chromen-2-ones with selective affinity for the dopamine (DA) D4 receptor is described. Target compounds were tested for binding to cloned human DA D2L, D3, and D4.2 receptor subtypes expressed in Chinese hamster ovary K1 cells. Several compounds demonstrated high affinity (<20 nM, K(i)) and greater than 100-fold selectivity for DA D4.2 versus DA D2L receptors. The results of a SAR study are discussed within. In a DA D4 functional assay measuring [(3)H]thymidine uptake, target compounds showed antagonist activity ...