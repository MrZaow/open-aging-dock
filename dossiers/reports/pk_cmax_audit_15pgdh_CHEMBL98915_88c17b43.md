<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL98915 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL98915` -> `15PGDH` (`15pgdh_CHEMBL98915`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical acrylamide/cinnamamide KCNQ2 opener analog (`CHEMBL98915`, PubChem `CID 10109384`, InChIKey `HEGKZKAFNJXIBL-SDIVKGMOSA-N`, `PMID:15139767`, 2004); `max_phase=None`, `oral=False`, `parenteral=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL98915`/InChIKey. **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0` (unpublished)**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C23H28N2O2`)**: `MW 364.49`, `ALogP 4.19`, `TPSA 41.57 A2`, `HBD 1`, `HBA 3`, `RotB 5`, `0` Ro5 violations, `QED 0.8090`, `PAINS=[]`, `Brenk=['Michael_acceptor_1']`.
- **ChEMBL Bioactivities (`1` record, `PMID:15139767`)**: Opens cloned mouse `KCNQ2` (`CHEMBL2985`) voltage-gated potassium channels in *Xenopus* oocytes (`138.0%` of control current at `10 uM`). `0` mechanisms, `0` warnings, `0` `15-PGDH` bioactivities (docking `-10.053 kcal/mol`).
- **Structural Alerts & Safety Blockers**: RDKit triggers **`Brenk: Michael_acceptor_1`** on the alpha,beta-unsaturated acrylamide warhead (covalent thiol reactivity risk), alongside voltage-gated K+ channel modulation (`KCNQ2`) and zero human PK/toxicology.

## 3. Audit Conclusion
Reactive `Michael_acceptor_1` electrophilic acrylamide alert, `KCNQ2` ion-channel modulation, and zero human PK/safety data establish `PK_SAFETY_BLOCK`.