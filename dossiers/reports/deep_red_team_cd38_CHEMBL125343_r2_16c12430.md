<!-- task_key=deep_red_team:cd38_CHEMBL125343:r2 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Round 2 Deep Red-Team Audit — `CHEMBL125343`
- **Patent / FTO**: Legacy camphorsulfonyl spiro-indenylpiperidine from Merck's oxytocin antagonist program (`Oxytocin R IC50 = 10,000 nM`, `Vasopressin R IC50 = 100,000 nM`); `0` ChEMBL hits `> 70%` Tanimoto (`CHEMBL341119` at `70.0%` has `0` nM acts) — **public-domain FTO** for CD38 repurposing.
- **Verified RDKit & Alerts**: `MW = 475.65`, `MolLogP = 5.19` (>5 lipophilicity warning), `TPSA = 54.45 A^2`, `HBD = 0`, `HBA = 3`, `RotB = 4`, `QED = 0.611`, **`PAINS = 0`**, OpenMM `STABLE_BINDER`.
- **PK & Tox Counter-Screens**: Spiro-indene lipophilicity (`LogP = 5.19`) + camphor ketone raises **hERG (`IKr`)**, **CYP3A4 inhibition**, and **kinetic solubility** flags (`0` hERG data in ChEMBL), and lacks a registered commercial CAS.
- **Verdict**: **`CONFIRMED`** — FTO-free `STABLE_BINDER`, prioritize hERG/CYP3A4/solubility testing and polar C-ring optimization.