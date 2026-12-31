<!-- task_key=supplement_evidence_audit:partially_hydrolyzed_guar_gum_phgg | type=supplement_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : Gomme de guar partiellement hydrolysée (PHGG) — TIER_3

Complément OTC (rx:false). Absent de atlas.json et backlog.json (les occurrences de « guar » y sont des faux positifs, ex. « guaranteeing »).

## Méthode
Recherche PubMed (essais randomisés, méta-analyses, revues systématiques), lecture du résumé de chaque PMID cité. LiverTox, EFSA et NIH n'ont pas été consultés : aucune limite supérieure ni donnée hépatique n'est affirmée.

## Preuves lues
- **35297467** (2022) : 52 résidents âgés en soins de longue durée, 5 g/j, 4 sem., simple aveugle. Pas de différence de selles ; moins d'usage de laxatifs aux sem. 3-4 ; pas de différence d'événements indésirables.
- **38674901** (2024) : sujets âgés sains, 5 g/j, 12 sem., double aveugle. Mémoire visuelle et somnolence au réveil améliorées vs placebo ; humeur sans différence entre groupes. Auteurs salariés du fabricant.
- **15986863** (2005) : SII, 5 g/j (n=46) vs 10 g/j (n=40), 12 sem., ouvert, sans placebo ; amélioration réduite au suivi à 6 mois.
- **31509971** (2019) : 44 volontaires, 3 mois ; forme des selles normalisée, Bifidobacterium en hausse ; liens industriels.
- **10205329** (1998) : 10 volontaires, 7 jours, croisé ; pas d'effet sur l'absorption glucose/acides aminés/graisses ; pas de toxicité hématologique, rénale ou hépatique observée.
- **35916813** (2022) : 96 adultes, 5,2 g/j, 12 sem. ; plus de jours sans symptôme de rhume ; essai Nestlé.

## Limites
Petits effectifs, durées courtes, plusieurs essais financés ou rédigés par des fabricants, un essai ouvert sans placebo, critères souvent subjectifs. Aucun critère de longévité. Les résultats cognitifs sont exploratoires.

## Verdict
TIER_3 : effet plausible sur le confort digestif, preuve limitée en dehors de l'intestin.

