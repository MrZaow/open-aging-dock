<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL112656 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL112656` (`CHEMBL112656`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL112656`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Potent pan-opioid receptor agonism creates severe clinical safety and confounding risks. `CHEMBL112656` is a 17-methyl-6,7-dehydro-3,14-dihydroxy-4,5alpha-epoxy-6,7:4',5'-pyrimidinomorphinan (oxymorphone derivative, `PMID:10612602`) that potently binds and activates human Delta-type opioid receptor (`CHEMBL666297` Ki = 6.48 nM, EC50 = 24.0 nM, stimulation = 92.5%), Mu-type opioid receptor (`CHEMBL747704` Ki = 7.34 nM, EC50 = 58.42 nM, stimulation = 89.4%), and Kappa-type opioid receptor (`CHEMBL699593` Ki = 45.01 nM). Mu/delta opioid agonism carries respiratory depression, dependence, GI dysmotility, and direct immunomodulatory confounding; 0 human PK/Cmax/fu/%F exist.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 10387038 | **InChIKey**: `XUUWKSLSKQMXRE-UHFFFAOYSA-N`
- **MW**: 413.48 Da | **ALogP**: 2.77 | **TPSA**: 78.71 A^2
- **HBD / HBA / RotB**: 2 / 6 / 1
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6388
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (9 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL747704` | Mu-type opioid receptor | Homo sapiens | Ki | = 7.34 nM | 8.13 | Binding affinity towards human opioid Mu receptor transfected into Chinese hamster ovary (CHO) cells using [3H]DAMGO as radioligand |
| `CHEMBL666297` | Delta-type opioid receptor | Homo sapiens | Ki | = 6.48 nM | 8.19 | Binding affinity towards human opioid Delta receptor transfected into Chinese hamster ovary (CHO) cells using [3H]Cl-DPDPE as radioligand. |
| `CHEMBL699593` | Kappa-type opioid receptor | Homo sapiens | Ki | = 45.01 nM | 7.35 | Binding affinity towards human opioid Kappa receptor transfected into Chinese hamster ovary (CHO) cells using [3H]U-69593 as radioligand. |
| `CHEMBL747703` | Mu-type opioid receptor | Homo sapiens | EC50 | = 58.42 nM | 7.23 | Agonistic activity against human opioid Mu receptor transfected into Chinese hamster ovary (CHO) cells using [3H]-DAMGO as radioligand |
| `CHEMBL666296` | Delta-type opioid receptor | Homo sapiens | EC50 | = 24.0 nM | 7.62 | Agonistic activity against human opioid Delta receptor transfected into Chinese hamster ovary (CHO) cells using [3H]Cl-DPDPE as radioligand |
| `CHEMBL699591` | Kappa-type opioid receptor | Homo sapiens | EC50 | = 1421.0 nM | 5.85 | Agonistic activity against human opioid Kappa receptor transfected into Chinese hamster ovary (CHO) cells using [3H]U-69593 as radioligand |
| `CHEMBL747706` | Mu-type opioid receptor | Homo sapiens | Stimulation | = 89.4 % | N/A | Agonistic activity against human opioid Mu receptor transfected into Chinese hamster ovary (CHO) cells using [3H]DAMGO as radioligand |
| `CHEMBL666298` | Delta-type opioid receptor | Homo sapiens | Stimulation | = 92.5 % | N/A | Agonistic activity against human opioid Delta receptor transfected into Chinese hamster ovary (CHO) cells using [3H]Cl-DPDPE as radioligand |
| `CHEMBL699594` | Kappa-type opioid receptor | Homo sapiens | Stimulation | = 49.45 % | N/A | Agonistic activity against human opioid Kappa receptor transfected into Chinese hamster ovary (CHO) cells using [3H]U-69593 as radioligand |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1131901`** (PMID:10612602, DOI: `10.1016/s0960-894x(99)00608-3`, Bioorg Med Chem Lett 1999): Synthesis and opiate receptor binding properties of 17-methyl-6,7-dehydro-3,14-dihydroxy-4,5alpha-epoxy-6,7:4',5'-pyrimidin omorphinans.
  - *EuropePMC Abstract (`PMID:10612602`)*: A class of opioid receptor active derivatives of oxymorphone has been synthesized using a common enaminone intermediate. The derivatives have heterocyclic groups fused to the 6,7-positions of the morphinan system and all were synthesized in high yield. A pyrazolo derivative is an agonist for the mu and delta receptors and an antagonist for the kappa receptor.