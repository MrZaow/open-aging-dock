<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL125343 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL125343` -> `NLRP3` (`nlrp3_CHEMBL125343`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical catalog camphorsulfonamide spiro-indenepiperidine (`CHEMBL125343`, PubChem `CID 44351048`, InChIKey `ZMZIELBWSYWKMY-OLVCOQPYSA-N`); `max_phase=None`, `oral=False`, `parenteral=False`, `black_box_warning=0`, `withdrawn_flag=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL125343`/InChIKey (source document `PMID:1331449`, 1992, describes the L-366,509 analog series without human PK for `CHEMBL125343`). **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0` (unavailable)**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C29H33NO3S`)**: `MW 475.65`, `ALogP 5.19`, `TPSA 54.45 A2`, `HBD 0`, `HBA 3`, `RotB 4`, `1` Ro5 violations, `QED 0.6115`, `PAINS=[]`, `Brenk=[]`.
- **ChEMBL Bioactivities (`3` records, `PMID:1331449`)**: Inactive on rat `Oxytocin receptor` (`CHEMBL3996`, `IC50 > 10,000.0 nM`) and rat `Vasopressin receptor` V1/V2 (`CHEMBL2096622`, `IC50 > 100,000.0 nM`). `0` mechanisms, `0` warnings, and `0` `NLRP3` bioactivities (docking `-10.069 kcal/mol`).
- **Structural Alerts & Safety**: `0` PAINS and `0` Brenk alerts in RDKit. High lipophilicity (`ALogP 5.19`, `1` Ro5 violation, `HBD 0`) favors poor aqueous solubility and high nonspecific PPB.

## 3. Audit Conclusion
Zero human PK (`Cmax`/`fu`/`%F`), zero clinical trials, high lipophilicity (`ALogP 5.19`, `1` Ro5), and zero `NLRP3` data dictate `PK_LOW_EXPOSURE`.