<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL111713 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL111713` (`CHEMBL111713`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL111713`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Potent nanomolar CNS 5-HT1A agonism and SERT inhibition block chronic NLRP3 dosing. `CHEMBL111713` displays high affinity for human 5-HT1A (`CHEMBL616120`, Ki = 2.3 nM, pChEMBL = 8.64), potent functional agonism in `[35S]-GTPgammaS` binding (`CHEMBL615168`, EC50 = 3.5 nM, pChEMBL = 8.46; normalized efficacy = 65.0% in `CHEMBL615982`), and rat SERT binding (`CHEMBL881819`, Ki = 45.0 nM, pChEMBL = 7.35) in `PMID:10576696`. TPSA = 59.0 A^2 and ALogP = 4.37 support CNS penetration, posing acute serotonergic/neurobehavioral risks with 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 15548722 | **InChIKey**: `ZAPJYPXIPRXXNB-UHFFFAOYSA-N`
- **MW**: 461.53 Da | **ALogP**: 4.37 | **TPSA**: 59.0 A^2
- **HBD / HBA / RotB**: 1 / 5 / 5
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6116
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (4 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL616120` | 5-hydroxytryptamine receptor 1A | Homo sapiens | Ki | = 2.3 nM | 8.64 | Displacement of specific [3H]- 5-HT binding to cloned human 5-hydroxytryptamine 1A receptor stably expressed in HeLa cells |
| `CHEMBL615168` | 5-hydroxytryptamine receptor 1A | Homo sapiens | EC50 | = 3.5 nM | 8.46 | Stimulation of [35S]- GIPyS binding to cloned human 5-hydroxytryptamine 1A receptor stably expressed in HeLa cells |
| `CHEMBL615982` | 5-hydroxytryptamine receptor 1A | Homo sapiens | Efficacy | = 65.0 % | N/A | Percent efficacy against cloned human 5-hydroxytryptamine 1A receptor normalized to the maximal 5-HT response |
| `CHEMBL881819` | Sodium-dependent serotonin transporter | Rattus norvegicus | Ki | = 45.0 nM | 7.35 | Displacement of specific [3H]- citalopram binding to 5-HT uptake site in rat whole cortex |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1131886`** (PMID:10576696, DOI: `10.1016/s0960-894x(99)00570-3`, Bioorg Med Chem Lett 1999): Parallel synthesis of 3-aryloxy-2-propanolamines and evaluation as dual affinity 5-HT(1A) and 5-HT re-uptake ligands.
  - *EuropePMC Abstract (`PMID:10576696`)*: A solution phase synthesis for the preparation of 3-aryloxy-2-propanolamine libraries has been developed. This resulted in the identification of 5 as a ligand with dual affinity for 5-HT1A and serotonin reuptake receptors which shows excellent pharmacokinetic parameters.