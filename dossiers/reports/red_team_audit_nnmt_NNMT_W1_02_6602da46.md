<!-- task_key=red_team_audit:nnmt_NNMT_W1_02 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (Gemini) -->

## Red-Team Verification Summary
- Task: red_team_audit:nnmt_NNMT_W1_02 (Target: NNMT / CHEMBL2346486)
- Candidate: NNMT_W1_02 (6-chloro-2-(hydroxymethyl)-1H-indole-3-carboxamide)
- SMILES: NC(=O)c1c(CO)[nH]c2cc(Cl)ccc12
- Prior Verdict: PROMISING_NOVEL (-9.397 kcal/mol on 9GVW/9GVM + SAH, QED 0.7213, SA 2.46, 5 polar contacts, 0 PAINS/Brenk).

## Live Novelty & Analog Cross-Check
- PubChem Exact Lookup: CID = 0; ChEMBL >=70% similarity: 0 hits.
- ChEMBL >=50% Similarity (5 hits):
  - CHEMBL42415 (62.5% sim, 6-chloro-3-carbamoyl-1H-indole-2-carboxylic acid): Glutamate NMDA1 (CHEMBL330) IC50 = 810.0 nM.
  - CHEMBL285694 / CHEMBL285007 (59.5% / 52.1% sim, 2-(hydroxymethyl)indole-3-acetic acid/ester): NMDA (CHEMBL1907608) Ki > 30000.0 nM.
  - CHEMBL43307 (51.2% sim, 3-(hydroxymethyl)indole-2-carboxylic acid): NMDA1 IC50 = 9000.0 nM.

## Critical MedChem & Metabolic Red-Team Findings (Missed by PAINS/Brenk)
1. Metabolic Reversion to NMDA1 Off-Target (CHEMBL42415): The primary C2-CH2OH alcohol is prone to rapid hepatic ADH/ALDH oxidation (-CH2OH -> -CHO -> -COOH), which directly regenerates CHEMBL42415 (810 nM NMDA1 antagonist) in vivo.
2. Indole-2-Methide Electrophile / Acid Instability: Conjugation between the indole N1-H and C2-CH2OH facilitates acid-catalyzed or Phase-II (sulfate/ester) elimination to a reactive 2-methyleneindolenine (aza-ortho-quinone methide), creating gastric-acid dimerization/polymerization and covalent DNA/protein adduct (Ames/DILI) risks.
3. Intramolecular H-Bonding: The C2-CH2OH and C3-CONH2 substituents form a 6-membered intramolecular H-bond that competes with intermolecular pocket H-bonding (and scores weaker, -9.397 vs -9.644 kcal/mol for NNMT_W1_08 C2-CF3).

## Red-Team Verdict
DOWNGRADE_RISK - Although CID 0 and >=70% ChEMBL clean, C2-CH2OH risks in vivo metabolic oxidation back to CHEMBL42415 (810 nM NMDA1) and acid/Phase-II indole-2-methide electrophile formation. Prioritize C2-CF3 (NNMT_W1_08) or C2-methyl/difluoromethyl analogs before spending GPU MD compute.