<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w5 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion Rx - cardiovasculaire / métabolique (vague 5)

**Verdict : EXPANSION_READY** - 10 génériques Rx hors brevet, avec essais cliniques humains, absents de atlas.json et backlog.json.

## Méthode
- Recherche de chaque nom (et de ses synonymes de marque ou DCI : Crestor, Zocor, Diovan, Starlix, Diamicron, Lopid, torasémide, etc.) dans atlas.json, backlog.json, les propositions des vagues w3/w4/w5 (champ report_md, tous thèmes) et les noms des audits Rx déjà envoyés : aucune occurrence pour les 10 noms retenus.
- 17 requêtes PubMed (esearch, esummary, efetch) ; le résumé de chaque PMID a été lu et le sujet vérifié ; aucun signalement de rétractation n'a été relevé dans les notices lues.
- Écartés car déjà présents dans le corpus : chlorthalidone, indapamide, amlodipine, losartan, telmisartan, métoprolol, ézétimibe, pioglitazone, sitagliptine, etc.

## Candidats
- **Rosuvastatin** (PMID 18997196) : JUPITER (PubMed abstract): 17,802 apparently healthy adults with LDL-C <130 mg/dL and hsCRP >=2.0 mg/L were randomized to rosuvastatin or placebo; trial stopped early (median 1.9 y); primary endpoint rates 0.77 vs 1.36 per 100 person-years. Off-patent statin, absent from atlas/backlog.
- **Pravastatin** (PMID 16049200) : PROSPER MRI substudy (391 people aged 70-82): pravastatin did not change the decline in cerebral blood flow or brain volume loss over ~33 months; useful null result in an ageing population. Off-patent statin, absent from atlas/backlog.
- **Enalapril** (PMID 2057034) : SOLVD treatment trial: 2,569 patients with heart failure and LVEF <=0.35 randomized to enalapril or placebo; mortality 35.2% vs 39.7% (risk reduction 16%, P=0.0036) over ~41 months. Generic ACE inhibitor not yet in the atlas.
- **Bisoprolol** (PMID 10023943) : CIBIS-II: double-blind placebo-controlled trial in 2,647 NYHA III-IV heart failure patients with LVEF <=35%, stopped early for a mortality benefit on bisoprolol (per abstract). Generic beta1-selective blocker absent from atlas/backlog.
- **Torsemide** (PMID 37212600) : TRANSFORM-HF secondary analysis: 2,859 patients hospitalized for heart failure randomized (open-label, pragmatic) to torsemide or furosemide; compared symptoms and quality of life (KCCQ). Generic loop diuretic, absent from atlas/backlog.
- **Valsartan** (PMID 20228403) : NAVIGATOR: 9,306 people with impaired glucose tolerance and CV disease or risk factors, 2x2 factorial, valsartan vs placebo on top of lifestyle changes; outcomes = incident diabetes and CV events over median 5 y. Generic ARB, absent from atlas/backlog.
- **Nateglinide** (PMID 20228402) : NAVIGATOR (nateglinide arm): same 9,306 participants with impaired glucose tolerance randomized to nateglinide or placebo; coprimary outcomes diabetes incidence and CV events over median 5 y. Generic glinide, absent from atlas/backlog.
- **Gliclazide (modified release)** (PMID 18539916) : ADVANCE: 11,140 people with type 2 diabetes; intensive control built on gliclazide MR (HbA1c 6.5% vs 7.3%) cut combined major macro/microvascular events (18.1% vs 20.0%, HR 0.90). Note: tests a strategy, not gliclazide alone. Absent from atlas/backlog.
- **Gemfibrozil** (PMID 19376321) : Retrospective ECG analysis of the randomized VA-HIT trial (2,130 participants with coronary disease) asking whether gemfibrozil prevents or delays atrial fibrillation; secondary analysis, not the main trial. Fibrate absent from atlas/backlog.
- **Midodrine** (PMID 27372462) : Phase 4 double-blind, placebo-controlled, randomized crossover tilt-table study in adults with severe symptomatic orthostatic hypotension (19 treated), testing time to syncopal symptoms on midodrine vs placebo. Small study. Absent from atlas/backlog.

