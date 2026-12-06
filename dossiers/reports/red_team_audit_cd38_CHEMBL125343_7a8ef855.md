<!-- task_key=red_team_audit:cd38_CHEMBL125343 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini) -->

# Red-Team Audit: cd38_CHEMBL125343 (CHEMBL125343)

## 1. Challenge Summary & Verdict
- **Prior verdict**: `PROMISING_NOVEL`
- **Red-team verdict**: `NEEDS_COUNTER_SCREEN`
- **Core findings**: Live ChEMBL (`/molecule/CHEMBL125343.json`, `/activity.json`), PubChem (`CID 44351048`), and PubMed (`PMID 1331449`) confirm that `CHEMBL125343` was inactive against rat oxytocin receptor (`IC50 > 10,000 nM`) and rat vasopressin V1/V2 receptors (`IC50 > 100,000 nM`) and showed `0/7` active PubChem bioassays. However, red-team inspection identifies three material risks omitted from the prior summary:
  1. **Lipophilicity & Ro5 violation**: `MW = 475.65`, `alogp = 5.19` (`num_ro5_violations = 1`), `PSA = 54.45 A^2`, `HBD = 0`.
  2. **Structural alerts**: 2 MLSMR alerts (`Ketone` on the camphor bicyclic ketone and `Hetero_hetero` on the sulfonamide).
  3. **Chemotype & data gap**: Only 3 rat GPCR binding records exist in ChEMBL (all from 1992, `PMID 1331449`), and a closely related sulfonyl spiro-indene-piperidine (`CHEMBL125406`) binds human/rat OT receptor at `3.0 uM` (with a `1.0 uM` cousin in `PMID 20550119`). Furthermore, `chirality = -1` and `MD RMSD = 2.584 A` (borderline relative to `<2.5 A`).

## 2. Verified Live Evidence
- **ChEMBL Molecule (`CHEMBL125343`)**: `MW 475.65`, `alogp 5.19`, `PSA 54.45`, `HBD 0`, `HBA 3`, `RTB 4`, `QED 0.61`, `Ro5 violations 1`.
- **ChEMBL Activities (`total=3`)**:
  - `CHEMBL3996` (Rat Oxytocin receptor): `IC50 > 10,000 nM` (`CHEMBL1125325`, `PMID 1331449`).
  - `CHEMBL2096622` (Rat Vasopressin V1/V2): `IC50 > 100,000 nM` (`CHEMBL1125325`, `PMID 1331449`).
- **>=70% ChEMBL Cousins**: `CHEMBL341119` (similarity `70.0%`, also `IC50 > 10,000 nM` on OT/AVP in `PMID 1331449`).
- **PubChem (`CID 44351048`)**: `0/7` active assays.

## 3. Recommended Counter-Screens
1. Recombinant human CD38 NADase/cyclase enzymatic `IC50`.
2. Human Oxytocin / V1a / V2 functional panel and `hERG` / CYP3A4 liability check (given `aLogP = 5.19`, `HBD = 0`).
3. Confirm stereochemical assignment of the camphor bridgehead and aqueous stability.