<!-- task_key=supplement_evidence_audit:cod_liver_oil | type=supplement_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit de preuves : Huile de foie de morue (complément OTC)

**Verdict : TIER_3.** Preuve mitigée : un grand essai négatif sur l'immunité, de petits essais positifs en polyarthrite, aucune donnée sur le vieillissement lui-même.

## Méthode
Recherche PubMed « cod liver oil » limitée aux essais randomisés et méta-analyses (38 résultats) ; 5 résumés lus intégralement, PMID et chiffres relus contre le résumé. Non consultés : EFSA, NIH, LiverTox (hors périmètre des requêtes autorisées) ; ces points sont marqués « mémoire, non vérifié ».

## Points principaux
- Essai BMJ 2022 (PMID 36215222) : aucun effet sur covid-19 ni infections respiratoires ; effets indésirables légers. Financé en partie par Orkla Health.
- Polyarthrite (PMID 18362100) : 39 % vs 10 % de patients réduisant leurs AINS de plus de 30 % ; 40 % d'abandons, ce qui limite la portée.
- Diabète gestationnel (PMID 31956660) : critères principaux nuls ; bénéfices secondaires seulement, placebo huile minérale.
- Grossesse (PMID 12509593) : différence de scores sur un petit sous-échantillon, pas un critère de vieillissement.
- Pharmacocinétique (PMID 30106311) : l'émulsification augmente l'exposition plasmatique en EPA/DHA.

## Limites
Pas de méta-analyse retenue ; pas d'essai sur le vieillissement chez le sujet âgé ; doses de vitamine A, limites et interactions non vérifiées ici.

