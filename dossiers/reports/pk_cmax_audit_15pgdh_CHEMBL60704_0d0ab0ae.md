<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL60704 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL60704 (CHEMBL60704)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:6053927)**: MW=333.31 Da, ALogP=4.56, TPSA=46.17 A^2, HBD=1, HBA=2, RotB=4, Ro5_violations=0, QED=0.6584, Alerts=[BRENK:Michael_acceptor_1]; PubChem XLogP=3.8.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `HeLa` (`Homo sapiens`) antimitotic/cytotoxicity assay: `ED = 25.0 ug/mL` (doc `CHEMBL1124841`, `PMID:2362275`).
- **PK Reachability & Exposure Assessment**: Zero human clinical trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Lipophilic Ro5-compliant profile (ALogP 4.56, TPSA 46.17 A^2) with reactive enone liability likely causing rapid thiol conjugation and poor metabolic stability.
- **Safety Block Rationale**: RDKit flags `BRENK:Michael_acceptor_1` on this antimitotic chalcone series (`PMID:2362275`) with verified human HeLa cytotoxicity (`ED = 25.0 ug/mL`), posing covalent electrophilic reactivity and tubulin/antimitotic toxicity unsuitable for chronic dosing.
- **Verified Literature**: PMID:2362275