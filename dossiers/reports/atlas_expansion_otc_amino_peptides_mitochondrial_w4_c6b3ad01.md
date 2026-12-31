<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w4 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC, vague 4 : dérivés d'acides aminés, peptides, cofacteurs mitochondriaux et acides organiques

## Méthode
Chaque candidat a été comparé à atlas.json (147 fiches lisibles localement), backlog.json, à la liste existing_sample de la tâche, aux listes de noms des vagues précédentes et aux fichiers de tâches/livrables existants, avec recherche des variantes de nom. Le fichier de tâche annonce 313 slugs au total ; je n'ai pu comparer qu'aux sources locales citées, donc un doublon dans un slug non lisible reste possible. Chaque PMID a été trouvé par esearch, confirmé par esummary, puis son résumé lu par efetch. Recherches PubMed : environ 25 requêtes.

## Candidats (en anglais, tels que lus dans les résumés)
- **Guanidinoacetic acid (GAA, creatine precursor)** (PMID 42669527) : In an 8-week randomized, double-blind exploratory pilot trial of 25 adults aged 65 or older, 2.0 g/day GAA was compared with an equimolar dose of creatine monohydrate; handgrip strength rose within the GAA group, with wide confidence intervals and authors calling the findings preliminary.
- **Agmatine sulfate** (PMID 32102167) : An open-label case series (NCT01524666) of 11 completers with painful small fiber neuropathy took 2.67 g/day agmatine sulfate for 2 months and reported lower scores on a neuropathic pain questionnaire; there was no control group and one author holds a related patent.
- **Riboflavin (vitamin B2, mitochondrial flavin cofactor)** (PMID 35973668) : In a randomized, placebo-controlled trial of healthy volunteers (placebo n=34, 50 mg/day n=32, 100 mg/day n=33), riboflavin did not change serum free thiols, a marker of systemic redox status.
- **L-Carnitine L-Tartrate (LCLT)** (PMID 18545197) : In a randomized, double-blind crossover study of 9 resistance-trained men, 2 g/day LCLT for 23 days lowered muscle oxygenation during exercise and attenuated plasma malondialdehyde compared with placebo.
- **Glycine (free amino acid, standalone)** (PMID 10587285) : In a double-blind randomized crossover study of healthy students and middle-aged men, Bioglycin improved episodic memory retrieval compared with placebo and did not affect focused or divided attention.
- **Sodium Pyruvate** (PMID 35249338) : In a double-blind crossover trial of 14 male soccer players, one week of sodium pyruvate raised sprint power output and blood pH and bicarbonate compared with maltodextrin placebo.
- **Medium-Chain Triglyceride (MCT) Oil** (PMID 35310527) : In a 6-month randomized, double-blind, placebo-controlled crossover study of 20 people with Alzheimer's disease taking up to 42 g/day, 80% remained stable or improved on cognitive scores; the sample was small.
- **Natural Eggshell Membrane (NEM)** (PMID 19340512) : In a randomized, double-blind, placebo-controlled trial of 67 patients with knee osteoarthritis, 500 mg/day NEM for 8 weeks reduced WOMAC pain and stiffness subscores versus placebo, without significant change in function or overall score.
- **Malic Acid with Magnesium (Super Malic)** (PMID 8587088) : In a randomized, double-blind crossover pilot of 24 fibromyalgia patients, malic acid 200 mg plus magnesium 50 mg per tablet showed no clear effect in the fixed low-dose blinded phase, with pain reductions only in the open-label dose-escalation phase.

## Limites
- Les essais retenus sont petits (9 à 67 participants), parfois ouverts ou de courte durée ; aucune conclusion d'efficacité n'est tirée.
- Agmatine : étude sans groupe contrôle, avec conflit d'intérêts déclaré. Riboflavine : résultat nul sur le critère redox.
- Malate/magnésium : le volet en aveugle n'a pas montré d'effet net.
- Pistes écartées faute de PMID d'essai humain lu : lysine, hydrolysat de sardine (Val-Tyr), lunasine, TUDCA.
- Aucune posologie personnelle n'est recommandée ; les doses citées sont celles des essais.

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Guanidinoacetic acid (GAA, creatine precursor)",
   "pmid": "42669527",
   "rationale": "In an 8-week randomized, double-blind exploratory pilot trial of 25 adults aged 65 or older, 2.0 g/day GAA was compared with an equimolar dose of creatine monohydrate; handgrip strength rose within the GAA group, with wide confidence intervals and authors calling the findings preliminary."
  },
  {
   "name": "Agmatine sulfate",
   "pmid": "32102167",
   "rationale": "An open-label case series (NCT01524666) of 11 completers with painful small fiber neuropathy took 2.67 g/day agmatine sulfate for 2 months and reported lower scores on a neuropathic pain questionnaire; there was no control group and one author holds a related patent."
  },
  {
   "name": "Riboflavin (vitamin B2, mitochondrial flavin cofactor)",
   "pmid": "35973668",
   "rationale": "In a randomized, placebo-controlled trial of healthy volunteers (placebo n=34, 50 mg/day n=32, 100 mg/day n=33), riboflavin did not change serum free thiols, a marker of systemic redox status."
  },
  {
   "name": "L-Carnitine L-Tartrate (LCLT)",
   "pmid": "18545197",
   "rationale": "In a randomized, double-blind crossover study of 9 resistance-trained men, 2 g/day LCLT for 23 days lowered muscle oxygenation during exercise and attenuated plasma malondialdehyde compared with placebo."
  },
  {
   "name": "Glycine (free amino acid, standalone)",
   "pmid": "10587285",
   "rationale": "In a double-blind randomized crossover study of healthy students and middle-aged men, Bioglycin improved episodic memory retrieval compared with placebo and did not affect focused or divided attention."
  },
  {
   "name": "Sodium Pyruvate",
   "pmid": "35249338",
   "rationale": "In a double-blind crossover trial of 14 male soccer players, one week of sodium pyruvate raised sprint power output and blood pH and bicarbonate compared with maltodextrin placebo."
  },
  {
   "name": "Medium-Chain Triglyceride (MCT) Oil",
   "pmid": "35310527",
   "rationale": "In a 6-month randomized, double-blind, placebo-controlled crossover study of 20 people with Alzheimer's disease taking up to 42 g/day, 80% remained stable or improved on cognitive scores; the sample was small."
  },
  {
   "name": "Natural Eggshell Membrane (NEM)",
   "pmid": "19340512",
   "rationale": "In a randomized, double-blind, placebo-controlled trial of 67 patients with knee osteoarthritis, 500 mg/day NEM for 8 weeks reduced WOMAC pain and stiffness subscores versus placebo, without significant change in function or overall score."
  },
  {
   "name": "Malic Acid with Magnesium (Super Malic)",
   "pmid": "8587088",
   "rationale": "In a randomized, double-blind crossover pilot of 24 fibromyalgia patients, malic acid 200 mg plus magnesium 50 mg per tablet showed no clear effect in the fixed low-dose blinded phase, with pain reductions only in the open-label dose-escalation phase."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.