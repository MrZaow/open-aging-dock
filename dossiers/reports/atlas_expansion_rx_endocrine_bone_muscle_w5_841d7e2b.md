<!-- task_key=atlas_expansion:rx:endocrine_bone_muscle:w5 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion Rx - endocrinien, os, muscle (vague 5)

Neuf candidats génériques Rx hors brevet proposés. Aucun ne figure dans atlas.json, backlog.json, existing_sample, les noms des vagues 3 et 4 (rapports envoyés, thèmes OTC et Rx) ni dans les audits Rx déjà envoyés (_ENVOIS.md). Recherche par nom et synonymes (ex. salbutamol/albuterol). J'ai lu le résumé PubMed de chacun des PMID cités.

## Candidats

- **Minodronate** (PMID 35658325) : Randomized double-blind placebo-controlled trial (262 postmenopausal Chinese women, 48 weeks): lumbar BMD change 3.52% vs 2.00% on placebo (p<0.05); vertebral fractures not significantly different (1 vs 3). Oral bisphosphonate, generic in Japan/China; absent from atlas, backlog and prior waves (alendronate, risedronate, ibandronate, etidronate already covered).
- **Stanozolol** (PMID 6341772) : Double-blind 29-month study (23 treated, 23 control postmenopausal osteoporotic women): total body calcium +4.4% vs unchanged in controls (p<0.03), but no regional bone-mass difference and 76% had liver-enzyme elevations or other side effects. Old anabolic steroid with a clear hepatic-safety signal; evidence is dated and small.
- **Oxymetholone** (PMID 21084036) : Double-blind placebo-controlled 6-month RCT in 24 CAPD patients receiving erythropoietin: higher hematocrit/hemoglobin and increased lean body mass and weight vs placebo. Oral anabolic-androgenic steroid; small trial, dialysis population, not generalizable to healthy older adults.
- **Salbutamol (albuterol)** (PMID 42274909) : Double-blind RCT, 30 healthy trained men, 11 weeks of resistance training: lean mass +1.8 kg more than placebo (95% CI 0.5-3.1) with supratherapeutic oral dosing, but reduced muscle oxidative capacity and echocardiographic wall thickening. Useful mainly as a muscle-anabolic and safety-signal entry for a beta2-agonist; young men, not sarcopenia.
- **Medroxyprogesterone acetate (depot)** (PMID 27789350) : 48-week randomized trial in 34 adolescents on 3 depot doses: dose-related lumbar spine BMD loss (3.1% and 4.0% at the two higher doses), none at the lowest dose. Entry is mainly a bone-safety profile of a hormone-modulating generic; small sample.
- **Desmopressin** (PMID 31397969) : Two phase 3 randomized double-blind placebo-controlled trials (342 men, 190 women, Japan, 12 weeks): fewer nocturnal voids in men (-1.21 at the higher tested strength, p<0.0001), not significant in women; hyponatremia caution in older men noted by the authors. Vasopressin analogue; endocrine-adjacent (nocturnal polyuria).
- **Metyrapone** (PMID 23983967) : Review of cortisol-synthesis inhibition in treatment-resistant depression summarizing a double-blind placebo-controlled augmentation trial (3-week add-on, MADRS improvement vs placebo). PMID is a narrative review, not the primary trial: the weakest entry here, hormone-modulating (HPA axis) but outside bone/muscle.
- **Deflazacort** (PMID 42954866) : Comparative 30-month analysis in boys with Duchenne muscular dystrophy using matched FOR-DMD data: deflazacort showed motor-function slopes not significantly different from vamorolone or prednisone, but height z-score fell (-0.928) and vertebral fractures were a concern. Non-randomized comparison; glucocorticoid with muscle and bone relevance.
- **Methyltestosterone (with esterified estrogens)** (PMID 16037752) : Randomized double-blind 8-week trial, 102 surgically menopausal women: esterified estrogens plus methyltestosterone vs estrogens alone, primary sexual-desire endpoint not significant, some secondary endpoints favored the combination, free testosterone roughly doubled and SHBG fell below one third. Combination product; androgen-modulating evidence.

## Limites

