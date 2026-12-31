<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w5 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Atlas expansion OTC, microbiome / postbiotics, wave 5

Nine candidates are proposed. Each was checked by text search against atlas.json, backlog.json, the task's existing_sample and the names proposed in waves 3 and 4 (all themes, OTC and Rx), plus a filename search of the earlier submissions. Fermented papaya, inulin-propionate ester, propionate, Saccharomyces boulardii, LGG, L. reuteri strains, kefir and dried yeast fermentate were dropped because they were already proposed.

Each PMID was found through a PubMed search and its abstract was read via efetch (subject, design and population checked). Where my extract was truncated, I say so and claim nothing beyond the abstract text I read. No dose advice is given; any intake figures come only from the trial descriptions. PubMed rate limits (HTTP 429) stopped me from running one extra search (L. reuteri DSM 17938), so that candidate is not included.

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Lacticaseibacillus rhamnosus HN001",
   "pmid": "29415330",
   "rationale": "Probiotic strain distinct from HN019 (atlas). Multicentre double-blind placebo-controlled RCT of maternal supplementation during pregnancy and breastfeeding; it found no reduction of infant eczema. Abstract read; it informs strain-specific evidence and its limits."
  },
  {
   "name": "Lactobacillus acidophilus NCFM",
   "pmid": "33443719",
   "rationale": "Well-known commercial strain, absent from atlas and backlog. Double-blind placebo-controlled RCT (NCFM plus Bifidobacterium lactis Bi-07) on nutritional and metabolic parameters after Roux-en-Y gastric bypass. Abstract read (results truncated in my extract)."
  },
  {
   "name": "Bifidobacterium animalis subsp. lactis BB-12",
   "pmid": "31797399",
   "rationale": "Widely studied strain, not in atlas or backlog. Randomised double-blind placebo-controlled trial in infants with colic (1e9 CFU/day, 28 days). Abstract read; the evidence is paediatric, so relevance to healthy ageing is indirect."
  },
  {
   "name": "Polydextrose (Litesse, soluble fibre)",
   "pmid": "27810310",
   "rationale": "Synthetic soluble fibre, absent from atlas (inulin/PHGG/dextrin only). Multicentre RCT (225 overweight adults, 6 months) of polydextrose and B. lactis 420, alone and combined, on body fat mass and serum zonulin. Abstract read."
  },
  {
   "name": "Lactobacillus helveticus R0052 + Bifidobacterium longum R0175 (psychobiotic formulation)",
   "pmid": "20974015",
   "rationale": "Strain combination absent from atlas and backlog. Study combining a rat anxiolytic-like test with a randomised human volunteer trial on anxiety, depression, stress and coping. Abstract read; rats and humans mixed, so the human part is what matters."
  },
  {
   "name": "Isomaltooligosaccharides (IMO)",
   "pmid": "29510490",
   "rationale": "Prebiotic oligosaccharide absent from atlas and backlog. Two randomised double-blind placebo-controlled crossover studies in healthy adults on fermentability (breath hydrogen), gastrointestinal tolerance and glycaemic response. Abstract read."
  },
  {
   "name": "Kimchi (fermented vegetable)",
   "pmid": "35721806",
   "rationale": "Fermented-food bioactive, absent from atlas and backlog. Randomised double-blind placebo-controlled study (3 kimchi types, 210 g/day, 12 weeks, 30 people per arm) on irritable bowel syndrome symptoms. Abstract read."
  },
  {
   "name": "Kombucha (green tea kombucha)",
   "pmid": "39339787",
   "rationale": "Fermented beverage, absent from atlas and backlog. Randomised controlled trial, 10 weeks, in 59 people with excess body weight (caloric restriction with or without 200 mL green tea kombucha) on inflammation, body composition and salivary microbiota. Abstract read."
  },
  {
   "name": "Modified Citrus Pectin (galectin-3 binder)",
   "pmid": "31872160",
   "rationale": "Pectin-derived fibre, absent from atlas and backlog (only a passing mention in the gum arabic file). Pilot randomised placebo-controlled trial in 50 knee osteoarthritis patients (12 weeks) on serum galectin-3 and symptom scores. Abstract read."
  }
 ]
}
```

Caveat: several trials are in special populations (infants, post-surgery, IBS, osteoarthritis); suitability for healthy ageing is not established by these single papers.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.