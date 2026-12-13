<!-- task_key=synthesis_dossier:15pgdh_CHEMBL17809 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

### Synthesis & Assay Dossier: `15pgdh_CHEMBL17809` (`CID 14548131`)
- **IUPAC**: `1,1,1-trifluoro-N-[3-(quinolin-3-ylmethoxy)phenyl]methanesulfonamide`
- **Retrosynthesis (2-3 steps)**:
  1. **Etherification & Reduction**: React `3-nitrophenol` + `3-(chloromethyl)quinoline` (`K2CO3`, `DMF`, 60 C), then reduce nitro (`Fe/NH4Cl`, `EtOH/H2O`, or commercial `3-(quinolin-3-ylmethoxy)aniline`, ~75% 2 steps).
  2. **Triflation**: Cool aniline + `Et3N` (1.5 eq) in `CH2Cl2` to `-78 -> 0 C` and add `trifluoromethanesulfonic anhydride` (`Tf2O`, 1.05 eq) slowly (avoiding bis-triflation; ~70%).
- **Assay & Safety Counter-Screen**: Human `15-PGDH` (`PGE2/NAD+`, `SW033291` control) + `HepG2` Galactose/Glucose ATP viability (`EC50 > 50 uM` gate for acidic triflamide protonophore check).