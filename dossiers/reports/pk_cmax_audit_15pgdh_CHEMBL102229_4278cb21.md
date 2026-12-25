<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL102229 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL102229` -> `15PGDH` (`15pgdh_CHEMBL102229`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical catalog imidazo[1,2-a]pyridine thiazolidine-2,4-dione (`CHEMBL102229`, PubChem `CID 10689398`, InChIKey `FMGLGZIWOLPVID-UHFFFAOYSA-N`, `PMID:10956213`, 2000); `max_phase=None`, `oral=False`, `parenteral=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL102229`/InChIKey. **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0` (unpublished)**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C18H15N3O3S`)**: `MW 353.40`, `ALogP 2.81`, `TPSA 72.70 A2`, `HBD 1`, `HBA 5`, `RotB 5`, `0` Ro5 violations, `QED 0.7635`, `PAINS=[]`, `Brenk=['thioester']`.
- **ChEMBL Bioactivities (`3` records, `PMID:10956213`)**: Rosiglitazone analog tested in mouse `3T3-L1` cells (`CHEMBL614510`, adipogenesis `EC = 5.09 uM`) and KK mouse blood glucose (`5.9%` at `18 h`, `12.7%` at `21 h`). `0` mechanisms, `0` warnings, `0` `15-PGDH` bioactivities (docking `-10.046 kcal/mol`).
- **Structural Alerts & Safety Blockers**: RDKit flags **`Brenk: thioester`** on the thiazolidine-2,4-dione ring (`SC(=O)NC(=O)`), combined with glitazone-class adipogenic pharmacology (`5.09 uM`) and zero human PK/toxicology.

## 3. Audit Conclusion
RDKit reactive/toxic `thioester` Brenk alert on the TZD ring, adipogenic glitazone pharmacology (`5.09 uM`), and zero human PK/safety data warrant `PK_SAFETY_BLOCK`.