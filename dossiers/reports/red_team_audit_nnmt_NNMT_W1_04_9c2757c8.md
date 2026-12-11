<!-- task_key=red_team_audit:nnmt_NNMT_W1_04 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (Gemini) -->

## Red-Team Verification Summary
- Task: red_team_audit:nnmt_NNMT_W1_04 (Target: NNMT / CHEMBL2346486)
- Candidate: NNMT_W1_04 (6-methoxy-2-methyl-1H-indole-3-carboxamide)
- SMILES: COc1ccc2c(C(=O)N)c(C)[nH]c2c1
- Prior Verdict: PROMISING_NOVEL (-8.736 kcal/mol on 9GVW/9GVM + SAH, QED 0.7794, SA 2.03, 5 polar contacts, 0 PAINS/Brenk).

## Live Novelty & Analog Cross-Check
- PubChem Exact Lookup: CID = 0; ChEMBL >=70% similarity: 0 hits.
- ChEMBL >=50% Similarity (15 hits):
  - CHEMBL4448668 / CHEMBL4464328 (57.1% / 53.5% sim, 6-methoxyindole carboxylate esters): CCRF-CEM and RS4-11 leukemia EC50 > 100000.0 nM (non-cytotoxic).
  - CHEMBL363063 (63.6% sim, 3-(3,4,5-trimethoxybenzoyl)-6-methoxy-2-methylindole): MCF7 IC50 = 0.9 nM, Tubulin IC50 = 900.0 nM (driven by the trimethoxybenzoyl tubulin warhead absent here).
  - CHEMBL183977 (55.3% sim, 2-methyl-3-aroylindole): COX-2 (CHEMBL230) IC50 = 1090.0 nM.

## Medicinal Chemistry & Risk Assessment
1. Lower Priority Fragment Score: At -8.736 kcal/mol (15 heavy atoms, no MD run), NNMT_W1_04 scores 0.91 kcal/mol weaker than C2-CF3 sibling NNMT_W1_08 (-9.644 kcal/mol), raising unbinding risk in explicit-solvent MD.
2. Dual Metabolic Liability (6-OMe + 2-Me): Unlike 6-Cl/2-CF3 (NNMT_W1_08), an electron-rich 6-methoxy-2-methylindole is susceptible to CYP O-demethylation (forming a 6-hydroxyindole susceptible to reactive quinone-imine oxidation) as well as C2-methyl benzylic oxidation toward 2-COOH analogs and indole 2,3-epoxidation.

## Red-Team Verdict
NEEDS_COUNTER_SCREEN - Verified CID 0 and >=70% ChEMBL clean (close 6-methoxyindole esters >100 uM in CCRF-CEM/RS4-11), but weak docking (-8.736 vs -9.644 kcal/mol for NNMT_W1_08) and 6-OMe/2-Me metabolic liabilities (O-demethylation, C2 oxidation, COX-2/melatonin proximity) require hepatocyte metabolite, COX-2, and GRIN1 counter-screens; prioritize NNMT_W1_08 for GPU MD.