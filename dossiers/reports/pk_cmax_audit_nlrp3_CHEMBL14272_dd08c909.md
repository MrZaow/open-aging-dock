<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL14272 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL14272` (`CHEMBL14272`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL14272`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Reactive hydrazone structural alerts combined with potent systemic IV pharmacological activity (and >130x oral exposure loss) block chronic NLRP3 dosing. RDKit flags two Brenk alerts (`imine_1`, `Oxygen-nitrogen_single_bond`) on the 2-naphthylhydrazone moiety. In `PMID:6876080` (`CHEMBL1122265`), `CHEMBL14272` shows potent intravenous antiallergic activity in rat passive cutaneous anaphylaxis (`CHEMBL781422`, IV ID50 = 0.77 umol/kg) alongside minimal oral activity (`CHEMBL781424`, PO ID50 > 100.0 umol/kg), indicating both reactive/metabolic liability and poor oral exposure; 0 human PK/Cmax/fu/%F exist.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 44269419 | **InChIKey**: `VGWIHPOVZVOUDY-UHFFFAOYSA-N`
- **MW**: 362.39 Da | **ALogP**: 3.27 | **TPSA**: 96.58 A^2
- **HBD / HBA / RotB**: 2 / 5 / 3
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.6972
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = imine_1, Oxygen-nitrogen_single_bond

### 3. Verified ChEMBL Bioactivities & ADMET Records (2 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL781422` | Rattus norvegicus | Rattus norvegicus | ID50 | = 0.77 umol.kg-1 | N/A | Antiallergic activity in rat reaginic passive cutaneous anaphylaxis (PCA) test upon intravenous administration |
| `CHEMBL781424` | Rattus norvegicus | Rattus norvegicus | ID50 | > 100.0 umol.kg-1 | N/A | Antiallergic activity in rat reaginic passive cutaneous anaphylaxis (PCA) test upon peroral administration |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1122265`** (PMID:6876080, DOI: `10.1021/jm00362a008`, J Med Chem 1983): Nitrogen bridgehead compounds. 33. New antiallergic 4H-pyrido[1,2-a]pyrimidin-4-ones. 2.
  - *EuropePMC Abstract (`PMID:6876080`)*: A series of 9-hydrazono-4H-pyrido[1,2-a]pyrimidin-4-ones was prepared. The compounds were evaluated in the rat passive cutaneous anaphylaxis test for antiallergic activity. Structure-activity relationship studies revealed that the presence of a monosubstituted hydrazone moiety in position 9 and an unsubstituted 2-position are necessary for the intravenous activity.