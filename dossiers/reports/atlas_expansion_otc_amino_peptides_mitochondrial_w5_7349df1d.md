<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w5 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC, vague 5 : dérivés d'acides aminés, peptides, cofacteurs mitochondriaux et acides organiques

## Méthode
Chaque candidat a été comparé (noms et synonymes) à atlas.json (147 fiches lisibles localement), backlog.json, à existing_sample, aux noms des rapports des vagues 3 et 4 (tous thèmes OTC et Rx), ainsi qu'aux listes de noms et fichiers de tâches/livrables locaux. Le fichier de tâche annonce 364 slugs ; seules les sources locales ont pu être comparées, donc un doublon dans un slug non lisible reste possible. Chaque PMID a été trouvé par esearch, confirmé par esummary, puis son résumé a été lu par efetch (environ 20 requêtes PubMed).

## Candidats (en anglais, tels que lus dans les résumés)
- **L-Arginine (oral amino acid, standalone)** (PMID 16047027) : In a randomized trial of 29 community-dwelling adults aged 60 or older, 15 g/day arginine for 4 weeks after pneumococcal vaccination was compared with vaccine alone; neutrophil chemotaxis, NK cytotoxicity and IgG against one antigen were higher in the arginine group, while phagocytosis and complement did not differ. Small, unblinded design.
- **L-Tryptophan (oral amino acid, serotonin precursor)** (PMID 24845181) : In a randomized placebo-controlled study of 118 adults (5-HTTLPR S/S and L/L carriers, high or low neuroticism), 7 days of tryptophan reduced stress-induced cortisol only in S/S carriers and prevented a stress-induced appetite rise only in S/S carriers with high neuroticism; short-term, young-adult stress model.
- **N-Acetylcysteine (NAC, standalone cysteine prodrug)** (PMID 40421021) : In an 8-week randomized trial of older adults with vitamin D deficiency, 600 mg/day NAC added to 1000 IU vitamin D lowered p16 expression in PBMCs versus vitamin D 1000 IU alone; serum IL-6, CRP and NLR did not differ between groups. Surrogate senescence markers only; related to but distinct from the GlyNAC entry (NAC alone, not glycine combination).
- **Magnesium Orotate** (PMID 39242786) : In a double-blind trial of 120 adults with major depressive disorder, an 8-week combination of probiotics, magnesium orotate and coenzyme Q10 lowered the frequency of a major depressive episode versus placebo at 8 weeks, with symptom differences at 4 weeks but not at 8 or 16 weeks. Multi-ingredient product funded by its manufacturer, so the effect of magnesium orotate alone is not isolated.
- **Potassium Citrate (alkalinizing organic acid salt)** (PMID 23162100) : In a 24-month randomized, double-blind, placebo-controlled trial of 201 healthy adults over 65, potassium citrate 60 mEq/day on top of calcium and vitamin D raised lumbar spine bone mineral density by 1.7% net of placebo and improved HR-pQCT trabecular indices; fracture effect only predicted by FRAX. Potassium load matters for kidney disease or potassium-sparing drugs.
- **Lunasin (soy peptide, lunasin-enriched soy extract)** (PMID 30955400) : In a triple-blind placebo-controlled crossover trial of 31 adults (mean age 61), 335 mg/day lunasin-enriched soy extract for 8 weeks produced no significant change in lipids, glucose, insulin resistance, blood pressure or BMI; authors suggest higher doses or longer trials. A null human result for a bioactive peptide.
- **DMAE Pyroglutamate (dimethylaminoethanol pyroglutamate)** (PMID 19756528) : In a clinical study of healthy young men given IV scopolamine to induce a memory deficit, DMAE pyroglutamate improved Buschke memory scores and slightly improved choice reaction time; the paper also includes rat experiments. Acute pharmacological model, no data in older or cognitively impaired people.
- **L-Lysine (oral amino acid, standalone)** (PMID 28103616) : In a double-blind crossover placebo-controlled study of 20 healthy volunteers, L-lysine 4.95 g/day did not change basal aldosterone or responses to posture, tetracosactide or a low-sodium diet, but reduced the metoclopramide-induced aldosterone surge, consistent with 5-HT4 receptor antagonism. Mechanistic physiology study, not a clinical-outcome trial.