## Réserves
- Plusieurs PMID sont des analyses secondaires ou des sous-études (gemfibrozil, pravastatin, torsemide, midodrine) : à qualifier ainsi dans une fiche.
- Valsartan et nateglinide proviennent du même essai NAVIGATOR (deux publications distinctes).
- Seuls les résumés PubMed ont été lus, pas les textes complets. Aucune recommandation de dose ou de prise personnelle : toute décision relève du médecin.
- Il s'agit d'un avis d'IA sans relecture médicale ; il ne remplace pas l'avis d'un médecin.

```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Rosuvastatin",
   "pmid": "18997196",
   "rationale": "JUPITER (PubMed abstract): 17,802 apparently healthy adults with LDL-C <130 mg/dL and hsCRP >=2.0 mg/L were randomized to rosuvastatin or placebo; trial stopped early (median 1.9 y); primary endpoint rates 0.77 vs 1.36 per 100 person-years. Off-patent statin, absent from atlas/backlog."
  },
  {
   "name": "Pravastatin",
   "pmid": "16049200",
   "rationale": "PROSPER MRI substudy (391 people aged 70-82): pravastatin did not change the decline in cerebral blood flow or brain volume loss over ~33 months; useful null result in an ageing population. Off-patent statin, absent from atlas/backlog."
  },
  {
   "name": "Enalapril",
   "pmid": "2057034",
   "rationale": "SOLVD treatment trial: 2,569 patients with heart failure and LVEF <=0.35 randomized to enalapril or placebo; mortality 35.2% vs 39.7% (risk reduction 16%, P=0.0036) over ~41 months. Generic ACE inhibitor not yet in the atlas."
  },
  {
   "name": "Bisoprolol",
   "pmid": "10023943",
   "rationale": "CIBIS-II: double-blind placebo-controlled trial in 2,647 NYHA III-IV heart failure patients with LVEF <=35%, stopped early for a mortality benefit on bisoprolol (per abstract). Generic beta1-selective blocker absent from atlas/backlog."
  },
  {
   "name": "Torsemide",
   "pmid": "37212600",
   "rationale": "TRANSFORM-HF secondary analysis: 2,859 patients hospitalized for heart failure randomized (open-label, pragmatic) to torsemide or furosemide; compared symptoms and quality of life (KCCQ). Generic loop diuretic, absent from atlas/backlog."
  },
  {
   "name": "Valsartan",
   "pmid": "20228403",
   "rationale": "NAVIGATOR: 9,306 people with impaired glucose tolerance and CV disease or risk factors, 2x2 factorial, valsartan vs placebo on top of lifestyle changes; outcomes = incident diabetes and CV events over median 5 y. Generic ARB, absent from atlas/backlog."
  },
  {
   "name": "Nateglinide",
   "pmid": "20228402",
   "rationale": "NAVIGATOR (nateglinide arm): same 9,306 participants with impaired glucose tolerance randomized to nateglinide or placebo; coprimary outcomes diabetes incidence and CV events over median 5 y. Generic glinide, absent from atlas/backlog."
  },
  {
   "name": "Gliclazide (modified release)",
   "pmid": "18539916",
   "rationale": "ADVANCE: 11,140 people with type 2 diabetes; intensive control built on gliclazide MR (HbA1c 6.5% vs 7.3%) cut combined major macro/microvascular events (18.1% vs 20.0%, HR 0.90). Note: tests a strategy, not gliclazide alone. Absent from atlas/backlog."
  },
  {
   "name": "Gemfibrozil",
   "pmid": "19376321",
   "rationale": "Retrospective ECG analysis of the randomized VA-HIT trial (2,130 participants with coronary disease) asking whether gemfibrozil prevents or delays atrial fibrillation; secondary analysis, not the main trial. Fibrate absent from atlas/backlog."
  },
  {
   "name": "Midodrine",
   "pmid": "27372462",
   "rationale": "Phase 4 double-blind, placebo-controlled, randomized crossover tilt-table study in adults with severe symptomatic orthostatic hypotension (19 treated), testing time to syncopal symptoms on midodrine vs placebo. Small study. Absent from atlas/backlog."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.