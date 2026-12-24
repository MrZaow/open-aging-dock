<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL119273 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL119273` (`CHEMBL119273`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL119273`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL119273` and InChIKey `JCNGPOQBWNDDLN-HXUWFJFHSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 9975744`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 359.51`, `ALogP = 5.668`, `TPSA = 12.47 Å²`, `HBD = 0`, `HBA = 2`, `RotB = 5`, `Ro5 violations = 1`, `QED = 0.682`.
- **Structural Alerts**: `PAINS=[], BRENK=[], NIH=[]`.

### 3. Safety Block Rationale
- **Toxicophore (RDKit SMARTS verified)**: Contains an N-alkyl-4-phenyl-1,2,3,6-tetrahydropyridine moiety (MPTP-like scaffold susceptible to MAO-B bioactivation).
- **Potent Off-Target & In Vivo CNS Effects**: Rat striatal D(2) dopamine receptor (`CHEMBL339`) `IC50 = 100.0 nM` (`pChEMBL = 7.00`, `PMID:7932581`), paired with in vivo mouse exploratory locomotor inhibition (`ED50 = 5.6 mg/kg`, range 2.9–10.8 mg/kg) and `-47.0%` striatal DOPA synthesis change at `10 mg/kg` in rats (`PMID:7932581`).
- **Exposure Risk**: Low `TPSA = 12.47` and `ALogP = 5.668` (1 Ro5 violation) strongly favor BBB penetration, compounding central dopaminergic/MPTP-like neurotoxicity.

### 4. Verified ChEMBL Bioactivities
3 ChEMBL bioactivity records:
- D(2) dopamine receptor (`CHEMBL339`, Rattus norvegicus): `IC50 = 100.0 nM`, pChEMBL=7.00 [CHEMBL1127372, PMID:7932581, J Med Chem 1994]
- Mus musculus (`CHEMBL375`, Mus musculus): `ED50 = 5.6 mg.kg-1` [CHEMBL1127372, PMID:7932581, J Med Chem 1994]
- Rattus norvegicus (`CHEMBL376`, Rattus norvegicus): `Effect = -47.0 %` [CHEMBL1127372, PMID:7932581, J Med Chem 1994]
