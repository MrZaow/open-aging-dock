<!-- task_key=red_team_audit:nnmt_NNMT_W1_01 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (Gemini) -->

## Red-Team Verification Summary
- Task: red_team_audit:nnmt_NNMT_W1_01 (Target: NNMT / CHEMBL2346486)
- Candidate: NNMT_W1_01 (6-chloro-2-methyl-1H-indole-3-carboxamide)
- SMILES: Cc1[nH]c2cc(Cl)ccc2c1C(=O)N
- Prior Verdict: PROMISING_NOVEL (-8.832 kcal/mol on 9GVW/9GVM + SAH, QED 0.742, SA 2.09, 4 polar contacts, 0 PAINS/Brenk).

## Live Novelty & Analog Cross-Check
- PubChem Exact Lookup: CID = 0; ChEMBL >=70% similarity: 0 hits.
- ChEMBL >=50% Similarity (7 hits):
  - CHEMBL42415 (65.79% sim, 6-chloro-3-carbamoyl-1H-indole-2-carboxylic acid): Glutamate NMDA1 (CHEMBL330) IC50 = 810.0 nM.
  - CHEMBL3622732 (50.0% sim, ethyl 3-acetyl-6-chloro-1H-indole-2-carboxylate): ALOX15 (CHEMBL2903) Ki = 930.0 nM, IC50 = 2310.0 nM.
  - CHEMBL244988 (50.0% sim, arylsulfonyl-6-chloroindole-2-carboxamide): HIV-1 ED50 = 6-50 nM (driven by arylsulfonyl substituent).

## Medicinal Chemistry & Risk Assessment
1. Weaker Fragment Binding & MD Priority: At 14 heavy atoms and -8.832 kcal/mol (4 polar contacts), NNMT_W1_01 scores 0.81 kcal/mol weaker than C2-CF3 sibling NNMT_W1_08 (-9.644 kcal/mol, 6 polar contacts), meaning it is a lower-priority fragment for GPU MD and more prone to pocket unbinding.
2. Metabolic C2-Methyl Oxidation Risk: Unlike C2-CF3 (NNMT_W1_08), an electron-rich 2-methylindole is susceptible to CYP-mediated C2-methyl hydroxylation/oxidation (-CH3 -> -CH2OH -> -COOH), potentially generating CHEMBL42415 (810 nM NMDA1) as an active metabolite, alongside C3-carboxamide-adjacent indole 2,3-epoxidation.

## Red-Team Verdict
NEEDS_COUNTER_SCREEN - Clean CID 0 and >=70% ChEMBL novelty with easy synthesis (SA 2.09), but weak fragment score (-8.832 kcal/mol vs -9.644 for NNMT_W1_08) and C2-CH3 metabolic oxidation risk toward CHEMBL42415 (65.79% sim, 810 nM NMDA1) warrant human GRIN1 NMDA-glycine, ALOX15, and hepatocyte metabolite counter-screening (run GPU MD on NNMT_W1_08 first).