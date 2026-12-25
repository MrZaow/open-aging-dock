<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL125696 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Executive Verdict & Human PK Availability
- **Candidate**: `nlrp3_CHEMBL125696` (`CHEMBL125696`) | **Target**: `nlrp3` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status**: ChEMBL `max_phase` = `None`, `pref_name` = `None`, `first_approval` = `None`, Mechanisms = 0, Indications = 0.
- **ClinicalTrials.gov v2**: 0 studies found for `CHEMBL125696`.
- **OpenFDA Drug Labels**: 0 matching records.
- **Human PK Parameters**: 0 human trials; 0 human Cmax, fu (unbound fraction), t1/2, or human oral bioavailability (%F) data available.
- **Safety Block Rationale**: Potent low-nanomolar tachykinin NK2 off-target antagonism blocks chronic NLRP3 dosing. `CHEMBL125696` exhibits Ki = 1.585 nM (pChEMBL = 8.80) at the Substance-K / tachykinin NK2 receptor (`CHEMBL812073`, rat colon binding assay in `PMID:7562907`), >60-fold more potent than the 100 nM off-target threshold. In `PMID:7562907`, this spiropiperidine series displays potent in vivo IV/PO NK2 antagonism affecting airway and smooth-muscle physiology; 0 human PK/Cmax/fu/%F data exist.

### 2. RDKit Physicochemical & Structural Alert Audit
- **PubChem CID**: 10477484 | **InChIKey**: `YXRDCARZTWGGBD-UHFFFAOYSA-N`
- **MW**: 425.48 Da | **ALogP**: 4.48 | **TPSA**: 48.57 A^2
- **HBD / HBA / RotB**: 1 / 3 / 5
- **Lipinski Ro5 Violations**: 0 | **QED**: 0.656
- **RDKit Structural Alerts**: PAINS = None (0 alerts); Brenk = None (0 alerts)

### 3. Verified ChEMBL Bioactivities & ADMET Records (1 records)
| Assay ID | Target | Organism | Type | Value | pChEMBL | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL812073` | Substance-K receptor | Rattus norvegicus | Ki | = 1.585 nM | 8.80 | Binding affinity against tachykinin receptor 2 from rat colon. |

### 4. Verified Source Literature (ChEMBL Documents & EuropePMC)
- **`CHEMBL1128556`** (PMID:7562907, DOI: `10.1021/jm00019a006`, J Med Chem 1995): New spiropiperidines as potent and selective non-peptide tachykinin NK2 receptor antagonists.
  - *EuropePMC Abstract (`PMID:7562907`)*: The synthesis of a series of 2-(5-fluoro-1H-indol-3-yl)ethyl spiropiperidines is described together with their tachykinin NK2 receptor affinities measured in a rat colon binding assay. Equivalent NK2 receptor binding affinity was observed for the spirooxazolidinone 3-benzyl-8-[2-(5-fluoro-1H-indol-3-yl)ethyl]-1-oxa-3,8-diazaspiro[4.5] decan-2-one (3a), the imidazolidinone 3-benzyl-8-[2-(5-fluoro-1H-indol-3-yl)ethyl]-1,3,8-triazaspiro[4.5 ] decan-2-one (3s), and the pyrrolidinone 2-benzyl-8-[2-(5-fluoro-1H-indol-3-yl)ethyl]-2,8-diazaspiro[4.5...