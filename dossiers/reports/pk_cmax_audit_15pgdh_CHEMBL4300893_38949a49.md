<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4300893 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Clinical Exposure Audit: `15pgdh_CHEMBL4300893` (`CHEMBL4300893`)

- **Verdict**: `PK_SAFETY_BLOCK` (Target: `15pgdh`, Source phase: `Catalog`)
- **Identifiers**: ChEMBL `CHEMBL4300893` (parent `CHEMBL4300893`, linked IDs: `CHEMBL4161722`, `max_phase=None`), PubChem CID `145946961`
- **RDKit Physicochemical Profile**: MW=365.33 Da, ALogP=4.06, TPSA=21.7 A^2, HBD=0, HBA=3, RotB=3, Ro5_violations=0, QED=0.605, PAINS=[None], Brenk=[triple_bond], InChIKey=YWXHRCJCKIKCNN-UHFFFAOYSA-N
- **Human PK & Regulatory Status**: ClinicalTrials.gov v2 hits = `0` (CHEMBL4300893:0); OpenFDA drug label hits = `0` (CHEMBL4300893:status=404/total=0); EuropePMC literature search for `CHEMBL4300893` = `0` clinical hits; Human `Cmax = N/A (0 human PK studies)`, `fu = N/A`, `%F = N/A`.

#### Verified ChEMBL Bioactivities & Safety/PK Evidence
- **ChEMBL Bioactivity (under salt `CHEMBL4161722`, `CHEMBL4145474`, `PMID:29328999`)**: Potent inhibitor of *Staphylococcus aureus* Newman pigmentation (`CHEMBL352`, `IC50 = 17.9 nM`, `pChEMBL = 7.75`, `CHEMBL4146885`), developed as a CrtN diapophytoene desaturase inhibitor.
- **Structural Alerts & PK Interpretation**: Triggers RDKit Brenk alert `triple_bond` (internal propargyl amine). Potent nanomolar antimicrobial off-target activity (`17.9 nM`) poses microbiome disruption risks alongside reactive alkyne metabolism concerns. Zero human trials, Cmax, fu, or %F exist.
