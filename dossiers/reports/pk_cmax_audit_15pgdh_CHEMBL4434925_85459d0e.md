<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4434925 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Clinical Exposure Audit: `15pgdh_CHEMBL4434925` (`CHEMBL4434925`)

- **Verdict**: `PK_SAFETY_BLOCK` (Target: `15pgdh`, Source phase: `Catalog`)
- **Identifiers**: ChEMBL `CHEMBL4434925` (parent `CHEMBL4434925`, linked IDs: `CHEMBL4434925`, `max_phase=None`), PubChem CID `135298578`
- **RDKit Physicochemical Profile**: MW=360.37 Da, ALogP=2.71, TPSA=88.41 A^2, HBD=2, HBA=4, RotB=5, Ro5_violations=0, QED=0.6849, PAINS=[None], Brenk=[Oxygen-nitrogen_single_bond], InChIKey=FPYNCLRKRCOLLR-UHFFFAOYSA-N
- **Human PK & Regulatory Status**: ClinicalTrials.gov v2 hits = `0` (CHEMBL4434925:0); OpenFDA drug label hits = `0` (CHEMBL4434925:status=404/total=0); EuropePMC literature search for `CHEMBL4434925` = `0` clinical hits; Human `Cmax = N/A (0 human PK studies)`, `fu = N/A`, `%F = N/A`.

#### Verified ChEMBL Bioactivities & Safety/PK Evidence
- **ChEMBL Bioactivity (`CHEMBL4402574` / `PMID:32118427`, `CHEMBL5728088`)**: Potent inhibitor of human `Histone acetyltransferase KAT6A` (`CHEMBL3774298`, `IC50 = 140.0 nM`, `pChEMBL = 6.85`, `CHEMBL4404752`) and MOZ (`CHEMBL612545`, `IC50 = 144.0 nM`, `pChEMBL = 6.84`, `CHEMBL5735998`), developed as a senescence-inducing anticancer acylsulfonohydrazide.
- **Structural Alerts & PK Interpretation**: Triggers RDKit Brenk alert `Oxygen-nitrogen_single_bond` (acylsulfonohydrazide motif plus furan ring). Potent epigenetic KAT6A inhibition inducing cellular senescence creates severe chronic safety risks. Zero human PK, Cmax, fu, or %F exist.
