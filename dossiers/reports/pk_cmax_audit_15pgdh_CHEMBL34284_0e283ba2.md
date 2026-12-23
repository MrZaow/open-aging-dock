<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL34284 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL34284 (CHEMBL34284)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 44281128 (synonyms: CHEMBL34284); EuropePMC (`"CHEMBL34284" OR "RCBWGPNOHDHXHM-UHFFFAOYSA-N"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical naphthalenylmethoxy-phenyl oxoalkanoic acid with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=349.39 Da, ALogP=3.62, TPSA=75.63 A^2, HBD=2, HBA=3, RotB=7, FormalCharge=0, Ro5_violations=0, QED=0.683
- **Formula / InChIKey:** `C21H19NO4` | `RCBWGPNOHDHXHM-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 1 (Long aliphatic chain [MLSMR])
- **ADME implications:** Ro5-compliant (`0` violations; `MW=349.39`, `ALogP=3.62`, `TPSA=75.63 A^2`, `RotB=7`, `QED=0.683`). Only ChEMBL MLSMR `Long aliphatic chain` alert (`0` RDKit PAINS/Brenk); carboxylic acid ionization favors peripheral restriction, while 7 rotatable bonds and a benzylic-naphthyl ether may increase CYP/UGT clearance.

#### 3. Verified ChEMBL Bioactivities & Literature
- Polyunsaturated fatty acid 5-lipoxygenase (`CHEMBL312`, Rattus norvegicus): Inhibition < 50.0 % [`CHEMBL620840`; `CHEMBL1123502`, PMID:3090264] — In vitro inhibition of rat polymorphonuclear leukocyte (PMN) 5-Lipoxygenase at 10 uM
- Cysteinyl leukotriene receptor (`CHEMBL2094254`, Homo sapiens): Inhibition = 10.0 % [`CHEMBL879327`; `CHEMBL1123502`, PMID:3090264] — In vivo inhibition of LTD4-induced bronchospasm in guinea pig at dose of 50 mg/kg
- **Synthesis & Risk Summary:** Source paper `CHEMBL1123502` (`PMID:3090264`, *J Med Chem* 1986) reports `<50%` inhibition of rat PMN 5-lipoxygenase at 10 uM and only `10%` in vivo inhibition of LTD4-induced bronchospasm in guinea pig at 50 mg/kg, indicating minimal in vivo potency/exposure.