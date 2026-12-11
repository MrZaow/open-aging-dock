<!-- task_key=red_team_audit:nlrp3_CHEMBL23620 | type=red_team_audit | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification
- **Compound**: `CHEMBL23620`, PubChem CID `11090400`, MW `389.46`, ALogP `2.50`, PSA `63.57`, HBD `1`, HBA `5`, RotB `1`, `0` Ro5 violations, QED `0.69`, OpenMM `STABLE_BINDER` (`RMSD 1.518 A`, `-37.99 kcal/mol`).
- **Independent ChEMBL Check (`CHEMBL1135887`)**: Confirmed exact prior claims — non-nM unit query verified `Log 1/M` values of `5.21` (M2, `6.17 uM`), `5.14` (M4, `7.24 uM`), `5.10` (M1, `7.94 uM`), and `4.45` (M3, `35.5 uM`). Zero sub-micromolar off-targets.
- **PubChem & PubMed**: `0 / 12` active PubChem assays; `0` PubMed NLRP3 hits.
- **Actionable Caveats**: Rigid pentacyclic lactam-piperidine-morpholine scaffold has **0 registered CAS numbers** in PubChem (requires custom synthesis or `sar_panel` deconstruction into simpler commercial biarylamides) and warrants a muscarinic M1/M2/M4 selectivity counter-screen if NLRP3 IC50 is micromolar.
- **Verdict**: **`CONFIRMED`** — valid, alert-free `PROMISING_NOVEL` NLRP3 hit.