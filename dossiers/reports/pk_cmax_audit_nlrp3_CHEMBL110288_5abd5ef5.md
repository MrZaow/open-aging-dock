<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL110288 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL110288` (`CHEMBL110288`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL110288`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Severe endocrine off-target toxicity blocks chronic NLRP3 dosing. `CHEMBL110288` is a 4-aza-3-oxo-5alpha-androst-1-ene 17beta-N-aryl-carboxamide (4-azasteroid) exhibiting sub-nanomolar inhibition of recombinant human steroid 5-alpha-reductase type 2 (`CHEMBL805433`, IC50 < 0.1 nM; kinetic Ki = 1.3 nM in `CHEMBL628153`, pChEMBL = 8.89; rapid time-dependent inactivation `k3/ki = 9,700,000 M-1 s-1` in `CHEMBL639134`) and nanomolar inhibition of human type 1 (`CHEMBL882394`, IC50 = 5.6 nM, pChEMBL = 8.25; Ki = 12.0 nM in `CHEMBL628151`). Additionally, ALogP = 5.56 triggers 1 Lipinski Ro5 violation, and there are 0 human PK, Cmax, fu, or %F measurements.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 9981699 | **InChIKey**: `GPGLGVIBAVITFL-NKJVGWOCSA-N`
- **MW**: 460.54 Da | **ALogP**: 5.56 | **TPSA**: 58.2 A^2
- **HBD / HBA / RotB**: 2 / 2 / 2
- **Lipinski Ro5 Violations**: 1 | **QED**: 0.6074
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (6 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL882394` | 3-oxo-5-alpha-steroid 4-dehydrogenase 1 | Homo sapiens | IC50 | = 5.6 nM | 8.25 | Inhibition of recombinant human Steroid 5-alpha-reductase type I |
| `CHEMBL805433` | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 | Homo sapiens | IC50 | < 0.1 nM | N/A | Inhibition of recombinant human Steroid 5-alpha-reductase type 2 |
| `CHEMBL628151` | ADMET | N/A | Ki | = 12.0 nM | 7.92 | Kinetic Parameter Ki for Inhibition of Type 1 5-alpha-reductase |
| `CHEMBL639133` | ADMET | N/A | k3/ki | = 35000.0 M-1 s-1 | N/A | Kinetic Parameter k3/k1 for Inhibition of Type 1 5-alpha-reductase |
| `CHEMBL628153` | ADMET | N/A | Ki | = 1.3 nM | 8.89 | Kinetic Parameter Ki for Inhibition of Type-2 5-alpha-reductase |
| `CHEMBL639134` | ADMET | N/A | k3/ki | = 9700000.0 M-1 s-1 | N/A | Kinetic Parameter k3/k1 for Inhibition of Type-2 5-alpha-reductase |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1128511`** (PMID:7650670, DOI: `10.1021/jm00017a001`, J Med Chem 1995): 4-Aza-3-oxo-5 alpha-androst-1-ene-17 beta-N-aryl-carboxamides as dual inhibitors of human type 1 and type 2 steroid 5 alpha-reductases. Dramatic effect of N-aryl substituents on type 1 and type 2 5 alpha-reductase inhibitory potency.