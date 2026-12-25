<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318513 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL3318513` -> `15PGDH` (`15pgdh_CHEMBL3318513`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical 3-hydroxy-2-mercaptocyclohex-2-enone screening analog (`CHEMBL3318513`, PubChem `CID 118708962`, InChIKey `JARCILOJWCANAG-UHFFFAOYSA-N`, `PMID:25037916`, 2014); `max_phase=None`, `oral=False`, `parenteral=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL3318513`/InChIKey. (Note: rat oral `F = 45%` in `PMID:25037916` belongs to an optimized active LDHA analog, not `CHEMBL3318513`.) **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0`**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C20H20O3S`)**: `MW 340.44`, `ALogP 4.84`, `TPSA 46.53 A2`, `HBD 1`, `HBA 4`, `RotB 5`, `0` Ro5 violations, `QED 0.8454`, `PAINS=[]`, `Brenk=[]`.
- **ChEMBL Bioactivities (`1` record, `PMID:25037916`)**: Confirmed inactive on human `L-lactate dehydrogenase A` (`CHEMBL4835`, `IC50 > 100,000.0 nM`). `0` mechanisms, `0` warnings, `0` `15-PGDH` bioactivities (docking `-10.041 kcal/mol`).
- **Structural Alerts & Caveats**: `0` PAINS and `0` Brenk alerts in RDKit, and no ChEMBL/literature cytotoxic or hERG alert. Qualitative medicinal-chemistry caveat: the 2-(benzylthio)cyclohexene-1,3-dione enol moiety may chelate or exchange thiols, though uncharacterized experimentally.

## 3. Audit Conclusion
Zero human PK/trials (`%F`/`Cmax`/`fu` absent), zero verified PAINS/Brenk/ChEMBL toxicity alerts, and confirmed `LDHA` inactivity (`>100 uM`) dictate `PK_LOW_EXPOSURE`.