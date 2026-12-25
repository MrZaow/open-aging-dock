<!-- task_key=pk_cmax_audit:cd38_CHEMBL4299885 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL4299885` (`CHEMBL4299885`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 145946247`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=384.45 Da, ALogP=5.788, TPSA=15.27 A^2, HBD=1, HBA=2, RotB=4, Ro5 violations=1, QED=0.6126, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity, CYP DDI & Clearance**: `CHEMBL4299885` (`CANQNTHVLCZCLU-APWZRJJASA-N`) is the exact stereoisomeric free base of dihydrochloride salt `CHEMBL4127153` (co-indexed in PubChem `CID 145946247`). ChEMBL records for `CHEMBL4127153` (`CHEMBL4118154`, `PMID:29724589`, Bioorg Med Chem Lett 2018) show rat parathyroid CaSR `IC50 = 13.1 nM` (`CHEMBL2516`, `CHEMBL4122630`), human CaSR `EC50 = 450.0 nM` (`CHEMBL1878`, `CHEMBL4122629`), severe human CYP2D6 inhibition (`85.1 %` at `0.1 uM` in `CHEMBL4122633` and `87.5 %` at `1 uM` in `CHEMBL4122632`), and extreme microsomal intrinsic clearance (HLM `CL = 171.0 mL.min-1.g-1` in `CHEMBL4122635`; RLM `CL = 370.0 mL.min-1.g-1` in `CHEMBL4122636`).
- **Safety Block Rationale**: Potent CaSR agonism (hypocalcemia/PTH suppression), severe sub-micromolar CYP2D6 DDI liability, extreme HLM clearance, and 1 Ro5 violation (`ALogP=5.788`, `TPSA=15.27 A^2`).
