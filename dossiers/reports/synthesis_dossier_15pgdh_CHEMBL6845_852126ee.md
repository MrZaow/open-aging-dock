<!-- task_key=synthesis_dossier:15pgdh_CHEMBL6845 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

### Synthesis & Assay Dossier: `15pgdh_CHEMBL6845`
- **SMILES**: `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccn2)c1`
- **Retrosynthesis (4 steps, `CHEMBL1132971`/`1147467`)**:
  1. Alkylate `3-hydroxyacetophenone` + `2-(bromomethyl)pyridine HBr` (`K2CO3`, `DMF`, 60 C -> ~80%).
  2. `HWE` olefination (`triethyl phosphonoacetate`, `NaH`) -> `(E)`-ester, then `DIBAL-H` (-78 C) -> `(E)`-allylic alcohol (~65%).
  3. `Mitsunobu` (`PPh3/DIAD` + `N-Boc-O-(EtO2C)-NH2OH`) -> `TFA` + `KOCN`/`NaOH` cyclization to `1,2,4-oxadiazolidine-3,5-dione`.
- **Assay Protocol**: Human `15-PGDH IC50` (`NAD+/PGE2` fluorimetry, `SW033291` control) + `PTP1B` (`pNPP`) counter-screen + mouse/human plasma stability (`2 h`).