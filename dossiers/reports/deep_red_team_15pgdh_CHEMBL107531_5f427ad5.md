<!-- task_key=deep_red_team:15pgdh_CHEMBL107531 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `15pgdh_CHEMBL107531`
- **FTO & Scaffold Whitespace**: Live ChEMBL similarity down to `55%` finds only its defined `S`-enantiomer (`CHEMBL305347` `100%`) and nearest chromane scaffold-hop (`CHEMBL300579` `69.1%`), with **zero non-isomeric analogs `>=70%`** (`PubChem CID 10063698`).
- **Selectivity & Drug-Likeness**: Benchmark **`QED = 0.8769`**, `-11.154 kcal/mol`, **`1.135 A` OpenMM MD** (`NAD301_A`/`ASN95_A`/`GLN148_A`), `ALogP = 4.10`, `PSA = 64.92 A^2`, `Ro5 = 0`, `0` alerts, with vascular/cardiac screens only active at `1.3–9.4 mM` (`>1,000x` inert margin).
- **Verdict (`CONFIRMED`)**: Prime neutral urea `15-PGDH` lead; test chiral separation (`R`/`S`) + `sEH` urea counter-screen.