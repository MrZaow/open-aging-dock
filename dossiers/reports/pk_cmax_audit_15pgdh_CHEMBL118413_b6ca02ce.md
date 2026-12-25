<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL118413 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL118413` -> `15PGDH` (`15pgdh_CHEMBL118413`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical catalog substituted phenylpropanoic acid (`CHEMBL118413`, PubChem `CID 10199828`, InChIKey `OPNLJSCRNOGSIM-UHFFFAOYSA-N`); `max_phase=None`, `oral=False`, `parenteral=False`, `black_box_warning=0`, `withdrawn_flag=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL118413`/InChIKey (source medicinal-chemistry papers `PMID:11738577`, 2002, and `PMID:12904063`, 2003, report SAR only). **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0`**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C19H18F3NO4`)**: `MW 381.35`, `ALogP 3.66`, `TPSA 75.63 A2`, `HBD 2`, `HBA 3`, `RotB 7`, `0` Ro5 violations, `QED 0.7676`, `PAINS=[]`, `Brenk=[]`.
- **ChEMBL Bioactivities (`5` records)**: Selective micromolar agonist of human `PPARalpha` (`CHEMBL239`, `EC50 = 1,300.0 nM`, `pChEMBL = 5.89` across two transactivation assays), inactive on human `PPARgamma` (`CHEMBL235`, inactive at `10 uM`) and `PPARdelta` (`CHEMBL3979`). `0` mechanisms, `0` warnings, `0` `15-PGDH` bioactivities (docking `-10.066 kcal/mol`).
- **Structural Alerts & Safety**: `0` PAINS and `0` Brenk alerts in RDKit; no potent cytotoxicity, hERG, or reactive electrophile alert.

## 3. Audit Conclusion
Favorable drug-like descriptors (`MW 381.35`, `ALogP 3.66`, `TPSA 75.63 A2`, `QED 0.7676`, `0` alerts), but zero human PK/trials (`%F`/`Cmax`/`fu` missing) and unverified `15-PGDH` potency result in `PK_LOW_EXPOSURE`.