## Limites
- Les essais sont petits, courts, parfois mécanistiques ou sur critères intermédiaires ; aucune conclusion d'efficacité n'est tirée.
- Magnésium orotate : l'essai porte sur une association multi-ingrédients financée par le fabricant. NAC : essai en association avec la vitamine D ; chevauchement partiel avec la fiche GlyNAC (NAC seule ici). Lunasine : résultat nul.
- Pistes écartées : méthylène bleu (usage médical/chirurgical, pas OTC), sardine Val-Tyr (aucun essai humain trouvé), leucine isolée (chevauche BCAA/HMB/whey).
- Aucune posologie personnelle n'est recommandée ; les doses citées sont celles des essais. Les compléments à fort apport en potassium ou en acides aminés exigent un avis médical en cas de maladie rénale ou de traitement chronique.

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "L-Arginine (oral amino acid, standalone)",
   "pmid": "16047027",
   "rationale": "In a randomized trial of 29 community-dwelling adults aged 60 or older, 15 g/day arginine for 4 weeks after pneumococcal vaccination was compared with vaccine alone; neutrophil chemotaxis, NK cytotoxicity and IgG against one antigen were higher in the arginine group, while phagocytosis and complement did not differ. Small, unblinded design."
  },
  {
   "name": "L-Tryptophan (oral amino acid, serotonin precursor)",
   "pmid": "24845181",
   "rationale": "In a randomized placebo-controlled study of 118 adults (5-HTTLPR S/S and L/L carriers, high or low neuroticism), 7 days of tryptophan reduced stress-induced cortisol only in S/S carriers and prevented a stress-induced appetite rise only in S/S carriers with high neuroticism; short-term, young-adult stress model."
  },
  {
   "name": "N-Acetylcysteine (NAC, standalone cysteine prodrug)",
   "pmid": "40421021",
   "rationale": "In an 8-week randomized trial of older adults with vitamin D deficiency, 600 mg/day NAC added to 1000 IU vitamin D lowered p16 expression in PBMCs versus vitamin D 1000 IU alone; serum IL-6, CRP and NLR did not differ between groups. Surrogate senescence markers only; related to but distinct from the GlyNAC entry (NAC alone, not glycine combination)."
  },
  {
   "name": "Magnesium Orotate",
   "pmid": "39242786",
   "rationale": "In a double-blind trial of 120 adults with major depressive disorder, an 8-week combination of probiotics, magnesium orotate and coenzyme Q10 lowered the frequency of a major depressive episode versus placebo at 8 weeks, with symptom differences at 4 weeks but not at 8 or 16 weeks. Multi-ingredient product funded by its manufacturer, so the effect of magnesium orotate alone is not isolated."
  },
  {
   "name": "Potassium Citrate (alkalinizing organic acid salt)",
   "pmid": "23162100",
   "rationale": "In a 24-month randomized, double-blind, placebo-controlled trial of 201 healthy adults over 65, potassium citrate 60 mEq/day on top of calcium and vitamin D raised lumbar spine bone mineral density by 1.7% net of placebo and improved HR-pQCT trabecular indices; fracture effect only predicted by FRAX. Potassium load matters for kidney disease or potassium-sparing drugs."
  },
  {
   "name": "Lunasin (soy peptide, lunasin-enriched soy extract)",
   "pmid": "30955400",
   "rationale": "In a triple-blind placebo-controlled crossover trial of 31 adults (mean age 61), 335 mg/day lunasin-enriched soy extract for 8 weeks produced no significant change in lipids, glucose, insulin resistance, blood pressure or BMI; authors suggest higher doses or longer trials. A null human result for a bioactive peptide."
  },
  {
   "name": "DMAE Pyroglutamate (dimethylaminoethanol pyroglutamate)",
   "pmid": "19756528",
   "rationale": "In a clinical study of healthy young men given IV scopolamine to induce a memory deficit, DMAE pyroglutamate improved Buschke memory scores and slightly improved choice reaction time; the paper also includes rat experiments. Acute pharmacological model, no data in older or cognitively impaired people."
  },
  {
   "name": "L-Lysine (oral amino acid, standalone)",
   "pmid": "28103616",
   "rationale": "In a double-blind crossover placebo-controlled study of 20 healthy volunteers, L-lysine 4.95 g/day did not change basal aldosterone or responses to posture, tetracosactide or a low-sodium diet, but reduced the metoclopramide-induced aldosterone surge, consistent with 5-HT4 receptor antagonism. Mechanistic physiology study, not a clinical-outcome trial."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.