<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL102986 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL102986` -> `15PGDH` (`15pgdh_CHEMBL102986`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical catalog acyclic nucleoside analog (`CHEMBL102986`, PubChem `CID 44333745`, InChIKey `NDILRUMMGDBGQL-HJWRWDBZSA-N`); `max_phase=None`, `oral=False`, `parenteral=False`, `black_box_warning=0`, `withdrawn_flag=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL102986`/InChIKey. **Human dosing, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0` (unpublished)**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C23H23N3O3`)**: `MW 389.46`, `ALogP 2.35`, `TPSA 83.96 A2`, `HBD 2`, `HBA 3`, `RotB 7`, `0` Ro5 violations, `QED 0.6086`, `PAINS=[]`, `Brenk=['isolated_alkene']`.
- **ChEMBL Bioactivities (`3` records, `PMID:12941326`, 2003)**: Weak inhibition of human mitochondrial `Thymidine kinase` (`CHEMBL2883`, TK2 assay, `IC50 = 27,000.0 nM`, `pChEMBL = 4.57`) and HSV-1 TK (`IC50 = 115,000.0 nM`); human TK1 `IC50` not determined. `0` mechanisms, `0` warnings, `0` `15-PGDH` bioactivities (docking `-10.066 kcal/mol`).
- **Structural Alerts & Safety**: `0` PAINS; `1` Brenk alert (`isolated_alkene` on the cis-butenyl linker, a non-electrophilic spacer). Although prolonged mitochondrial TK2 inhibition is a theoretical class consideration, `27 uM` is weak and no potent cytotoxic/reactive alert exists.

## 3. Audit Conclusion
Zero human PK/trials (`%F`/`Cmax`/`fu` absent), zero `15-PGDH` activity, and only weak `27 uM` TK2 off-target activity establish `PK_LOW_EXPOSURE`.