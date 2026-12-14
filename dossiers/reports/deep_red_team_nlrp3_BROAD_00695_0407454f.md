<!-- task_key=deep_red_team:nlrp3_BROAD_00695 | type=deep_red_team | verdict=PATENT_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — Bictegravir (`nlrp3_BROAD_00695`)
- **Patent / FTO**: FDA-approved in **2018** (**`BIKTARVY`**, Gilead Sciences, `CHEMBL3989866` / `CHEMBL6000266`, `CID 90311989`) with active composition-of-matter & formulation patents extending into the **mid-2030s** (`4` salt/isomer forms + `CHEMBL6066002` `80.9%` in ChEMBL).
- **Selectivity & Experimental Hurdles**: Clean `bbw=0` / `QED 0.742` chronic oral safety, **however** inhibits renal **`SLC22A2 (OCT2)` (`IC50 = 137.0 nM`)** (`>99%` PPB `Cmax,u ~ 34–137 nM`), lacks OpenMM MD (`md=None`), and uses a divalent `Mg2+`-chelating diketo-pyridotriazine core requiring cell-free `NLRP3` ATPase/`SPR` validation (`PMID 41429380` is implant foreign-body mitigation).
- **Verdict (`PATENT_BLOCK`)**: Originator NCE patent barrier (`BIKTARVY`), OCT2 block, and pending MD.