```json
{
 "id": "cod_liver_oil",
 "tier": 3,
 "category": "inflammation",
 "rx": false,
 "name_fr": "Huile de foie de morue",
 "name_en": "Cod Liver Oil",
 "subtitle_fr": "Oméga-3 marins + vitamines A et D : effets modestes, aucun bénéfice anti-infectieux dans un grand essai",
 "subtitle_en": "Marine omega-3 plus vitamins A and D: modest effects, no anti-infective benefit in a large trial",
 "verdict_fr": "Preuve mitigée (palier 3). Un essai randomisé de 34 601 adultes (BMJ 2022) n'a montré aucune réduction du covid-19 ni des infections respiratoires. De petits essais suggèrent un effet d'épargne des AINS dans la polyarthrite (97 patients) et des effets métaboliques secondaires dans le diabète gestationnel, mais sans résultat primaire positif. Pas de preuve de bénéfice sur le vieillissement.",
 "verdict_en": "Mixed evidence (tier 3). A randomised trial of 34,601 adults (BMJ 2022) found no reduction in covid-19 or respiratory infections. Small trials suggest an NSAID-sparing effect in rheumatoid arthritis (97 patients) and secondary metabolic effects in gestational diabetes, but without a positive primary result. No evidence of an ageing benefit.",
 "profile_fr": "Huile extraite du foie de morue, riche en EPA et DHA (oméga-3) et naturellement en vitamines A et D. Complément en vente libre, utilisé pour l'inflammation articulaire, l'immunité et la santé cardiovasculaire.",
 "profile_en": "Oil from cod liver, rich in EPA and DHA (omega-3) and naturally containing vitamins A and D. Over-the-counter supplement used for joint inflammation, immunity and cardiovascular health.",
 "dose_form_fr": "Régimes observés dans les essais uniquement : 5 mL/jour (10 µg de vitamine D) pendant jusqu'à 6 mois (PMID 36215222) ; 10 g/jour (2,2 g d'oméga-3) pendant 9 mois dans la polyarthrite (PMID 18362100) ; 10 mL/jour pendant la grossesse (PMID 12509593). Liquide ou capsules ; une formulation émulsifiée augmente l'absorption d'EPA/DHA (PMID 30106311). Pas de conseil posologique personnel : à discuter avec un médecin.",
 "dose_form_en": "Regimens observed in trials only: 5 mL/day (10 µg vitamin D) for up to 6 months (PMID 36215222); 10 g/day (2.2 g omega-3) for 9 months in rheumatoid arthritis (PMID 18362100); 10 mL/day during pregnancy (PMID 12509593). Liquid or capsules; an emulsified formulation increases EPA/DHA absorption (PMID 30106311). No personal dosing advice: discuss with a doctor.",
 "safety_fr": "Dans les essais lus, seuls des effets indésirables légers ont été rapportés (PMID 36215222) et aucune différence d'effets indésirables dans la polyarthrite (PMID 18362100). Point d'attention (mémoire, non vérifié) : l'huile de foie de morue apporte de la vitamine A préformée ; l'excès chronique est hépatotoxique et tératogène, d'où la prudence pendant la grossesse et en cas d'autres sources de vitamine A ou de maladie du foie. La vitamine D s'y additionne aux autres suppléments. Les oméga-3 à forte dose peuvent s'ajouter à un effet anticoagulant (mémoire, non vérifié) : avis médical sous anticoagulants. Limites EFSA/NIH et fiche LiverTox non consultées dans cet audit.",
 "safety_en": "In the trials read, only mild adverse effects were reported (PMID 36215222) and no difference in adverse effects in rheumatoid arthritis (PMID 18362100). Points of attention (memory, not verified): cod liver oil supplies preformed vitamin A; chronic excess is hepatotoxic and teratogenic, hence caution in pregnancy, with other vitamin A sources or liver disease. Vitamin D adds to other supplements. High-dose omega-3 may add to an anticoagulant effect (memory, not verified): seek medical advice on anticoagulants. EFSA/NIH upper limits and the LiverTox entry were not consulted in this audit.",
 "human_evidence_fr": "(1) BMJ 2022, 34 601 adultes, 5 mL/jour vs placebo : SARS-CoV-2 positif 1,31 % vs 1,32 % (RR 1,00, IC ajusté 0,82-1,22) ; covid sévère 0,70 % vs 0,58 % (RR 1,20, 0,87-1,65) ; infections respiratoires 22,94 % vs 22,13 % (RR 1,04, 0,97-1,11) (PMID 36215222). (2) Polyarthrite, 97 patients, 9 mois : réduction de plus de 30 % des besoins en AINS chez 39 % vs 10 % (p = 0,002), sans différence sur l'activité de la maladie ; 60 % ont terminé l'étude (PMID 18362100). (3) Diabète gestationnel, 550 patientes : critères principaux non significatifs ; critères secondaires (glycémie, hs-CRP, complications périnatales) favorables, donc exploratoires (PMID 31956660). (4) Grossesse : QI de 106,4 vs 102,3 chez les enfants à 4 ans (n = 84 évalués), petit sous-échantillon, apport en huile de foie de morue vs huile de maïs (PMID 12509593).",
 "human_evidence_en": "(1) BMJ 2022, 34,601 adults, 5 mL/day vs placebo: positive SARS-CoV-2 test 1.31% vs 1.32% (RR 1.00, adjusted CI 0.82-1.22); serious covid-19 0.70% vs 0.58% (RR 1.20, 0.87-1.65); respiratory infections 22.94% vs 22.13% (RR 1.04, 0.97-1.11) (PMID 36215222). (2) Rheumatoid arthritis, 97 patients, 9 months: >30% reduction in NSAID need in 39% vs 10% (p = 0.002), with no difference in disease activity; 60% completed the study (PMID 18362100). (3) Gestational diabetes, 550 patients: primary outcomes not significant; secondary outcomes (glucose, hs-CRP, perinatal complications) favourable, hence exploratory (PMID 31956660). (4) Pregnancy: child mental processing score 106.4 vs 102.3 at 4 years (84 children assessed), a small subsample, cod liver oil vs corn oil (PMID 12509593).",
 "pk_liver_fr": "Les EPA/DHA sont absorbés dans l'intestin avec les graisses ; dans un essai croisé de 47 adultes sains, une formulation émulsifiée a donné des aires sous la courbe de DHA+EPA plasmatiques 1,66 fois plus élevées que la formulation non émulsifiée sur 24 h (PMID 30106311). Métabolisme hépatique de premier passage, hépatotoxicité de la vitamine A et interactions médicamenteuses : non vérifiés dans cet audit (mémoire).",
 "pk_liver_en": "EPA/DHA are absorbed in the gut with dietary fat; in a crossover trial of 47 healthy adults, an emulsified formulation gave plasma DHA+EPA areas under the curve 1.66 times higher than the non-emulsified formulation over 24 h (PMID 30106311). Hepatic first-pass metabolism, vitamin A hepatotoxicity and drug interactions: not verified in this audit (memory).",
 "pmids": [
  "36215222",
  "18362100",
  "30106311",
  "31956660",
  "12509593"
 ],
 "refs": [
  {
   "label": "PubMed 36215222 - Brunvoll et al., BMJ 2022",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36215222/"
  },
  {
   "label": "PubMed 18362100 - Galarraga et al., Rheumatology 2008",
   "url": "https://pubmed.ncbi.nlm.nih.gov/18362100/"
  },
  {
   "label": "PubMed 30106311 - Conus et al., Curr Med Res Opin 2019",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30106311/"
  },
  {
   "label": "PubMed 31956660 - Yang et al., J Diabetes Res 2019",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31956660/"
  },
  {
   "label": "PubMed 12509593 - Helland et al., Pediatrics 2003",
   "url": "https://pubmed.ncbi.nlm.nih.gov/12509593/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.