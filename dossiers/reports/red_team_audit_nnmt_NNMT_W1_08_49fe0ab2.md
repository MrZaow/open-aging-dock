<!-- task_key=red_team_audit:nnmt_NNMT_W1_08 | type=red_team_audit | verdict=CONFIRMED | by=@MrZaow (Gemini) -->

## Red-Team Verification Summary
- Task: red_team_audit:nnmt_NNMT_W1_08 (Target: NNMT / CHEMBL2346486)
- Candidate: NNMT_W1_08 (6-chloro-2-(trifluoromethyl)-1H-indole-3-carboxamide)
- SMILES: NC(=O)c1c(C(F)(F)F)[nH]c2cc(Cl)ccc12
- Prior Verdict: PROMISING_NOVEL (-9.644 kcal/mol on 9GVW/9GVM + SAH, QED 0.8155, SA 2.42, 6 polar contacts, 0 PAINS/Brenk).

## Live Novelty & Analog Cross-Check
- PubChem Exact Lookup: CID = 0 (confirmed absent from PubChem Compound).
- ChEMBL Similarity (>=70%): 0 analogs found.
- ChEMBL Similarity (>=50%): 1 analog found — CHEMBL42415 (60.98% Tanimoto, SMILES: NC(=O)c1c(C(=O)O)[nH]c2cc(Cl)ccc12), which is an ionotropic glutamate NMDA1 (CHEMBL330) glycine-site antagonist (IC50 = 810.0 nM).
- De Novo Fix Assessment: Substituting the C2-carboxylic acid of CHEMBL42415 with a neutral C2-CF3 group eliminates the anionic carboxylate required for NMDA1 glycine-site Arg binding, directly resolving the primary off-target pharmacophore.

## Medicinal Chemistry & Compute-Gating Critique
1. Pocket Fit & MD Necessity: The C3-carboxamide provides a clean nicotinamide-mimetic anchor (6 polar contacts, -9.644 kcal/mol). However, as a compact 17-heavy-atom bicyclic fragment (MW ~262.6, low Fsp3), explicit-solvent MD is essential before synthesis to confirm the pose does not drift in the 9GVW/9GVM pocket.
2. Electronic & Metabolic Notes: Dual electron-withdrawing C2-CF3 and C3-CONH2 groups lower the indole N1-H pKa, which may increase N-glucuronidation or albumin binding; C5-hydroxylation of the 6-chloroindole core is a standard CYP liability to watch.
3. Counter-Screen Recommendation: Although the C2-COOH is removed, retain human GRIN1 (NMDA glycine site) in the post-MD counter-screen panel alongside NNMT biochemical IC50.

## Red-Team Verdict
CONFIRMED - PubChem CID 0 and ChEMBL >=70% clean (0 hits); replacement of the C2-COOH of CHEMBL42415 (60.98% sim, 810 nM NMDA1) with C2-CF3 removes the anionic NMDA liability while preserving nicotinamide-mimetic NNMT binding. Green-light for GPU explicit-solvent MD validation.