```json
{
 "id": "partially_hydrolyzed_guar_gum_phgg",
 "tier": 3,
 "category": "inflammation",
 "name_fr": "Gomme de guar partiellement hydrolysée (PHGG)",
 "name_en": "Partially Hydrolyzed Guar Gum (PHGG)",
 "subtitle_fr": "Fibre soluble prébiotique : transit et confort digestif",
 "subtitle_en": "Soluble prebiotic fiber: bowel function and gut comfort",
 "verdict_fr": "Preuves modestes : petits essais randomisés, surtout digestifs, souvent liés à l'industrie. Aucun effet sur la longévité démontré.",
 "verdict_en": "Modest evidence: small randomized trials, mostly digestive, often industry-linked. No longevity effect demonstrated.",
 "profile_fr": "Fibre soluble issue de la gomme de guar, hydrolysée par voie enzymatique, fermentescible par le microbiote. Les essais ci-dessous portent sur l'intestin, le microbiote et, de façon exploratoire, la cognition et les rhumes.",
 "profile_en": "Soluble fiber from guar gum, enzymatically hydrolyzed and fermented by gut microbiota. The trials below address bowel function, microbiota and, exploratorily, cognition and colds.",
 "dose_form_fr": "Poudre soluble dans l'eau. Régimes observés dans les essais : 5 g/jour pendant 4 à 12 semaines (PMID 35297467, 38674901), 5,2 g/jour (35916813), 5 ou 10 g/jour pendant 12 semaines dans le SII (15986863).",
 "dose_form_en": "Water-soluble powder. Regimens observed in trials: 5 g/day for 4 to 12 weeks (PMID 35297467, 38674901), 5.2 g/day (35916813), 5 or 10 g/day for 12 weeks in IBS (15986863).",
 "safety_fr": "Pas de différence d'événements indésirables vs placebo dans l'essai en établissements de soins (35297467) ; pas de toxicité hématologique, rénale ou hépatique sur 7 jours chez 10 volontaires (10205329). Absorption du glucose, des acides aminés et des graisses non modifiée dans ce petit essai. Ballonnements et gaz possibles avec les fibres fermentescibles (mémoire, non vérifié). Fiche LiverTox et limites EFSA/NIH non consultées (non vérifié). Interactions médicamenteuses : parler à son médecin ou pharmacien, notamment pour les médicaments à marge étroite (mémoire, non vérifié).",
 "safety_en": "No difference in adverse events vs placebo in the long-term-care trial (35297467); no hematological, renal or hepatic toxicity over 7 days in 10 volunteers (10205329). Glucose, amino acid and fat absorption unaffected in that small trial. Bloating and gas are possible with fermentable fibers (memory, not verified). LiverTox entry and EFSA/NIH limits were not consulted (not verified). Drug interactions: discuss with a physician or pharmacist, especially for narrow-therapeutic-index drugs (memory, not verified).",
 "human_evidence_fr": "Résidents âgés en soins de longue durée (n=52, 5 g/j, 4 sem.) : pas de différence de fréquence des selles ni de forme, mais moins de recours aux laxatifs aux semaines 3-4 (35297467). Personnes âgées en bonne santé (5 g/j, 12 sem.) : mémoire visuelle et somnolence au réveil améliorées vs placebo ; essai de Taiyo Kagaku, fabricant (38674901). SII (n=86, 5 vs 10 g/j, essai ouvert, sans placebo) : symptômes et qualité de vie améliorés, bénéfice atténué au suivi (15986863). Volontaires sains à tendance diarrhéique (n=44, 3 mois) : forme des selles normalisée, hausse de Bifidobacterium, essai lié à l'industrie (31509971). Adultes sains (n=96, 5,2 g/j, 12 sem.) : plus de jours sans symptôme de rhume, essai Nestlé (35916813).",
 "human_evidence_en": "Older long-term-care residents (n=52, 5 g/day, 4 weeks): no difference in bowel frequency or stool form, but less laxative use at weeks 3-4 (35297467). Healthy older adults (5 g/day, 12 weeks): visual memory and sleepiness-on-rising improved vs placebo; trial by manufacturer Taiyo Kagaku (38674901). IBS (n=86, 5 vs 10 g/day, open trial, no placebo): symptoms and quality of life improved, benefit faded at follow-up (15986863). Healthy volunteers with loose stools (n=44, 3 months): stool form normalized, Bifidobacterium increased, industry-linked (31509971). Healthy adults (n=96, 5.2 g/day, 12 weeks): more symptom-free cold days, Nestlé trial (35916813).",
 "pk_liver_fr": "Aucune donnée de biodisponibilité ou de métabolisme hépatique de premier passage lue dans les sources citées. Fibre fermentée dans le côlon (mémoire, non vérifié) ; l'essai 10205329 n'a pas montré de toxicité hépatique sur 7 jours chez 10 volontaires.",
 "pk_liver_en": "No bioavailability or hepatic first-pass data were read in the cited sources. Fiber fermented in the colon (memory, not verified); trial 10205329 showed no hepatic toxicity over 7 days in 10 volunteers.",
 "pmids": [
  "35297467",
  "38674901",
  "15986863",
  "31509971",
  "10205329",
  "35916813"
 ],
 "refs": [
  {
   "label": "PubMed 35297467",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35297467/"
  },
  {
   "label": "PubMed 38674901",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38674901/"
  },
  {
   "label": "PubMed 15986863",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15986863/"
  },
  {
   "label": "PubMed 31509971",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31509971/"
  },
  {
   "label": "PubMed 10205329",
   "url": "https://pubmed.ncbi.nlm.nih.gov/10205329/"
  },
  {
   "label": "PubMed 35916813",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35916813/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.