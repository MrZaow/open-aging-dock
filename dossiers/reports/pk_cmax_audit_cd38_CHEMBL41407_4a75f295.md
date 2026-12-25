<!-- task_key=pk_cmax_audit:cd38_CHEMBL41407 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL41407` (`CHEMBL41407`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 13500663`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=427.41 Da, ALogP=2.636, TPSA=82.85 A^2, HBD=1, HBA=4, RotB=3, Ro5 violations=0, QED=0.695, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Antimicrobial Potency**: ChEMBL (`CHEMBL1122831`, `PMID:3934382`, J Med Chem 1985; PubChem `CID 13500663`) records broad-spectrum antibacterial activity: *S. aureus* `MIC = 0.2 ug.mL-1` (ATCC 6538P & CMX 686B, `CHEMBL352`, `AID 207550`/`AID 207573`), *S. epidermidis* `0.78 ug.mL-1` (`CHEMBL353`, `AID 206205`), *S. pyogenes* `1.56 ug.mL-1` (`CHEMBL356`), *E. coli* `1.56 ug.mL-1` (`CHEMBL354`, `AID 70800`), *K. pneumoniae* `1.56 ug.mL-1` (`CHEMBL350`, `AID 95882`), *E. faecium* & *K. aerogenes* `3.1 ug.mL-1`, and *P. aeruginosa* & *Acinetobacter* `12.5 ug.mL-1`.
- **Safety Block Rationale**: Potent systemic fluoroquinolone antibacterial activity causes microbiome disruption, AMR pressure, and fluoroquinolone class toxicities.
