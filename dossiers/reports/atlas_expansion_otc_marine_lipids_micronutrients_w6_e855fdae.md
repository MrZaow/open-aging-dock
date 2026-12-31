<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w6 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC, thème marine_lipids_micronutrients (vague 6)

**Verdict : EXPANSION_READY.** Huit candidats absents de atlas.json et backlog.json, et absents des noms proposés aux vagues 3 à 5 et des audits déjà envoyés. Chaque PMID est un essai humain dont j'ai lu le résumé sur PubMed (efetch).

## Méthode et limites
- Dédoublonnage : existing_sample, atlas.json (grep), backlog.json (grep), report_md des vagues w3/w4/w5 (tous thèmes) et liste des audits envoyés. Écartés pour doublon : zinc acétate (déjà dans la fiche zinc), huile de rogue de hareng, ahiflower, strontium ranélate (la forme citrate n'a pas de PMID humain retrouvé), Undaria (fucoïdane déjà proposé).
- Recherches infructueuses (aucun essai humain trouvé dans les résultats lus) : calcium d'algue rouge (Aquamin), concombre de mer, huile de chanvre orale, huile de phoque, Dunaliella, lécithine de soja, octacosanol. Non retenus.
- Au plus 30 requêtes PubMed utilisées. Seuls les résumés ont été lus, pas les textes complets.

## Candidats
```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Vanadyl Sulfate (oral vanadium, glucose metabolism)",
   "pmid": "11238540",
   "rationale": "Trace mineral absent from atlas and backlog. Cusi 2001: 11 patients with type 2 diabetes took VOSO4 150 mg/day for 6 weeks (observed trial regimen). Fasting glucose fell from 194 to 155 mg/dL, HbA1c from 8.1 to 7.6 %, and endogenous glucose production fell by about 20 %. Small uncontrolled study; vanadium has a narrow tolerability margin and a diabetes-medication interaction angle, so the card must stress safety."
  },
  {
   "name": "Phytoene and Phytofluene (colourless tomato carotenoids, Lyc-o-Mato)",
   "pmid": "15830922",
   "rationale": "Colourless carotenoids distinct from lycopene (already proposed). Aust 2005: 12 weeks of a tomato extract or solubilised drink (about 10 mg lycopene/day) raised serum phytofluene and phytoene and lowered UV-induced erythema by 38 % and 48 %, versus 25 % for synthetic lycopene. Effect cannot be attributed to phytoene/phytofluene alone; skin-photoprotection endpoint only."
  },
  {
   "name": "Balanced Deep-Sea Water (magnesium-enriched deep ocean mineral water)",
   "pmid": "32085495",
   "rationale": "Marine mineral beverage, not a supplement already covered. Ham 2020: 8-week randomized, double-blind crossover trial in prediabetic adults drinking 440 mL/day of BDSW (hardness 4000). Fasting insulin, HOMA-IR, total and LDL cholesterol were lower than with placebo, with no meaningful adverse events. Small trial from one group."
  },
  {
   "name": "Pumpkin Seed Oil (Cucurbita pepo, oral)",
   "pmid": "34666728",
   "rationale": "Dietary phytosterol/fatty-acid oil absent from atlas and backlog. Zerafatjou 2021: 73 men over 50 with BPH, 360 mg pumpkin seed oil twice daily versus tamsulosin 0.4 mg for 3 months. IPSS and quality of life improved in both arms, with a smaller IPSS drop than tamsulosin and no side effects reported in the oil group. Single-blind, single-centre."
  },
  {
   "name": "Sardine Peptide Valyl-Tyrosine (Val-Tyr, ACE-inhibitory marine dipeptide)",
   "pmid": "10962520",
   "rationale": "Marine peptide, distinct from bonito elastin peptide and lactotripeptides. Kawasaki 2000: randomized double-blind placebo-controlled trial in 29 mildly hypertensive volunteers, a drink with 3 mg Val-Tyr twice daily for 4 weeks. Systolic and diastolic BP fell by 9.3 and 5.2 mm Hg, with lower angiotensin II and aldosterone. Small, short trial. ACE-inhibitor and antihypertensive interactions must be flagged."
  },
  {
   "name": "Roasted Purple Laver (Nori, Porphyra/Pyropia) as vitamin B12 source",
   "pmid": "39352476",
   "rationale": "Edible seaweed distinct from the brown-seaweed entries. Huang 2024: 30 vegetarians in an open-label dose-response RCT, 5 g or 8 g nori/day for 4 weeks. Serum B12 (+59 pmol/L at 5 g), holotranscobalamin and homocysteine improved, with no added benefit at 8 g. Open-label; iodine content of seaweed should be considered on the card."
  },
  {
   "name": "Fermented Oyster Extract (Crassostrea gigas, fermented sarco oyster)",
   "pmid": "36554328",
   "rationale": "Marine-derived bioactive extract absent from atlas and backlog. Rheu 2022: 52 postmenopausal women with low muscle mass, 1000 mg/day for 12 weeks in a randomized double-blind placebo-controlled trial. Quadriceps extension strength, grip strength and IGF-1 were higher than placebo, with no change in body composition. Industry-linked authors; erratum published in 2023 (should be checked on the card); shellfish allergy."
  },
  {
   "name": "Cod Protein Hydrolysate (marine fish protein hydrolysate)",
   "pmid": "33171589",
   "rationale": "Marine protein fraction, distinct from cod liver oil and collagen. Jensen 2020: 30 adults with metabolic syndrome, 4 g protein/day for 8 weeks, double-blind RCT. No effect on acylated ghrelin, adiponectin or leptin; only hs-CRP differed between groups. Evidence is largely null and small, so it is a low-tier candidate. Fish allergy applies."
  }
 ]
}
```

## Remarques de prudence
- Vanadyl sulfate : petite étude, marge de sécurité étroite ; discussion avec le médecin pour tout patient sous antidiabétique.
- Hydrolysat de sardine : interaction possible avec les antihypertenseurs, notamment les IEC ; à discuter avec le médecin.
- Les régimes cités sont ceux des essais, pas une recommandation personnelle.
- Huître fermentée : un erratum (2023) est signalé sur l'article ; à relire avant publication.
- Hydrolysat de morue : essai majoritairement négatif, à classer en niveau bas.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.