<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL117767 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL117767` -> `15PGDH` (`15pgdh_CHEMBL117767`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical N-alkylated 5-methylisatin (`CHEMBL117767`, PubChem `CID 10471660`, InChIKey `IIWBQXFVMVWJRZ-UHFFFAOYSA-N`, `PMID:14505663`, 2003); `max_phase=None`, `oral=False`, `parenteral=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL117767`/InChIKey. **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0` (unpublished)**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C22H17NO2`)**: `MW 327.38`, `ALogP 4.39`, `TPSA 37.38 A2`, `HBD 0`, `HBA 2`, `RotB 3`, `0` Ro5 violations, `QED 0.6691`, `PAINS=[]`, `Brenk=['diketo_group']`.
- **ChEMBL Bioactivities (`3` records, `PMID:14505663`)**: Inhibits cysteine proteases `Cruzipain` (`CHEMBL3563`, `IC50 = 2,800.0 nM`, `pChEMBL = 5.55`) and `Falcipain 2` (`CHEMBL5800`, `IC50 = 9,200.0 nM`, `pChEMBL = 5.04`), with `Rhodesain` `IC50 >> 10,000.0 nM`. `0` `15-PGDH` bioactivities (docking `-10.049 kcal/mol`).
- **Structural Alerts & Safety Blockers**: RDKit flags **`Brenk: diketo_group`** on the electrophilic isatin C-3 carbonyl, which reacts covalently/reversibly with catalytic cysteine thiols (non-selective nucleophilic adduct liability), alongside `0` human PK/safety data.

## 3. Audit Conclusion
Electrophilic `diketo_group` Brenk alert, confirmed cysteine-protease reactivity (`Cruzipain 2.8 uM`), and zero human PK/safety data trigger `PK_SAFETY_BLOCK`.