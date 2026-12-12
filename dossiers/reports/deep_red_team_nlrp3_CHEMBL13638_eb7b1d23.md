<!-- task_key=deep_red_team:nlrp3_CHEMBL13638 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `nlrp3_CHEMBL13638` (`CID 11036845`)
- **Close-Analog & FTO Profile**: `1-(3-cyanophenyl)-3-[3-[(3-cyanophenyl)carbamoylamino]cyclohexyl]urea` has **zero ChEMBL neighbors >=70% Tanimoto**, zero alerts (`PAINS = []`), and only trivial single-point inactivity/low readout (`Peptidyl-prolyl cis-trans isomerase A 22% inhibition`, `CHEMBL1136731`). No MCC950 sulfonylurea overlap.
- **3D & DMPK Risk Check**: Strong NLRP3 interaction (`md_interaction_kcal = -39.95 kcal/mol`, `RMSD = 2.654 A`) bridging `ARG578_A`, `ASP662_A`, and `GLU629_A`. Main development risk for a symmetrical bis-arylurea (`4 HBD`, `TPSA = 129.84 A^2`) is **low kinetic solubility / crystal packing** and modest oral `Fa` / PAMPA permeability.
- **Counter-Screens**: Kinetic aqueous solubility (pH 7.4), PAMPA permeability, `sEH` (`EPHX2` diarylurea counter-screen!), and `THP-1` `IL-1beta` `IC50`.
- **Conclusion (`CONFIRMED`)**: Clean bis-urea NLRP3 scaffold; monitor kinetic solubility and break symmetry (`mono-urea` / `cis-trans` diastereomer) in backup SAR.