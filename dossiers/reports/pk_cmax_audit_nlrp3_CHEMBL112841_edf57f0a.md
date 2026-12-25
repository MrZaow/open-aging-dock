<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL112841 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL112841` (`CHEMBL112841`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL112841`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Dual nanomolar CNS serotonergic off-target potency blocks chronic NLRP3 development. `CHEMBL112841` binds cloned human 5-HT1A (`CHEMBL616120`, Ki = 5.5 nM, pChEMBL = 8.26; `[35S]-GTPgammaS` inverse-agonist assay `CHEMBL615169`) and rat SERT (`CHEMBL881819`, Ki = 72.0 nM, pChEMBL = 7.14) per `PMID:10576696`. With low TPSA (51.16 A^2) and ALogP (4.57) consistent with BBB permeability, dual sub-100 nM 5-HT1A/SERT engagement poses unacceptable CNS toxicity, and 0 human PK/Cmax/fu/%F exist.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 15548724 | **InChIKey**: `VHHQYCSMTQAWIB-UHFFFAOYSA-N`
- **MW**: 463.55 Da | **ALogP**: 4.57 | **TPSA**: 51.16 A^2
- **HBD / HBA / RotB**: 1 / 5 / 5
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6011
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (3 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL616120` | 5-hydroxytryptamine receptor 1A | Homo sapiens | Ki | = 5.5 nM | 8.26 | Displacement of specific [3H]- 5-HT binding to cloned human 5-hydroxytryptamine 1A receptor stably expressed in HeLa cells |
| `CHEMBL615169` | 5-hydroxytryptamine receptor 1A | Homo sapiens | EC50 | N/A | N/A | Stimulation of [35S]- GIPyS binding to cloned human 5-hydroxytryptamine 1A receptor stably expressed in HeLa cells; Inverse |
| `CHEMBL881819` | Sodium-dependent serotonin transporter | Rattus norvegicus | Ki | = 72.0 nM | 7.14 | Displacement of specific [3H]- citalopram binding to 5-HT uptake site in rat whole cortex |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1131886`** (PMID:10576696, DOI: `10.1016/s0960-894x(99)00570-3`, Bioorg Med Chem Lett 1999): Parallel synthesis of 3-aryloxy-2-propanolamines and evaluation as dual affinity 5-HT(1A) and 5-HT re-uptake ligands.
  - *EuropePMC Abstract (`PMID:10576696`)*: A solution phase synthesis for the preparation of 3-aryloxy-2-propanolamine libraries has been developed. This resulted in the identification of 5 as a ligand with dual affinity for 5-HT1A and serotonin reuptake receptors which shows excellent pharmacokinetic parameters.