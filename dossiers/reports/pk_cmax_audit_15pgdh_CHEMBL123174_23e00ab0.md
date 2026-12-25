<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123174 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL123174` -> `15PGDH` (`15pgdh_CHEMBL123174`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical catalog 1-naphthol (`CHEMBL123174`, PubChem `CID 20453515`, InChIKey `MDDGEZSQYXIDJA-UHFFFAOYSA-N`), a 6-methoxy analog in the DuP 654 topical series (`PMID:2104936`, 1990); `max_phase=None`, `oral=False`, `parenteral=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL123174`/InChIKey. (Note: `PMID:2104936` cites topical antipsoriatic clinical entry for unsubstituted DuP 654, not this 6-methoxy analog.) **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0`**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C18H16O2`)**: `MW 264.32`, `ALogP 4.14`, `TPSA 29.46 A2`, `HBD 1`, `HBA 2`, `RotB 3`, `0` Ro5 violations, `QED 0.7699`, `PAINS=[]`, `Brenk=[]`.
- **ChEMBL Bioactivities (`3` records, `PMID:2104936`)**: Inhibits rat RBL-1 `5-lipoxygenase` (`CHEMBL312`, `IC50 = 1,900.0 nM`, `pChEMBL = 5.72`) and suppresses mouse arachidonic acid ear edema (`76.0%` at `100 ug/ear` topical). `0` mechanisms, `0` warnings, `0` `15-PGDH` bioactivities (docking `-10.064 kcal/mol`).
- **Structural Alerts & Safety**: `0` PAINS and `0` Brenk alerts in RDKit; micromolar `5-LOX` inhibition confounds eicosanoid signaling alongside `15-PGDH` and low `TPSA (29.46 A2)` suggests low solubility/nonspecific binding.

## 3. Audit Conclusion
Complete absence of human PK (`%F`/`Cmax`/`fu`), zero clinical trials for this analog, topical series focus, and zero `15-PGDH` data confirm `PK_LOW_EXPOSURE`.