- Le PMID de la metyrapone est une revue narrative, pas l'essai primaire.
- Le PMID du stanozolol date de 1983 (petit effectif, effets hépatiques fréquents) ; l'oxymétholone provient d'un essai de 24 dialysés.
- Salbutamol : l'essai porte sur des doses supra-thérapeutiques chez de jeunes hommes (alerte de sécurité, pas une indication de sarcopénie).
- Deflazacort : comparaison non randomisée. Le résumé du PMID du minodronate a été lu en anglais, l'article est en chinois.
- Je n'ai pas vérifié le statut exact de brevet par pays (mémoire, non vérifié) ; plusieurs de ces molécules sont surtout génériques au Japon, en Chine ou en Europe.
- Ceci ne contient aucune recommandation de dose ni de prise personnelle : toute décision relève d'une discussion avec un médecin.

## Bloc de candidats

```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Minodronate",
   "pmid": "35658325",
   "rationale": "Randomized double-blind placebo-controlled trial (262 postmenopausal Chinese women, 48 weeks): lumbar BMD change 3.52% vs 2.00% on placebo (p<0.05); vertebral fractures not significantly different (1 vs 3). Oral bisphosphonate, generic in Japan/China; absent from atlas, backlog and prior waves (alendronate, risedronate, ibandronate, etidronate already covered)."
  },
  {
   "name": "Stanozolol",
   "pmid": "6341772",
   "rationale": "Double-blind 29-month study (23 treated, 23 control postmenopausal osteoporotic women): total body calcium +4.4% vs unchanged in controls (p<0.03), but no regional bone-mass difference and 76% had liver-enzyme elevations or other side effects. Old anabolic steroid with a clear hepatic-safety signal; evidence is dated and small."
  },
  {
   "name": "Oxymetholone",
   "pmid": "21084036",
   "rationale": "Double-blind placebo-controlled 6-month RCT in 24 CAPD patients receiving erythropoietin: higher hematocrit/hemoglobin and increased lean body mass and weight vs placebo. Oral anabolic-androgenic steroid; small trial, dialysis population, not generalizable to healthy older adults."
  },
  {
   "name": "Salbutamol (albuterol)",
   "pmid": "42274909",
   "rationale": "Double-blind RCT, 30 healthy trained men, 11 weeks of resistance training: lean mass +1.8 kg more than placebo (95% CI 0.5-3.1) with supratherapeutic oral dosing, but reduced muscle oxidative capacity and echocardiographic wall thickening. Useful mainly as a muscle-anabolic and safety-signal entry for a beta2-agonist; young men, not sarcopenia."
  },
  {
   "name": "Medroxyprogesterone acetate (depot)",
   "pmid": "27789350",
   "rationale": "48-week randomized trial in 34 adolescents on 3 depot doses: dose-related lumbar spine BMD loss (3.1% and 4.0% at the two higher doses), none at the lowest dose. Entry is mainly a bone-safety profile of a hormone-modulating generic; small sample."
  },
  {
   "name": "Desmopressin",
   "pmid": "31397969",
   "rationale": "Two phase 3 randomized double-blind placebo-controlled trials (342 men, 190 women, Japan, 12 weeks): fewer nocturnal voids in men (-1.21 at the higher tested strength, p<0.0001), not significant in women; hyponatremia caution in older men noted by the authors. Vasopressin analogue; endocrine-adjacent (nocturnal polyuria)."
  },
  {
   "name": "Metyrapone",
   "pmid": "23983967",
   "rationale": "Review of cortisol-synthesis inhibition in treatment-resistant depression summarizing a double-blind placebo-controlled augmentation trial (3-week add-on, MADRS improvement vs placebo). PMID is a narrative review, not the primary trial: the weakest entry here, hormone-modulating (HPA axis) but outside bone/muscle."
  },
  {
   "name": "Deflazacort",
   "pmid": "42954866",
   "rationale": "Comparative 30-month analysis in boys with Duchenne muscular dystrophy using matched FOR-DMD data: deflazacort showed motor-function slopes not significantly different from vamorolone or prednisone, but height z-score fell (-0.928) and vertebral fractures were a concern. Non-randomized comparison; glucocorticoid with muscle and bone relevance."
  },
  {
   "name": "Methyltestosterone (with esterified estrogens)",
   "pmid": "16037752",
   "rationale": "Randomized double-blind 8-week trial, 102 surgically menopausal women: esterified estrogens plus methyltestosterone vs estrogens alone, primary sexual-desire endpoint not significant, some secondary endpoints favored the combination, free testosterone roughly doubled and SHBG fell below one third. Combination product; androgen-modulating evidence."
  }
 ]
}
```

Ce rapport est un avis d'IA sans relecture médicale ; il ne remplace pas un médecin.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.