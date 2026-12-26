<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL42679 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Clinical Exposure Audit: `15pgdh_CHEMBL42679` (`CHEMBL42679`)

- **Verdict**: `PK_SAFETY_BLOCK` (Target: `15pgdh`, Source phase: `Catalog`)
- **Identifiers**: ChEMBL `CHEMBL42679` (parent `CHEMBL42679`, linked IDs: `CHEMBL42679`, `max_phase=None`), PubChem CID `14570041`
- **RDKit Physicochemical Profile**: MW=395.44 Da, ALogP=3.08, TPSA=80.75 A^2, HBD=0, HBA=5, RotB=5, Ro5_violations=0, QED=0.6204, PAINS=[None], Brenk=[phthalimide], InChIKey=GYWSTFSOYNDFSY-UHFFFAOYSA-N
- **Human PK & Regulatory Status**: ClinicalTrials.gov v2 hits = `0` (CHEMBL42679:0); OpenFDA drug label hits = `0` (CHEMBL42679:status=404/total=0); EuropePMC literature search for `CHEMBL42679` = `0` clinical hits; Human `Cmax = N/A (0 human PK studies)`, `fu = N/A`, `%F = N/A`.

#### Verified ChEMBL Bioactivities & Safety/PK Evidence
- **ChEMBL Bioactivity (`CHEMBL1124533`, `PMID:2738894`)**: Potent covalent inactivator of human `Neutrophil elastase` (`CHEMBL248`, `CHEMBL705710`) with second-order inactivation rate constant `K obs / 1 = 1580.0 M-1 s-1`.
- **Structural Alerts & PK Interpretation**: Carries a reactive N-sulfonyloxysuccinimide ester warhead and triggers RDKit Brenk alert `phthalimide`. Covalent protease inactivation plus electrophilic acylating/sulfonyloxy reactivity creates severe off-target modification and systemic toxicity risk. Zero human PK, Cmax, fu, %F, or clinical trial records exist.
