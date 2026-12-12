<!-- task_key=deep_red_team:nlrp3_CHEMBL18045 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `nlrp3_CHEMBL18045` (`CID 14548122`)
- **Close-Analog & FTO Profile**: `O=C1CS(=O)(=O)Nc2cc(OCc3ccc4ccccc4n3)ccc21` (`2,2-dioxo-7-(quinolin-2-ylmethoxy)-1H-2lambda6,1-benzothiazin-4-one`) has **zero ChEMBL neighbors >=70% Tanimoto**, avoiding modern CRID3/MCC950 sulfonylurea IP. Legacy `CHEMBL1124479` (1990s leukotriene program) reports only single-point `Cysteinyl leukotriene receptor 78% inhibition` and `62%` guinea pig readout without sub-uM `IC50`.
- **3D & DMPK Profile**: Tight OpenMM pose (`RMSD = 1.243 A`, `-26.87 kcal/mol`) touching `ARG578_A`, `GLN624_A`, `GLU629_A`, and `PHE575_A`; `MW 354.39`, `ALogP 2.75`, `TPSA 85.36 A^2`, `0` Ro5 violations.
- **Counter-Screens**: Confirm `THP-1` NLRP3 `IL-1beta IC50`, recombinant `CysLT1` antagonism, `hERG`, and active methylene (`-CO-CH2-SO2-`) enolization/oxidative stability in hepatocytes.
- **Conclusion (`CONFIRMED`)**: Clean non-sulfonylurea NLRP3 scaffold ready for wet-lab profiling.