<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL111021 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL111021` (`CHEMBL111021`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL111021`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Potent nanomolar CNS serotonergic off-target liability blocks chronic systemic NLRP3 evaluation. `CHEMBL111021` binds cloned human 5-hydroxytryptamine receptor 1A (`CHEMBL616120`, Ki = 2.8 nM, pChEMBL = 8.55; functional EC50 > 10,000 nM in `CHEMBL615168`) and rat sodium-dependent serotonin transporter (`CHEMBL881819`, Ki = 49.0 nM, pChEMBL = 7.31) per `PMID:10576696`. With TPSA = 51.16 A^2 and ALogP = 4.57 favoring BBB penetration, single-digit nanomolar 5-HT1A and sub-50 nM SERT engagement creates unacceptable central serotonergic and autonomic risks with 0 human PK/Cmax/fu/%F data.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 15548723 | **InChIKey**: `NSNNZSICHPTFIP-UHFFFAOYSA-N`
- **MW**: 463.55 Da | **ALogP**: 4.57 | **TPSA**: 51.16 A^2
- **HBD / HBA / RotB**: 1 / 5 / 5
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6011
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (3 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL616120` | 5-hydroxytryptamine receptor 1A | Homo sapiens | Ki | = 2.8 nM | 8.55 | Displacement of specific [3H]- 5-HT binding to cloned human 5-hydroxytryptamine 1A receptor stably expressed in HeLa cells |
| `CHEMBL615168` | 5-hydroxytryptamine receptor 1A | Homo sapiens | EC50 | > 10000.0 nM | N/A | Stimulation of [35S]- GIPyS binding to cloned human 5-hydroxytryptamine 1A receptor stably expressed in HeLa cells |
| `CHEMBL881819` | Sodium-dependent serotonin transporter | Rattus norvegicus | Ki | = 49.0 nM | 7.31 | Displacement of specific [3H]- citalopram binding to 5-HT uptake site in rat whole cortex |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1131886`** (PMID:10576696, DOI: `10.1016/s0960-894x(99)00570-3`, Bioorg Med Chem Lett 1999): Parallel synthesis of 3-aryloxy-2-propanolamines and evaluation as dual affinity 5-HT(1A) and 5-HT re-uptake ligands.
  - *EuropePMC Abstract (`PMID:10576696`)*: A solution phase synthesis for the preparation of 3-aryloxy-2-propanolamine libraries has been developed. This resulted in the identification of 5 as a ligand with dual affinity for 5-HT1A and serotonin reuptake receptors which shows excellent pharmacokinetic parameters.