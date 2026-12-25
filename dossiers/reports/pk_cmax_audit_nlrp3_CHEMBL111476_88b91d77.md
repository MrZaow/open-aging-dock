<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL111476 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL111476` (`CHEMBL111476`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL111476`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Severe endocrine/anti-androgenic off-target toxicity blocks chronic NLRP3 dosing. `CHEMBL111476` is a 4-azasteroid 2-fluorophenyl-carboxamide with sub-nanomolar potency against human steroid 5-alpha-reductase type 2 (`CHEMBL805433`, IC50 < 0.1 nM) and single-digit nanomolar potency against type 1 (`CHEMBL882394`, IC50 = 7.9 nM, pChEMBL = 8.10) reported in `PMID:7650670`. Suppressing systemic and tissue dihydrotestosterone synthesis at sub-nanomolar concentrations is incompatible with chronic anti-inflammatory trials, and 0 human PK/Cmax/fu/%F data exist.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 44338255 | **InChIKey**: `NMPUFHPNLBRJGC-JAKPRZHHSA-N`
- **MW**: 410.53 Da | **ALogP**: 4.68 | **TPSA**: 58.2 A^2
- **HBD / HBA / RotB**: 2 / 2 / 2
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.7439
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (2 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL882394` | 3-oxo-5-alpha-steroid 4-dehydrogenase 1 | Homo sapiens | IC50 | = 7.9 nM | 8.10 | Inhibition of recombinant human Steroid 5-alpha-reductase type I |
| `CHEMBL805433` | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 | Homo sapiens | IC50 | < 0.1 nM | N/A | Inhibition of recombinant human Steroid 5-alpha-reductase type 2 |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1128511`** (PMID:7650670, DOI: `10.1021/jm00017a001`, J Med Chem 1995): 4-Aza-3-oxo-5 alpha-androst-1-ene-17 beta-N-aryl-carboxamides as dual inhibitors of human type 1 and type 2 steroid 5 alpha-reductases. Dramatic effect of N-aryl substituents on type 1 and type 2 5 alpha-reductase inhibitory potency.