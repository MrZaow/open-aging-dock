<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01802 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: FIPI -> 15-PGDH (`15pgdh_BROAD_01802`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical halopemide-derived chemical probe (`5-fluoro-2-indolyl des-chlorohalopemide`; `max_phase=null`; `0` CT.gov trials; OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dose, oral `%F`, plasma `Cmax`, `t1/2`, or human `fu` data** exist in EuropePMC, ChEMBL, or CT.gov. In preclinical mice (`3 mg/kg` arterial thrombosis / MCAO ischemic stroke model, `PMID:23868933`; `PMID:27851813`), systemic `FIPI` reduced infarct volume and thrombus formation without prolonging tail bleeding time, indicating functional CNS/vascular exposure in rodents, though quantitative `%F`, `Cmax`, and brain-to-plasma ratios were not reported in retrieved abstracts (`MW 421.48`, `ALogP 3.02`, `PSA 85.92 A^2`, `HBD 3`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL398567`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.46`, `0` hERG records.
- **Targets vs. 15-PGDH**: Ultra-potent **dual phospholipase D inhibitor** targeting human **`PLD1` (`CHEMBL2536`, `IC50 = 1.0 nM` in Calu-1 cells, `9.5 nM` biochemical; rat `PLD1 = 33 nM`)** and **`PLD2` (`CHEMBL2734`, `IC50 = 17.0–20.0 nM` biochemical, `300 nM` HEK293; `PMID:19064628`, `PMID:25532944`)**. Zero experimental `15-PGDH` bioactivity (`6` potent ChEMBL records); docking `-10.845 kcal/mol` (`MD=None`).
- **Safety / Cytotoxicity**: ChEMBL records **HepG2 cytotoxicity (`IC50 = 6,400 nM` [`6.4 uM`], CellTiter-Glo)**. Sub-nanomolar/low-nanomolar dual `PLD1/2` blockade suppresses phosphatidic acid signaling, neutrophil ROS/NETosis (`PMID:41194921`), macrophage/neutrophil chemotaxis (`PMID:19064628`), and actin cytoskeleton reorganization.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Absence of human PK (`Cmax`/`%F`/`fu`), `1.0–17 nM` dual `PLD1/2` saturation, and `6.4 uM` HepG2 cytotoxicity with unvalidated `15-PGDH` potency establish `PK_LOW_EXPOSURE`.