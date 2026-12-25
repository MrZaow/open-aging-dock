<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL102214 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL102214` -> `15PGDH` (`15pgdh_CHEMBL102214`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical catalog imidazopyridine thiazolidine-2,4-dione (`CHEMBL102214`, PubChem `CID 10760592`, InChIKey `HUUBJTGKPUQLQG-UHFFFAOYSA-N`); `max_phase=None`, `oral=False`, `parenteral=False`, `black_box_warning=0`, `withdrawn_flag=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL102214`/InChIKey. **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0` (unpublished)**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C17H14N4O3S`)**: `MW 354.39`, `ALogP 2.65`, `TPSA 86.11 A2`, `HBD 1`, `HBA 6`, `RotB 4`, `0` Ro5 violations, `QED 0.7751`, `PAINS=[]`, `Brenk=['thioester']`.
- **ChEMBL Bioactivities (`3` records, `PMID:10956213`, 2000)**: Rosiglitazone analog tested in mouse `3T3-L1` cells (`CHEMBL614510`, adipogenesis stimulation `EC = 1.35 uM` equivalent to `0.2 ug/mL` troglitazone) and diabetic KK mouse blood glucose (`Decrease = -7.0%` at `18 h`, `3.6%` at `21 h`). `0` mechanisms, `0` warnings, `0` `15-PGDH` bioactivities (docking `-10.065 kcal/mol`).
- **Structural Alerts & Safety Blockers**: RDKit flags **`Brenk: thioester`** on the thiazolidine-2,4-dione (`SC(=O)NC(=O)`) heterocycle, combined with glitazone-class adipogenic/PPAR-pathway pharmacology (`1.35 uM`) and zero human PK/safety characterization.

## 3. Audit Conclusion
RDKit reactive/toxic `thioester` Brenk alert on the TZD ring, `1.35 uM` adipogenic off-target pharmacology, and zero human PK/safety data trigger `PK_SAFETY_BLOCK`.