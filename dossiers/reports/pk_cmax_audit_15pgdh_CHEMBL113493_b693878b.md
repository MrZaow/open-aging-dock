<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL113493 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL113493` -> `15PGDH` (`15pgdh_CHEMBL113493`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical catalog N-phenyl-N'-(1-phenylcyclohexylmethyl)urea (`CHEMBL113493`, PubChem `CID 14977497`, InChIKey `CUOCKBGSYPICBK-UHFFFAOYSA-N`); `max_phase=None`, `oral=False`, `parenteral=False`, `black_box_warning=0`, `withdrawn_flag=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL113493`/InChIKey. **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0` (unpublished)**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C21H26N2O`)**: `MW 322.45`, `ALogP 5.02`, `TPSA 41.13 A2`, `HBD 2`, `HBA 1`, `RotB 4`, `1` Ro5 violations, `QED 0.8152`, `PAINS=[]`, `Brenk=[]`.
- **ChEMBL Bioactivities (`1` record, `PMID:8230120`, 1993)**: Weak inhibition of rabbit intestinal microsome `Acyl-CoA:cholesterol acyltransferase` (`CHEMBL6141`, `IC50 = 4,500.0 nM`, `pChEMBL = 5.35`). `0` mechanisms, `0` warnings, `0` `15-PGDH` bioactivities (docking `-10.065 kcal/mol`).
- **Structural Alerts & Safety**: `0` PAINS and `0` Brenk alerts in RDKit; borderline high lipophilicity (`ALogP 5.02`, `1` Ro5 violation) risks low aqueous solubility and high PPB.

## 3. Audit Conclusion
Zero human PK (`Cmax`/`fu`/`%F`), zero clinical trials, high lipophilicity (`ALogP 5.02`, `1` Ro5), and zero `15-PGDH` bioactivity support `PK_LOW_EXPOSURE`.