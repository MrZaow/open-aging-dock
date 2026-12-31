<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w4 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC — polyphénols, flavonoïdes (vague 4)

Neuf candidats absents d'atlas.json, de backlog.json et de la liste existing_sample (recherche aussi sur les variantes : bilberry/Vaccinium, rooibos/Aspalathus, Crataegus, Epimedium/icariin, Ilex/mate, Trifolium, punica/pomegranate fruit extract, fraise). Chaque PMID a été lu sur PubMed (efetch : titre, type de publication, résumé), type « Randomized Controlled Trial », étude humaine, aucune mention de rétractation.

## Candidats
- **Wild Blueberry (Vaccinium angustifolium) Freeze-Dried Powder** (PMID 36972800) : RCT in 61 healthy adults aged 65-80: 26 g/day of freeze-dried wild blueberry powder (302 mg anthocyanins) versus placebo for 12 weeks, with flow-mediated dilation, cognition and gut microbiome as outcomes. Distinct from the atlas's bilberry (V. myrtillus) extract.
- **Rooibos Extract (Aspalathus linearis, green and fermented)** (PMID 38958559) : 12-week randomized, double-blind, placebo-controlled trial of capsules of standardized water-soluble green and fermented rooibos extracts in adults with cardiovascular risk, assessed by echocardiography.
- **Concord Grape Juice Polyphenols** (PMID 26864371) : 12-week placebo-controlled randomized crossover trial in 25 healthy mothers aged 40-50: 355 mL/day of Concord grape juice (777 mg total polyphenols) versus matched placebo, with cognition, driving performance and blood pressure as outcomes.
- **Epimedium Prenylflavonoid Extract (icariin-type flavonoids)** (PMID 34352588) : Randomized, double-blind, placebo-controlled trial in healthy postmenopausal women: 740 mg/day of a purified Epimedium prenylflavonoid extract versus placebo for 6 weeks; main outcomes were safety and pharmacokinetics, with bone-marker secondary outcomes.
- **Hawthorn Leaf and Flower Extract (Crataegus spp.)** (PMID 19789403) : HERB CHF trial: 120 patients with NYHA class II-III heart failure on standard therapy, randomized to hawthorn extract 450 mg twice daily or placebo for 6 months; primary outcome was 6-minute walk distance. Interaction caution with cardiac medicines applies.
- **Yerba Mate (Ilex paraguariensis) Polyphenol-Rich Extract** (PMID 29117073) : Double-blind crossover trial in 11 well-trained male cyclists: 5 g/day of yerba mate for 5 days versus placebo, assessing metabolic responses and exercise performance. The plant also contains xanthines (caffeine), which matters for tolerability.
- **Pomegranate Fruit Extract (ellagitannins, punicalagin)** (PMID 33095939) : Phase II randomized placebo-controlled trial in 30 men with low-risk prostate cancer on active surveillance: 1000 mg/day of pomegranate fruit extract versus placebo for 12 months, with serum and prostate-tissue biomarkers and adherence as objectives.
- **Red Clover Isoflavone Extract (Trifolium pratense)** (PMID 33761143) : Randomized, double-blind, placebo-controlled trial in 36 adults aged 25-64: 1.91 g/day of red clover extract (8 mg formononetin, 1.8 mg biochanin A) versus placebo for 8 weeks, assessing fasting and postprandial glucose and insulin.
- **Freeze-Dried Strawberry Powder (anthocyanin and ellagitannin source)** (PMID 35512768) : Randomized, double-blind, placebo-controlled crossover trial in 40 adults with overweight or obesity and elevated LDL-C, testing two doses of freeze-dried strawberry powder against placebo on cardiovascular risk markers.

## Limites
- Seuls les résumés ont été lus ; les chiffres cités viennent des résumés. Les résultats ne sont pas résumés ici.
- Une seule étude par candidat ; la solidité de l'ensemble de la littérature n'est pas évaluée.
- Écartés après lecture : un PMID sur la grenade qui testait un symbiotique (41599868), et des PMID de fraise/trèfle rouge dont le résumé n'a pas pu être récupéré (15084240, 33758944). Huile d'argousier non retenue (huile, pas un polyphénol).

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Wild Blueberry (Vaccinium angustifolium) Freeze-Dried Powder",
   "pmid": "36972800",
   "rationale": "RCT in 61 healthy adults aged 65-80: 26 g/day of freeze-dried wild blueberry powder (302 mg anthocyanins) versus placebo for 12 weeks, with flow-mediated dilation, cognition and gut microbiome as outcomes. Distinct from the atlas's bilberry (V. myrtillus) extract."
  },
  {
   "name": "Rooibos Extract (Aspalathus linearis, green and fermented)",
   "pmid": "38958559",
   "rationale": "12-week randomized, double-blind, placebo-controlled trial of capsules of standardized water-soluble green and fermented rooibos extracts in adults with cardiovascular risk, assessed by echocardiography."
  },
  {
   "name": "Concord Grape Juice Polyphenols",
   "pmid": "26864371",
   "rationale": "12-week placebo-controlled randomized crossover trial in 25 healthy mothers aged 40-50: 355 mL/day of Concord grape juice (777 mg total polyphenols) versus matched placebo, with cognition, driving performance and blood pressure as outcomes."
  },
  {
   "name": "Epimedium Prenylflavonoid Extract (icariin-type flavonoids)",
   "pmid": "34352588",
   "rationale": "Randomized, double-blind, placebo-controlled trial in healthy postmenopausal women: 740 mg/day of a purified Epimedium prenylflavonoid extract versus placebo for 6 weeks; main outcomes were safety and pharmacokinetics, with bone-marker secondary outcomes."
  },
  {
   "name": "Hawthorn Leaf and Flower Extract (Crataegus spp.)",
   "pmid": "19789403",
   "rationale": "HERB CHF trial: 120 patients with NYHA class II-III heart failure on standard therapy, randomized to hawthorn extract 450 mg twice daily or placebo for 6 months; primary outcome was 6-minute walk distance. Interaction caution with cardiac medicines applies."
  },
  {
   "name": "Yerba Mate (Ilex paraguariensis) Polyphenol-Rich Extract",
   "pmid": "29117073",
   "rationale": "Double-blind crossover trial in 11 well-trained male cyclists: 5 g/day of yerba mate for 5 days versus placebo, assessing metabolic responses and exercise performance. The plant also contains xanthines (caffeine), which matters for tolerability."
  },
  {
   "name": "Pomegranate Fruit Extract (ellagitannins, punicalagin)",
   "pmid": "33095939",
   "rationale": "Phase II randomized placebo-controlled trial in 30 men with low-risk prostate cancer on active surveillance: 1000 mg/day of pomegranate fruit extract versus placebo for 12 months, with serum and prostate-tissue biomarkers and adherence as objectives."
  },
  {
   "name": "Red Clover Isoflavone Extract (Trifolium pratense)",
   "pmid": "33761143",
   "rationale": "Randomized, double-blind, placebo-controlled trial in 36 adults aged 25-64: 1.91 g/day of red clover extract (8 mg formononetin, 1.8 mg biochanin A) versus placebo for 8 weeks, assessing fasting and postprandial glucose and insulin."
  },
  {
   "name": "Freeze-Dried Strawberry Powder (anthocyanin and ellagitannin source)",
   "pmid": "35512768",
   "rationale": "Randomized, double-blind, placebo-controlled crossover trial in 40 adults with overweight or obesity and elevated LDL-C, testing two doses of freeze-dried strawberry powder against placebo on cardiovascular risk markers."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.