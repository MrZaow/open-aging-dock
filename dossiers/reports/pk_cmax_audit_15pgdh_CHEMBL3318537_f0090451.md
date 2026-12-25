<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318537 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL3318537` -> `15PGDH` (`15pgdh_CHEMBL3318537`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical 3-hydroxy-2-mercaptocyclohex-2-enone screening analog (`CHEMBL3318537`, PubChem `CID 118708986`, InChIKey `LPKIIEBKNBOEBC-UHFFFAOYSA-N`, `PMID:25037916`, 2014); `max_phase=None`, `oral=False`, `parenteral=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL3318537`/InChIKey. (Note: rat oral `F = 45%` in `PMID:25037916` was reported for an optimized active LDHA analog, not `CHEMBL3318537`.) **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0`**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C20H18N2O2S`)**: `MW 350.44`, `ALogP 4.88`, `TPSA 65.98 A2`, `HBD 2`, `HBA 4`, `RotB 3`, `0` Ro5 violations, `QED 0.7064`, `PAINS=[]`, `Brenk=[]`.
- **ChEMBL Bioactivities (`1` record, `PMID:25037916`)**: Inactive on human `L-lactate dehydrogenase A` (`CHEMBL4835`, `IC50 > 100,000.0 nM`). `0` mechanisms, `0` warnings, `0` `15-PGDH` bioactivities (docking `-10.051 kcal/mol`).
- **Structural Alerts & Caveats**: `0` PAINS and `0` Brenk alerts in RDKit, and no ChEMBL/literature cytotoxic or hERG alert. Qualitative medicinal-chemistry caveat: the 2-mercaptobenzimidazole-linked enol-dione could undergo thiol exchange or chelation, though unverified experimentally.

## 3. Audit Conclusion
Zero human PK/trials (`%F`/`Cmax`/`fu` absent), zero verified PAINS/Brenk/ChEMBL toxicity alerts, and inactivity on `LDHA` (`>100 uM`) dictate `PK_LOW_EXPOSURE`.