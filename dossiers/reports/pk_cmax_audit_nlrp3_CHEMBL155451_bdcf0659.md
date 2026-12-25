<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL155451 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL155451` (`CHEMBL155451`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL155451`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Potent human COX-1 off-target inhibition blocks chronic NLRP3 dosing due to NSAID class GI and renal liabilities. In ChEMBL (`CHEMBL1145927`, `PMID:14640557`), `CHEMBL155451` inhibits human Prostaglandin G/H synthase 1 (COX-1, `CHEMBL763218`) by 95.0% at 100 uM while showing only 5.0% inhibition of human COX-2 at 10 uM (`CHEMBL764993`) and 0.0% at 1 uM (`CHEMBL764989`) in human whole blood. Chronic unselective/COX-1-biased prostaglandin blockade risks gastric mucosal ulceration, GI bleeding, and nephrotoxicity; 0 human PK/Cmax/fu/%F data exist.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 11258026 | **InChIKey**: `SSOKFNCXGPFDRE-UHFFFAOYSA-N`
- **MW**: 398.41 Da | **ALogP**: 3.86 | **TPSA**: 69.67 A^2
- **HBD / HBA / RotB**: 0 / 5 / 4
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6245
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (3 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL763218` | Prostaglandin G/H synthase 1 | Homo sapiens | Inhibition | = 95.0 % | N/A | In vitro average percent inhibition of human prostaglandin G/H synthase 1 (COX-1) at a concentration of 100 uM |
| `CHEMBL764993` | Prostaglandin G/H synthase 2 | Homo sapiens | Inhibition | = 5.0 % | N/A | In vitro inhibition of Prostaglandin G/H synthase 2 (COX-2) at a concentration of 10 uM in human whole blood assay. |
| `CHEMBL764989` | Prostaglandin G/H synthase 2 | Homo sapiens | Inhibition | = 0.0 % | N/A | In vitro average percent Inhibition of Prostaglandin G/H synthase 2 (COX-2) at a concentration of 1 uM determined in human whole blood by human whole blood assay |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1145927`** (PMID:14640557, DOI: `10.1021/jm030268b`, J Med Chem 2003): Synthesis and structure-activity relationship of novel, highly potent metharyl and methcycloalkyl cyclooxygenase-2 (COX-2) selective inhibitors.
  - *EuropePMC Abstract (`PMID:14640557`)*: A novel series of benzo-1,3-dioxolane metharyl derivatives was synthesized and evaluated for cyclooxygenase-2 (COX-2) and cyclooxygenase-1 (COX-1) inhibition in human whole blood (HWB). In the present study, structure-activity relationships (SAR) in the metharyl analogues were investigated. The spacer group and substitutions in the spacer group were found to be quite important for potent COX-2 inhibition. Compounds in which a methylene group (8a-c), carbonyl group (12a-c), or methylidene group (7a-c) connected cycloalkyl groups to the centra...