<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL114453 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL114453` (`CHEMBL114453`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL114453`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: High oral bioavailability (preclinical ADMET F = 65.0%, `CHEMBL880284`) combined with low TPSA (32.70 A^2) and potent dual CNS serotonergic agonism/reuptake inhibition produces a severe central safety block. In ChEMBL (`PMID:10576696`, `PMID:16220969`), `CHEMBL114453` exhibits human 5-HT1A Ki = 8.3 nM (pChEMBL = 8.08), functional agonist EC50 = 37.0 nM (87.0% efficacy, `CHEMBL616029`), and human/rat SERT Ki = 10.0 nM (pChEMBL = 8.00). Despite F = 65.0% in preclinical ADMET, 0 human PK/Cmax/fu data exist and potent dual CNS pharmacology precludes chronic NLRP3 dosing.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 10068815 | **InChIKey**: `VDHDMUDOZMDKBK-UHFFFAOYSA-N`
- **MW**: 387.52 Da | **ALogP**: 4.65 | **TPSA**: 32.7 A^2
- **HBD / HBA / RotB**: 1 / 3 / 5
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6914
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (7 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL616120` | 5-hydroxytryptamine receptor 1A | Homo sapiens | Ki | = 8.3 nM | 8.08 | Displacement of specific [3H]- 5-HT binding to cloned human 5-hydroxytryptamine 1A receptor stably expressed in HeLa cells |
| `CHEMBL615168` | 5-hydroxytryptamine receptor 1A | Homo sapiens | EC50 | = 37.0 nM | 7.43 | Stimulation of [35S]- GIPyS binding to cloned human 5-hydroxytryptamine 1A receptor stably expressed in HeLa cells |
| `CHEMBL616029` | 5-hydroxytryptamine receptor 1A | Homo sapiens | Efficacy | = 87.0 % | N/A | Percent efficacy against human 5-hydroxytryptamine 1A receptor relative to maximal 5-HT response |
| `CHEMBL881819` | Sodium-dependent serotonin transporter | Rattus norvegicus | Ki | = 10.0 nM | 8.00 | Displacement of specific [3H]- citalopram binding to 5-HT uptake site in rat whole cortex |
| `CHEMBL884575` | 5-hydroxytryptamine receptor 1A | Homo sapiens | Ki | = 8.3 nM | 8.08 | Inhibition constant against 5-hydroxytryptamine 1A receptor |
| `CHEMBL881225` | Sodium-dependent serotonin transporter | Homo sapiens | Ki | = 10.0 nM | 8.00 | Inhibition constant against serotonin transporter |
| `CHEMBL880284` | ADMET | N/A | F | = 65.0 % | N/A | Oral bioavailability |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1131886`** (PMID:10576696, DOI: `10.1016/s0960-894x(99)00570-3`, Bioorg Med Chem Lett 1999): Parallel synthesis of 3-aryloxy-2-propanolamines and evaluation as dual affinity 5-HT(1A) and 5-HT re-uptake ligands.
  - *EuropePMC Abstract (`PMID:10576696`)*: A solution phase synthesis for the preparation of 3-aryloxy-2-propanolamine libraries has been developed. This resulted in the identification of 5 as a ligand with dual affinity for 5-HT1A and serotonin reuptake receptors which shows excellent pharmacokinetic parameters.
- **`CHEMBL1140446`** (PMID:16220969, DOI: `10.1021/jm058225d`, J Med Chem 2005): Designed multiple ligands. An emerging drug discovery paradigm.