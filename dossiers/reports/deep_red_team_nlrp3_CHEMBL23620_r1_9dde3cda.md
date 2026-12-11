<!-- task_key=deep_red_team:nlrp3_CHEMBL23620:r1 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Round 1 Deep Red-Team Audit — `CHEMBL23620`
- **Patent / FTO**: Disclosed in a 2002 academic publication (`CHEMBL1135887`, PMID `11881995`) — public domain composition-of-matter (**open FTO** for NLRP3 method-of-use or novel analogs). ChEMBL >=70% search returned only `CHEMBL287863` (`72.9%` Tanimoto, `0` nM activity).
- **Selectivity & Toxicity Gaps**: Verified `6.2–35.5 uM` muscarinic M1–M4 allosteric binding; `0 / 12` active PubChem assays; **no hERG or Ames data** in ChEMBL (basic tertiary amine in pentacycle warrants hERG patch-clamp & Ames screen). `0` commercial CAS vendors.
- **Verdict**: **`CONFIRMED`** — FTO-free `STABLE_BINDER` (`RMSD 1.518 A`), prioritize simpler ring-opened commercial analogs in `sar_panel` alongside hERG/M2 counter-screens.