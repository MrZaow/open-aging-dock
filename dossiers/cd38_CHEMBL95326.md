## Identity & Docking
- Candidate: **CHEMBL95326**, CD38 consensus Vina score -10.986 kcal/mol.
- RDKit profile: MW = 386.46, cLogP = 5.22 (elevated lipophilicity), QED = 0.6675, PAINS = 0, BRENK = 0.

## Bioactivity & Literature (Live ChEMBL)
- ChEMBL records only micromolar human brain tumor cell cytotoxicity (CHEMBL1131267): T98G (CHEMBL614775) LC50 = 13000.0 nM, D283 Med (CHEMBL614476) LC50 = 17000.0 nM, A 172 (CHEMBL614512) LC50 = 20000.0 nM.
- No potent < 100 nM target reported, though cLogP = 5.22 warrants Boltz-2 pocket verification to rule out hydrophobic Vina inflation.

## Verdict
**UNCERTAIN_NEEDS_DATA** — weak micromolar cytotoxicity only, no sub-micromolar off-target flag, needs orthogonal Boltz-2 filtering and logP reduction.